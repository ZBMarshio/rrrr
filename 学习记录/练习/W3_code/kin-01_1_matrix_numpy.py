import numpy as np

R_A_B = np.array([
    [0, -1, 0],
    [1, 0, 0],
    [0, 0, 1],
])

p_A_B = np.array([1, 0, 0.5])

T_A_B = np.eye(4)       # 生成单位矩阵用来拼接齐次变换矩阵
T_A_B[:3, :3] = R_A_B   # 前3x3区域填入旋转矩阵
T_A_B[:3, 3] = p_A_B    # 第四列前三行填入向量

# 也可以直接写
# T_A_B = np.block([
#     [R_A_B,               p_A_B.reshape(3, 1)],
#     [np.zeros((1, 3)),    np.ones((1, 1))    ]
# ])

p_B = np.array([1.0, 0.0, 2.0])
p_B_tilde = p_B_homo = np.append(p_B, 1.0)  # 补成齐次

# 正算
p_A_tilde = T_A_B @ p_B_tilde
p_A = p_A_tilde[:3]

print("正算的结果为p_A=", p_A)

# 逆算
T_B_A = np.linalg.inv(T_A_B)    # 逆
p_B_convert_tilde = T_B_A @ p_A_tilde
p_convert = p_B_convert_tilde[:3]

print("逆算的结果为p_B=", p_convert)
