# ROS-05：TF2 与坐标查询——先写清方向，再调 API

[学习指南](../学习指南.md) · [知识索引](../知识索引.md#ros-05) · [提示与答案](../参考答案/ROS-05_参考答案.md) · [时间](ROS-06_时间戳同步与时钟.md)

<a id="intro"></a>

## 这一节解决什么问题

上一节 `ROS-04` 里，`robot_state_publisher` 已经把 2R 机械臂各连杆的坐标关系持续发到了 `/tf` 和 `/tf_static`。在真实机器人系统里，不同模块说的是不同坐标系下的话：相机识别出的物体坐标在 `camera_optical` 下，机械臂末端在 `tool0` 下，而控制和规划需要把它们统一换算到 `base_link` 下。

**TF2** 就是 ROS 2 里专门管理这棵“随时间变化的坐标系树”的系统。这一节解决两个具体问题：
1. 调用 `lookup_transform` 时，怎么保证两个坐标系参数永远不写反；
2. `Buffer`、`TransformListener` 和时间戳参数 `Time()` 各自起什么作用，查不到变换时怎么看懂报错。

W04 先用它查询 `base_link → tool0`，和 W03 的 `kinematics.py` 做数值对照（顺带收口 W03 顺延过来的 `KIN-01 #4` 和 `KIN-02 #2`）；第二阶段接相机时用的完全是同一套方法。

## 官方资料怎么查

| 官方资料 | 遇到什么时查它 |
|---|---|
| [TF2 Python listener](https://github.com/ros2/ros2_documentation/blob/jazzy/source/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.rst) | 查在 Python 节点里怎么建 `Buffer`、`TransformListener`，以及怎么 `try/except` 捕获异常 |
| [Jazzy Buffer 源码与注释](https://github.com/ros2/geometry2/blob/jazzy/tf2_ros_py/tf2_ros/buffer.py) | 记不清 `lookup_transform(target_frame, source_frame, time, timeout)` 的参数顺序和含义时直接看源码注释 |
| [REP-103 坐标与单位标准](https://github.com/ros-infrastructure/rep/blob/master/rep-0103.rst) | 查 ROS 统一的单位（m/rad）、右手系约定，以及相机 `optical` 坐标系轴向 |
| [robot_state_publisher README](https://github.com/ros/robot_state_publisher/blob/jazzy/README.md) | 查哪些边发在 `/tf_static`、哪些边发在 `/tf` |

配套阅读：[ROS-05 英文骨架](ROS-05_英文骨架.md)（五篇官方教程，127 个原文块 + 53 段代码，按 `[n]` 编号，每篇从 1 重新开始）；译文回填后由脚本合并成 `ROS-05_官方教程双语.md`。给翻译模型的提示词见 [ROS-05_双语材料提示词.md](ROS-05_双语材料提示词.md)。

## `lookup_transform` 的方向：和 W03 的矩阵一一对应

回想你在 W03（`KIN-01`）里已经用熟的约定——矩阵 $T_{A,B}$ 把 **B 坐标系下的点** 变到 **A 坐标系下**（下标就近相消）：

```text
p_base = T_base_camera @ p_camera
```

ROS 2 的 `lookup_transform` 参数顺序和这个下标**完全一致**：**第一个参数放左边（目标系），第二个参数放右边（源系）**。

```python
tf_msg = tf_buffer.lookup_transform(
    target_frame="base_link",       # 第 1 个参数：你想把点变到哪个坐标系（左下标）
    source_frame="camera_optical",  # 第 2 个参数：点原本在哪个坐标系里（右下标）
    time=stamp,                     # 第 3 个参数：查询哪一时刻的变换
)
```

别按英文语序死读成“from base to camera”——那样正好会读反！记成“**把第 2 个系里的点，变到第 1 个系里**”就不会错。

### 返回的 `TransformStamped` 里每个字段对应什么

`lookup_transform("base_link", "camera_optical", stamp)` 返回的是 `geometry_msgs/msg/TransformStamped`，它就是矩阵 $T_{\text{base,camera}}$ 的消息版：

| 消息字段 | 在上面这句调用里的值 | 对应矩阵 $T_{\text{base,camera}}$ 的含义 |
|---|---|---|
| `header.frame_id` | `"base_link"` | 目标坐标系（父/参考系） |
| `child_frame_id` | `"camera_optical"` | 源坐标系（子系） |
| `transform.translation.{x,y,z}` | 平移向量（m） | 矩阵平移列 $p_{\text{base,camera}}$，即子系原点在目标系里的位置 |
| `transform.rotation.{x,y,z,w}` | 单位四元数 | 矩阵旋转块 $R_{\text{base,camera}}$ 的四元数表示 |

**用我们的 2R 零位一眼验真**：零位 $q=(0,0)$ 时，`tool0` 在基座前方 `+0.5 m` 处。
- 调 `lookup_transform("base_link", "tool0", Time())`：返回 `translation = (+0.5, 0, 0)`——把 `tool0` 的原点 `(0, 0, 0)` 变到 `base_link` 下，正好得到 `(+0.5, 0, 0)`。
- 如果写反成 `lookup_transform("tool0", "base_link", Time())`：返回的是 `(-0.5, 0, 0)`——那是 `base_link` 原点在 `tool0` 眼里的位置。遇到不确定方向时，拿这样一个已知点试一下最可靠。

## `Buffer`、`TransformListener` 和 `Time()` 各自在干什么

在 Python 节点里使用 TF2，最小骨架只需要这几行：

```python
from rclpy.time import Time
from tf2_ros import Buffer, TransformListener

# 在节点 __init__ 中创建一次即可：
self.tf_buffer = Buffer()                                   # 本地时间缓存（默认存最近 10 秒的 TF 树）
self.tf_listener = TransformListener(self.tf_buffer, self)  # 后台订阅 /tf 和 /tf_static，收到就写进 buffer

# 需要查变换时，直接问 buffer：
tf_msg = self.tf_buffer.lookup_transform("base_link", "tool0", Time())
```

拆开看三件事：

1. **`TransformListener` 负责收，`Buffer` 负责存和算**
   - `TransformListener` 会悄悄在后台替你的节点订阅 `/tf` 和 `/tf_static`，把收到的每一条边塞进 `Buffer`。
   - 你调用 `tf_buffer.lookup_transform("base_link", "tool0", ...)` 时，即便 `/tf` 里只有 `base_link→link1`、`link1→link2`、`link2→tool0` 三段独立的边，`Buffer` 也会自动顺着树把它们连乘成一条总变换；如果请求的时刻正好落在两帧 `/tf` 之间，它还会自动做插值。
2. **`Time()`（零时间）和具体时间戳 `stamp` 的区别**
   - `rclpy.time.Time()` 的秒和纳秒都是 `0`，在 TF2 里是一个特殊指令：“**给我缓存里最新的一份变换**”。
   - 机械臂停着不动、或者命令行用 `tf2_echo` 看当前姿态时，取最新变换完全没问题。
   - 但如果机械臂或相机正在运动，相机在 `t = 10.0 s` 拍了一张图识别出目标，就必须传图像自带的时间戳 `Time.from_msg(msg.header.stamp)` 去查 `10.0 s` 那一刻的位姿。如果改用 `Time()` 取了 `10.2 s` 的最新位姿，算出来的坐标就会把这 `0.2 s` 走过的位移全算错进去。
3. **每个 `child_frame_id` 只能有一个发布来源**
   - TF2 是一棵树，一个子坐标系只能挂在一个父坐标系下。不要让 `robot_state_publisher`、rosbag 回放和手写 broadcaster 同时发布同一条边（比如都在发 `link1 → link2`），否则后到的消息会不断覆盖先到的，数值会来回跳变。

## 写代码和排错时最容易踩的 5 个坑

1. **四元数分量顺序 `(x, y, z, w)` 与 $q / -q$ 等价**
   - ROS 2 的 `geometry_msgs/Quaternion` 字段顺序是 `(x, y, z, w)`，`scipy.spatial.transform.Rotation.from_quat([x, y, z, w])` 默认也是 `(x, y, z, w)`；但很多教材、Eigen、MuJoCo 用的是 `(w, x, y, z)`，跨库传数前一定要核对顺序。
   - 合法旋转四元数必须是单位长度（$x^2+y^2+z^2+w^2=1$），且 **$q$ 和 $-q$ 表示完全相同的三维旋转**（就像转 $0^\circ$ 和转 $360^\circ$ 朝向一样），因此不能直接拿 `q1 - q2` 来判断两个姿态差多少。
2. **看懂 TF2 的三类常见异常，别一报错就改成 `Time()`**
   - `LookupException`：帧名拼错了（如 `tool0` 写成 `tool_0`），或者节点刚启动还没收到第一条 `/tf`。
   - `ConnectivityException`：两个帧都在树里，但中间断了（比如没起 `robot_state_publisher`，导致 `base_link` 和 `link1` 之间缺边，变成了两棵孤立的树）。
   - `ExtrapolationException`：请求的 `stamp` 太老（超过 `Buffer` 默认 10 秒缓存），或者太新（比缓存里最新的 `/tf` 还超前——常见于网络延迟，或部分节点开了 `use_sim_time` 导致时钟域不一致）。
3. **别在单线程回调里给 `lookup_transform` 传 `timeout` 死等**
   - 在 ROS 2 默认的单线程执行器（`SingleThreadedExecutor`）下，你的订阅回调和 `TransformListener` 收 `/tf` 的回调排队共用**同一条线程**。
   - 如果你在回调里写 `lookup_transform(..., timeout=Duration(seconds=1.0))`，主线程就会原地干等 1 秒，`TransformListener` 根本抢不到线程去收新 `/tf`，结果白白卡满 1 秒照样超时。
   - 稳妥做法：回调里先用不带 `timeout` 的非阻塞查询，查不到就打日志直接 `return`；确实需要等待时再改用定时器轮询或 `MultiThreadedExecutor`。
4. **`frame_id` 不会自动加 `namespace` 前缀**
   - 和 `ROS-04` 呼应：话题 `/learn_ch2/joint_states` 受命名空间影响，但消息里的 `header.frame_id` 写的是 `"base_link"`，查询时直接传 `"base_link"`，不要自己脑补成 `"/learn_ch2/base_link"`。
5. **相机 `optical` 坐标系轴向与机器人本体不同（REP-103）**
   - 机器人本体惯例是 **x 朝前、y 朝左、z 朝上**；但相机像素平面习惯 x 向右、y 向下，所以 ROS 定义相机光学系 `camera_optical` 为 **z 朝镜头正前方、x 朝图像右边、y 朝图像下边**。第二阶段接相机时，机身 `camera_link` 到 `camera_optical` 之间会多一个固定的旋转变换，别当成坐标轴平行直接相加。

## 练习

<a id="ex1"></a>

### 第 1 题：先说清 `lookup_transform` 的查询方向（约 15 分钟，可顺带收口 `KIN-01 #4`）

**为什么要做**：写 TF2 代码最容易犯的错就是把 `target_frame` 和 `source_frame` 写反，或者以为调完 `lookup_transform` 点就已经变过去了。把这题说透，W03 留下的 `KIN-01 #4` 也就同步解决了。

**任务**：对比下面两条查询：

```python
tf_buffer.lookup_transform("base_link", "camera_optical", stamp)
tf_buffer.lookup_transform("camera_optical", "base_link", stamp)
```

1. 它们分别返回哪个数学矩阵（$T_{\text{base,camera}}$ 还是 $T_{\text{camera,base}}$），各自能把哪个坐标系下的量变换到哪里？
2. 现在你拿到一个相机坐标下的目标点 `p_camera`，该调哪一条？拿到返回的 `TransformStamped` 后，点本身变过去了吗？下一步还要做什么（并说明“点”和“纯方向向量”在应用变换时有什么区别）？

<a id="ex2"></a>

### 第 2 题：手算一组 3D 变换、逆变换与四元数（约 25 分钟，可顺带收口 `KIN-02 #2`）

**为什么要做**：TF2 返回的旋转是四元数 `(x, y, z, w)`，不是 3×3 矩阵。把 W03 熟悉的齐次矩阵手算和四元数转换合在一道题里跑通，以后看 `tf2_echo` 输出的 quaternion 就能立刻对应上实际转角。

**任务**：相机坐标系 `camera_optical` 相对基座 `base_link` 的平移为 `(1, 0, 0.5) m`，相对基座绕 `+z` 轴正转 `90°`。相机里测得一个目标点 `p_camera = (1, 0, 2) m`。
1. 写出齐次矩阵 $T_{\text{base,camera}}$，手算该点在基座下的坐标 `p_base`，再用逆变换算回 `p_camera` 检查是否还原。
2. 按 ROS / SciPy 的 `(x, y, z, w)` 顺序写出绕 `+z` 轴转 `90°` 的单位四元数 $q$。
3. 在 `embodied-learn` 环境中用 `scipy.spatial.transform.Rotation` 验证：$q$ 与 $-q$ 转出的旋转矩阵完全一致、但直接做 `q - (-q)` 不为零；再传入零四元数 `[0, 0, 0, 0]`，观察库如何报错拒绝（同步完成 `KIN-02 #2`）。

<a id="ex3"></a>

### 第 3 题：查询采集时刻报错时，能不能改成 `Time()` 凑合跑？（约 20 分钟）

**为什么要做**：调试 TF 时经常遇到“按消息时间戳查报错，改成 `Time()` 就不报错了”。这道题帮你区分哪些情况可以跨时刻用、哪些情况强行用最新值会引入运动误差。

**任务**：一张相机图像采集于 `t = 10.0 s`，此时机械臂或相机正在移动；节点处理到这张图时，`Buffer` 里的最新 TF 已经更新到 `t = 10.2 s`。按 `t = 10.0 s` 查询失败，改成 `Time()` 后不再报错。
1. 列出至少三项遇到这种失败时应该排查的具体线索（结合时间戳、缓存窗口、时钟域、帧名和回调阻塞去想）。
2. 什么情况下固定相机的静态外参可以跨时刻复用？什么情况下即使相机本身是固定不动的，整条查询链路里依然包含会随时间变化的动态边？

<a id="ex4"></a>

### 第 4 题（进阶/选做）：在订阅节点里按时间戳查询 TF（约 30 分钟）

**为什么要做**：前面都是在命令行用 `tf2_echo` 看结果，这道题把 `Buffer`、`TransformListener`、非阻塞查询和异常处理真正写进自己的节点里。

**任务**：
1. 写一个 ROS 2 学习节点，订阅 `geometry_msgs/msg/PointStamped`（也可以先用离线 `Buffer.set_transform()` 手动塞入第 2 题的已知变换，验证完坐标计算逻辑再接真实话题和 `TransformListener`）。
2. 在回调里取出消息自带的 `msg.header.frame_id` 和 `msg.header.stamp`，用非阻塞方式查询到 `base_link` 的变换，把点变换到 `base_link` 并打印结果；如果抛出 `TransformException`，打印警告日志并直接 `return`（不要静默沿用上一帧的旧结果）。
3. 分别测一次正常点（与第 2 题手算结果对照）和一次异常点（拼错 `frame_id` 或给一个过期时间戳），保留正常输出和失败日志。

## 一分钟回顾

写 TF 查询前，先在纸上写一句 `p_target = T_target_source @ p_source`：
- 左边下标放 `lookup_transform` 第 1 个参数，右边下标放第 2 个参数；
- 传时间前先问自己一句：“我要的是数据采集那一刻的位姿，还是此刻最新的位姿？”。
