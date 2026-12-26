"""运行 python lab.py 1..5。--gui 为桌面自由操作，--watch 为实时回放。"""
import argparse
import csv
import math
import os
import subprocess
import time
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from engine import ROOT, scene, path

def tip(a,b):
    # 每根杆的方向都要换到世界系才能相加
    u = lambda t: np.array([math.cos(t), math.sin(t)])
    return .15*u(a) + .10*u(a+b)

def layout():
    xml = ET.parse(ROOT/'models/so101/so101.xml')
    names = [j.get('name') for j in xml.findall('.//worldbody//joint')]
    motors = list(xml.find('actuator'))
    assert names == [a.get('joint') for a in motors]
    return names, np.array([list(map(float,a.get('ctrlrange').split())) for a in motors])

def run(n, angle=20, height=.5, hold=4, watch=False, export=False):
    if n not in range(1,6) or not .15<=height<=1.5 or not -45<=angle<=45 or hold not in (1,2,4,8,10,20):
        raise ValueError('请检查课号、高度、角度和控制间隔')
    with scene(n) as s:
        print(type(s).__name__,s.version,path(n).name)
        q = s.get('qpos')
        print('nq nv nu',len(q),len(s.get('qvel')),len(s.get('ctrl')))
        dt = float(ET.parse(ROOT/'models/so101/so101.xml' if n>=4 else path(n)).find('option').get('timestep'))
        if n == 1:
            q[2] = height
            s.set('qpos',q)
        if n >= 4:
            names, ranges = layout()
            assert len(q)==len(names)==6
            for j,(name,limits) in enumerate(zip(names,ranges)):
                print(j,name,limits)
        if n == 4: return names
        steps = {1:400,2:500,3:1000,5:400}[n]
        rows = []
        start = time.perf_counter()
        viewer = None
        if watch:
            if not hasattr(s,'d') or not hasattr(s,'mj'):
                raise RuntimeError('实时回放需要官方 Python 包，可用 --gui 手动操作')
            import mujoco.viewer
            viewer = mujoco.viewer.launch_passive(s.m,s.d)
            start = time.perf_counter()
        try:
            for k in range(steps):
                if n==3:
                    s.set('ctrl',np.deg2rad([30,-60]))
                if n==5 and k%hold==0:
                    u = np.zeros(6)
                    u[names.index('shoulder_pan')] = math.radians(angle)*min(k*dt,1.)
                    u[names.index('gripper')] = .35
                    assert np.all((ranges[:,0]<=u)&(u<=ranges[:,1]))
                    s.set('ctrl',u)
                s.step()
                t = s.get('time')[0]
                q = s.get('qpos')
                assert np.isfinite(q).all() and abs(t-(k+1)*dt)<1e-8
                rows.append([t,*q,*s.get('ctrl')])
                if viewer and k%4==0:
                    if not viewer.is_running(): raise KeyboardInterrupt()
                    viewer.sync()
                    time.sleep(max(0,start+t-time.perf_counter()))
        finally:
            if viewer: viewer.close()
        a = np.array(rows)
        if n==1:
            # 第一次接触前，位置半隐式积分的离散解
            t0 = math.sqrt(2*(height-.04)/9.81)
            print('continuous impact (s)',round(t0,6),'first z<=r',a[a[:,3]<=.04,0][0])
            print('z at 0.1 s / final',a[49,3],q[2])
            assert abs(a[49,3]-(height-4.905*.1*(.1+dt)))<1e-7 and abs(q[2]-.04)<.002
        if n==2:
            print('cube center (m)',q[:3])
            assert abs(q[2]-.1)<.001
        if n==3:
            print('q (deg)',np.rad2deg(q),'tip (m)',tip(*q))
            assert np.linalg.norm(tip(*q)-tip(*np.deg2rad([30,-60])))<.001
        if n==5:
            err = np.rad2deg(a[:,7]-a[:,1])
            print('Hz',1/(dt*hold),'RMSE deg',np.mean(err**2)**.5,'end deg',np.rad2deg(q[0]))
            assert abs(err[-1])<1 and abs(q[-1]-.35)<.03
        if export:
            out = ROOT/'runs'
            out.mkdir(exist_ok=True)
            file = out/f'lab{n}_{height}_{angle}_{hold}.csv'
            with file.open('w',newline='') as f:
                w = csv.writer(f)
                w.writerow(['time_s']+['q'+str(i) for i in range(len(q))]+['u'+str(i) for i in range(len(s.get('ctrl')))])
                w.writerows(rows)
            print(file)
        return a

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('lesson',type=int,choices=range(1,6))
    p.add_argument('--angle',type=float,default=20)
    p.add_argument('--height',type=float,default=.5)
    p.add_argument('--hold',type=int,default=4)
    p.add_argument('--gui',action='store_true')
    p.add_argument('--watch',action='store_true')
    a=p.parse_args()
    if a.gui:
        subprocess.run([str(Path(os.getenv('MUJOCO_HOME',r'D:\mujoco'))/'bin/simulate.exe'),str(path(a.lesson))],check=True)
    else:
        run(a.lesson,a.angle,a.height,a.hold,a.watch,True)
