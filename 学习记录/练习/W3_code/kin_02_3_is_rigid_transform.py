import numpy as np

def is_rigid_transform(T, atol=1e-8):
    T = np.asarray(T, dtype=float)
    if T.shape != (4, 4) or not np.isfinite(T).all():
        return False
    if not np.allclose(T[3], [0, 0, 0, 1], atol=atol, rtol=0):
        return False
    R = T[:3, :3]
    return (
        np.allclose(R.T @ R, np.eye(3), atol=atol, rtol=0)
        and abs(np.linalg.det(R) - 1.0) <= atol
    )