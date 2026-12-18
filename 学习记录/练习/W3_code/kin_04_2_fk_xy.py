import numpy as np
from kin_02_1_Rz import Rz

np.set_printoptions(precision=4, suppress=True)

L1 = 0.3
L2 = 0.25

def Tx(tx):
    T = np.eye(3)
    T[0, 2] = tx
    return T

def Ty(ty):
    T = np.eye(3)
    T[1, 2] = ty
    return T

# 用几何方法分解计算正运动
def fk_xy(q):
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.isfinite(q).all():
        raise ValueError("expected two finite joint angles")
    q1, q2 = q
    return np.array([
        L1 * np.cos(q1) + L2 * np.cos(q1 + q2),
        L1 * np.sin(q1) + L2 * np.sin(q1 + q2),
    ])

# 用旋转、平移矩阵计算正运动
# 公式：T_base_tool = RotZ(q1) @ TransX(L1) @ RotZ(q2) @ TransX(L2)
def fk_xy_RT(q, l1, l2):
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.isfinite(q).all():
            raise ValueError("expected two finite joint angles")
    q1, q2 = q
    T = Rz(q1) @ Tx(l1) @ Rz(q2) @ Tx(l2)
    return T[:2, 2].copy()
    

if __name__ == "__main__":
    # 1. 第 1 题的三组固定姿态
    cases = [
    ("q=(0, 0)",    np.array([0.0, 0.0])),
    ("q=(pi/2, 0)", np.array([np.pi / 2, 0.0])),
    ("q=(0, pi/2)", np.array([0.0, np.pi / 2])),
    ]

    # 2. 固定种子生成 10 组角度（推荐用 default_rng，每次运行结果完全一致）
    rng = np.random.default_rng(seed=42)
    random_qs = rng.uniform(-np.pi, np.pi, size=(10, 2))  # 10 行，每行是 (q1, q2)，单位 rad
    for i, q in enumerate(random_qs, start=1):
        cases.append((f"seed_{i:02d}", q))

# 3. 容差设定（单位：m）与逐组比对
    atol = 1e-12   # 两个数学恒等公式在 float64 下的差值一般为 0 ~ 1e-15 m
    max_err = 0.0

    for name, q in cases:
        p_geo = fk_xy(q)               # 你的直接几何法
        p_rt = fk_xy_RT(q, L1, L2)     # 你的矩阵连乘法

        assert p_geo.shape == (2,) and p_rt.shape == (2,)

        # 绝对位置误差（分轴 |dx|, |dy| 与欧氏距离），单位均为 m
        abs_diff = np.abs(p_geo - p_rt)
        err = float(np.linalg.norm(p_geo - p_rt))
        max_err = max(max_err, err)

        # rtol=0.0：只按绝对误差 atol 判定，避免相对误差把阈值悄悄放大
        ok = np.allclose(p_geo, p_rt, rtol=0.0, atol=atol)

        # 用 .2e 显式科学计数法打印误差，防止被上面的 suppress=True 显示成 0.
        print(
            f"{name:<12} | pos={p_geo} m | "
            f"|dx|,|dy|=[{abs_diff[0]:.2e}, {abs_diff[1]:.2e}] m | "
            f"err={err:.2e} m | ok={ok}"
        )

    print(f"\n13 组最大绝对位置误差: {max_err:.2e} m (容差 atol={atol:.0e} m)")
    assert max_err <= atol, "误差超限！先排查公式/弧度/矩阵顺序，不要直接放宽容差。"