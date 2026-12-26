"""只依赖标准库，按实验单位返回数值。"""
import math

def task1(h,r,g):
    """静止自由落体的首次触地时间，单位 s，h>=r，g>0。"""
    return math.sqrt(2*(h-r)/g)

def task2(x,y):
    """方块轴对齐，中心 (x,y) 是否让整个底面落在纸内？含边界。"""
    return abs(x-.14)<=.07+1e-12 and abs(y)<=.04+1e-12

def task3(a,b):
    """输入弧度，返回两杆末端 (x,y)，单位 m。"""
    return (.15*math.cos(a)+.1*math.cos(a+b), .15*math.sin(a)+.1*math.sin(a+b))

def task4(deg,low,high):
    """输入角度与弧度上下界。返回弧度，越界或非有限时抛出 ValueError。"""
    q=math.radians(deg)
    if not math.isfinite(q) or not low<=q<=high:
        raise ValueError(deg)
    return q

def task5(rows):
    """输入非空 (目标弧度, 实测弧度) 序列，返回 RMSE 和最大绝对误差，单位度。"""
    errors=[math.degrees(u-q) for u,q in rows]
    return math.sqrt(sum(e*e for e in errors)/len(errors)),max(map(abs,errors))

