import numpy as np
import math

# 设置打印精度，抑制浮点误差（例如 cos(pi/2) 算出的 6.12e-17 显示为 0）
np.set_printoptions(precision=4, suppress=True)

def Rz(theta):
    rz = np.array([
        [math.cos(theta), -math.sin(theta), 0],
        [math.sin(theta), math.cos(theta), 0],
        [0, 0, 1],
    ])
    return rz

def Rx(theta):
    rx = np.array([
        [1, 0, 0],
        [0, math.cos(theta), -math.sin(theta)],
        [0, math.sin(theta), math.cos(theta)],
    ])
    return rx

p_1 = np.array([1, 0, 0])
p_2 = np.array([0, 1, 0])

if __name__ == "__main__":
    print("Rz(90deg)@[1, 0, 0]=", Rz(90)@p_1)
    # 预测：绕着z轴逆时针旋转90deg
    print("Rz(pi/2)@[1, 0, 0]=", Rz(math.pi/2)@p_1)

    # 旋转两次，坐标轴不动，只有向量在旋转，从最近的开始作用
    # 预测：先绕x轴逆时针旋转90deg，得到[0,0,1]；再绕着z轴逆时针旋转90deg，得到[0,0,1]
    print("Rz(pi/2)@Rx(pi/2)@[0, 1, 0]=", Rz(math.pi/2)@Rx(math.pi/2)@p_2)
    # 预测：先绕z轴逆时针旋转90deg，得到[-1,0,0]；再绕着x轴逆时针旋转90deg，得到[-1,0,0]
    print("Rx(pi/2)@Rz(pi/2)@[0, 1, 0]=", Rx(math.pi/2)@Rz(math.pi/2)@p_2)