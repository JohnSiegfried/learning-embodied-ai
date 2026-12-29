"""只依赖标准库，按实验单位返回数值。"""
import math

def task1(h,r,g):
    """静止自由落体的首次触地时间，单位 s，h>=r，g>0。"""
    t = math.sqrt(2 * (h - r) / g)
    return t

def task2(x,y):
    """方块轴对齐，中心 (x,y) 是否让整个底面落在纸内？含边界。"""
    raise NotImplementedError("TODO")

def task3(a,b):
    """输入弧度，返回两杆末端 (x,y)，单位 m。"""
    raise NotImplementedError("TODO")

def task4(deg,low,high):
    """输入角度与弧度上下界。返回弧度，越界或非有限时抛出 ValueError。"""
    raise NotImplementedError("TODO")

def task5(rows):
    """输入非空 (目标弧度, 实测弧度) 序列，返回 RMSE 和最大绝对误差，单位度。"""
    raise NotImplementedError("TODO")

