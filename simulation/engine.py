"""课程用的四种状态。优先用官方 Python SDK，否则调用 Windows 4.2.0 C 接口。"""
from pathlib import Path
import ctypes as C
import os
import importlib.util
from contextlib import contextmanager
import numpy as np

ROOT = Path(__file__).resolve().parent
SCENES = ['ball.xml', 'desk.xml', 'two.xml', 'so101/scene.xml', 'so101/scene.xml']
def path(n):
    return ROOT / 'models' / SCENES[n-1]

class PythonSim:
    def __init__(self, file):
        import mujoco as mj
        self.mj = mj
        self.m = mj.MjModel.from_xml_path(str(file))
        self.d = mj.MjData(self.m)
        self.version = mj.__version__
    def get(self, name):
        return np.array(getattr(self.d, name), dtype=float).reshape(-1).copy()
    def set(self, name, values):
        arr = getattr(self.d, name)
        if len(arr) != len(values): raise ValueError(name)
        arr[:] = values
    def step(self):
        self.mj.mj_step(self.m, self.d)
    def close(self):
        pass

class Native:
    # 仅适用于官方 Windows 4.2.0 双精度 DLL。掩码取自 mjtState。
    flags = dict(time=1, qpos=2, qvel=4, ctrl=64)
    def __init__(self, file):
        P,I,S = C.c_void_p,C.c_int,C.c_char_p
        self.lib = lib = C.CDLL(str(Path(os.environ.get('MUJOCO_HOME',r'D:\mujoco'))/'bin/mujoco.dll'))
        def bind(name, result, *args):
            f = getattr(lib,name)
            f.restype, f.argtypes = result, args
            return f
        self.version = bind('mj_versionString',S)().decode()
        if self.version != '4.2.0': raise RuntimeError('请安装 requirements.txt 或使用 4.2.0')
        bind('mj_deleteModel',None,P)
        bind('mj_deleteData',None,P)
        bind('mj_step',None,P,P)
        bind('mj_stateSize',I,P,I)
        for fn in ('mj_getState','mj_setState'):
            bind(fn,None,P,P,P,I)
        error = C.create_string_buffer(2048)
        self.m = bind('mj_loadXML',P,S,P,P,I)(str(file).encode(),None,error,len(error))
        if not self.m: raise ValueError(error.value.decode(errors='replace'))
        self.d = bind('mj_makeData',P,P)(self.m)
        if not self.d:
            lib.mj_deleteModel(self.m)
            raise MemoryError()
    def get(self,name):
        flag = self.flags[name]
        a = np.empty(self.lib.mj_stateSize(self.m,flag),dtype=np.float64)
        self.lib.mj_getState(self.m,self.d,a.ctypes.data,flag)
        return a
    def set(self,name,values):
        a = np.ascontiguousarray(values,dtype=np.float64)
        flag = self.flags[name]
        if a.size != self.lib.mj_stateSize(self.m,flag): raise ValueError(name)
        self.lib.mj_setState(self.m,self.d,a.ctypes.data,flag)
    def step(self):
        self.lib.mj_step(self.m,self.d)
    def close(self):
        self.lib.mj_deleteData(self.d)
        self.lib.mj_deleteModel(self.m)

@contextmanager
def scene(n):
    cls = PythonSim if importlib.util.find_spec('mujoco') and os.getenv('SIM_NATIVE')!='1' else Native
    sim = cls(path(n))
    try:
        yield sim
    finally:
        sim.close()
