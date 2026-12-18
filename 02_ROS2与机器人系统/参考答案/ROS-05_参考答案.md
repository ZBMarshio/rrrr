# ROS-05：提示与参考答案

[返回题目](../讲义/ROS-05_TF2与坐标查询.md) · [复盘记录](../练习与复盘记录.md)

<a id="ex1"></a>

## 第 1 题

1. **两条调用的区别**：
   - `lookup_transform("base_link", "camera_optical", stamp)` 返回 $T_{\text{base,camera}}$，用来把 **`camera_optical` 下的量变到 `base_link` 下**。
   - `lookup_transform("camera_optical", "base_link", stamp)` 返回 $T_{\text{camera,base}}$，用来把 **`base_link` 下的量变到 `camera_optical` 下**。
2. **选择与下一步**：
   - 要把相机下的目标点 `p_camera` 变到基座下，选**第一条**。
   - `lookup_transform` 只把“坐标变换关系（`TransformStamped`）”查回来，点本身还没有变过去；接下来还要用平移和旋转真正作用到点上（如 `tf2_geometry_msgs.do_transform_point`，或转成 4×4 矩阵做 `T @ [x, y, z, 1]`）。
   - **点 vs 纯方向向量**：位置点既要旋转又要加平移（齐次坐标末位补 `1`）；纯方向向量（如法向量、速度方向）只需要乘旋转矩阵，不能加原点平移（齐次坐标末位补 `0`）。

<a id="ex2"></a>

## 第 2 题

1. **齐次矩阵与坐标验证**：

```python
import numpy as np
from scipy.spatial.transform import Rotation

T = np.array([
    [0.0, -1.0, 0.0, 1.0],
    [1.0,  0.0, 0.0, 0.0],
    [0.0,  0.0, 1.0, 0.5],
    [0.0,  0.0, 0.0, 1.0],
])
p_camera = np.array([1.0, 0.0, 2.0, 1.0])
p_base = T @ p_camera            # -> [1.0, 1.0, 2.5, 1.0]
p_back = np.linalg.inv(T) @ p_base  # -> [1.0, 0.0, 2.0, 1.0]
```

得到基座坐标 `p_base = (1, 1, 2.5)` m，逆变换后精确恢复为 `(1, 0, 2)` m。

2. **四元数验证（同步对应 `KIN-02 #2`）**：
   绕 `+z` 轴旋转 $\theta = 90^\circ = \pi/2$ 的单位四元数按 `(x, y, z, w)` 顺序为：
   $$q = \left(0,\; 0,\; \sin\frac{\pi}{4},\; \cos\frac{\pi}{4}\right) = \left(0,\; 0,\; \frac{\sqrt{2}}{2},\; \frac{\sqrt{2}}{2}\right) \approx (0,\; 0,\; 0.7071,\; 0.7071)$$

```python
q = np.array([0.0, 0.0, np.sqrt(0.5), np.sqrt(0.5)])
R1 = Rotation.from_quat(q).as_matrix()
R2 = Rotation.from_quat(-q).as_matrix()
print(np.allclose(R1, R2))   # True：q 与 -q 表示完全相同的旋转
print(np.linalg.norm(q - (-q)))  # 2.0：但直接相减并不为零！

# 传入零四元数：SciPy 会直接抛出 ValueError: Found zero norm quaternions
Rotation.from_quat([0.0, 0.0, 0.0, 0.0])
```

<a id="ex3"></a>

## 第 3 题

1. **查 `t = 10.0 s` 失败时应排查的线索（至少列出三项）**：
   - **缓存窗口**：处理延迟太大，`t = 10.0 s` 是否已经掉出 `Buffer` 默认 10 秒的历史缓存；
   - **时钟域是否统一**：发图节点和发 TF 节点是否一个用了系统时间、一个开了 `use_sim_time`（时钟不同步会直接触发 `ExtrapolationException`）；
   - **TF 发布频率与延迟**：`/tf` 是否发得太慢或到达比图像晚；
   - **帧名与树连通性**：请求的 `frame_id` 是否有拼写错误，或中间某条边断连；
   - **回调阻塞**：单线程执行器下是否有回调在阻塞，导致 `TransformListener` 没及时收到新 `/tf`。
2. **什么时候能跨时刻，什么时候不能**：
   - **可以跨时刻**：相机刚性固定在静止基座上，且你只查 `base_link ← camera_optical` 这条纯静态外参边（发在 `/tf_static`），它不随时间变化。
   - **不能跨时刻（链上仍有动态边）**：基座自己在移动（移动底盘）、相机装在机械臂末端（眼在手上 `eye-in-hand`），或者虽然相机固定在桌面上，但你想把目标点变到正在运动的 `tool0` 坐标系下——只要查询路径中经过哪怕一条动态边，拿 `t = 10.2 s` 的位姿去算 `t = 10.0 s` 的点就会引入运动错位误差。

<a id="ex4"></a>

## 第 4 题

在已创建 `self.tf_buffer = Buffer()` 和 `self.tf_listener = TransformListener(self.tf_buffer, self)` 的节点里，订阅回调可写成下面这样（非阻塞查询，失败即打警告返回）：

```python
from rclpy.time import Time
from tf2_ros import TransformException

def on_point(self, msg):
    stamp = Time.from_msg(msg.header.stamp)
    try:
        transform = self.tf_buffer.lookup_transform(
            "base_link", msg.header.frame_id, stamp
        )
    except TransformException as exc:
        self.get_logger().warning(f"TF 查询失败: {exc}")
        return
    # 下一步：将 transform（平移 + 四元数旋转）应用到 msg.point 并打印/记录
    self.transform_and_log(msg, transform)
```

如果想先不启动网络、单独测变换逻辑，可以在脚本里新建一个 `Buffer()`，构造一条 `header.frame_id="base_link"`、`child_frame_id="camera_optical"` 的 `TransformStamped`（填入第 2 题的平移和四元数），调用 `tf_buffer.set_transform(tf_msg, "test")` 塞进去，再调 `lookup_transform` 验证计算结果；单元测试通过后再切回带 `TransformListener` 的完整节点验证真实话题收发。
