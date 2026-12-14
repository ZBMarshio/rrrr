import numpy as np

def rigid_inverse(T):
    T = np.asarray(T, dtype=float)
    if T.shape != (4, 4):
        raise ValueError("expected a 4x4 rigid transform")
    R = T[:3, :3]
    p = T[:3, 3]
    result = np.eye(4)
    result[:3, :3] = R.T
    result[:3, 3] = -R.T @ p
    return result

if __name__ == "__main__":
    # 对含有平移的
    T_A_B = np.array([
    [0, -1, 0, 1],
    [1, 0, 0, 0],
    [0, 0, 1, 0.5],
    [0, 0, 0, 1],])
    T_A_B_inv = rigid_inverse(T_A_B)
    print(np.eye(4) == T_A_B @ T_A_B_inv)
