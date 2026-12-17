import numpy as np

def Rz(theta):
    rz = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1],
    ])
    return rz

def rotation_angle_error(R1: np.ndarray, R2: np.ndarray, degrees: bool = False) -> float:
    """
    计算两个 3x3 旋转矩阵之间的最小旋转角误差（范围 [0, pi] 或 [0, 180°]）
    """
    R_err = R1.T @ R2
    cos_theta = (np.trace(R_err) - 1.0) / 2.0
    # 防止浮点误差超出 [-1, 1] 导致 arccos 返回 NaN
    cos_theta = np.clip(cos_theta, -1.0, 1.0)
    angle_rad = float(np.arccos(cos_theta))
    return np.degrees(angle_rad) if degrees else angle_rad


if __name__ == "__main__":
    deg1, deg2 = 179.0, -179.0

    # 直接角度相减
    direct_diff = abs(deg1 - deg2)

    # 通过旋转矩阵计算最小旋转角差
    R1 = Rz(np.deg2rad(deg1))
    R2 = Rz(np.deg2rad(deg2))
    min_diff_deg = rotation_angle_error(R1, R2, degrees=True)
    min_diff_rad = rotation_angle_error(R1, R2, degrees=False)

    print(f"直接角度相减结果: {direct_diff:.2f}°")
    print(f"旋转矩阵最小角差: {min_diff_deg:.2f}° ({min_diff_rad:.6f} rad)")