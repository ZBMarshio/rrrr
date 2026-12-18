import numpy as np
from kin_02_1_Rz import Rz

np.set_printoptions(precision=4, suppress=True)

def Tx(tx):
    T = np.eye(3)
    T[0, 2] = tx
    return T

def Ty(ty):
    T = np.eye(3)
    T[1, 2] = ty
    return T

def fk_xy(q, l1 = 0.3, l2 = 0.2):
    """用几何方法分解计算正运动"""
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.isfinite(q).all():
        raise ValueError("expected two finite joint angles")
    q1, q2 = q
    return np.array([
        l1 * np.cos(q1) + l2 * np.cos(q1 + q2),
        l1 * np.sin(q1) + l2 * np.sin(q1 + q2),
    ])

# 公式：T_base_tool = RotZ(q1) @ TransX(L1) @ RotZ(q2) @ TransX(L2)
def fk_xy_RT(q, l1 = 0.3, l2 = 0.2):
    """
    用变换（旋转、平移）矩阵计算正运动
    公式：T_base_tool = RotZ(q1) @ TransX(L1) @ RotZ(q2) @ TransX(L2)
    """
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.isfinite(q).all():
            raise ValueError("expected two finite joint angles")
    q1, q2 = q
    T = Rz(q1) @ Tx(l1) @ Rz(q2) @ Tx(l2)
    return T[:2, 2].copy()
