"""每课一个独立测试。"""
import sys
import math
import importlib.util
from pathlib import Path
import numpy as np

def check(n,folder):
    spec=importlib.util.spec_from_file_location('tasks',Path(__file__).parent/folder/'tasks.py')
    f=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(f)
    if n==1:
        for h,r,g in [(.5,.04,9.81),(.8,.1,1.62),(.1,.1,10)]:
            np.testing.assert_allclose(f.task1(h,r,g),math.sqrt(2*(h-r)/g))
    elif n==2:
        for x,y,ok in [(.14,0,True),(.07,-.04,True),(.21,.04,True),(.06,0,False),(.14,.05,False)]:
            assert f.task2(x,y)==ok
    elif n==3:
        for a,b,p in [(0,0,[.25,0]),(90,-90,[.1,.15]),(30,-60,[.21650635,.025])]:
            np.testing.assert_allclose(f.task3(math.radians(a),math.radians(b)),p,atol=1e-7)
    elif n==4:
        np.testing.assert_allclose(f.task4(-30,-1,1),-math.pi/6)
        for v in [100,-100,math.nan]:
            try: f.task4(v,-1,1)
            except ValueError: continue
            raise AssertionError('越界或非有限目标必须拒绝')
    elif n==5:
        np.testing.assert_allclose(f.task5([(0,0),(math.pi/2,0),(0,math.pi/2)]),[math.sqrt(5400),90])
    else: raise ValueError(n)
    print('PASS',n)

if __name__=='__main__':
    check(int(sys.argv[1]),'exercises')

