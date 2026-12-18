# ROS-04：提示与参考答案

[返回题目](../讲义/ROS-04_URDFXacro与模型.md) · [复盘记录](../练习与复盘记录.md)

<a id="ex1"></a>

## 第 1 题

零位 $q_1 = q_2 = 0$ 时，三个坐标系原点在 `base_link` 下的位置：
- `link1`：`(0, 0, 0)` m
- `link2`：`(0.3, 0, 0)` m（在第二关节转轴处）
- `tool0`：`(0.5, 0, 0)` m（在第二段连杆末端）

把 `link1` 的 `<visual><origin>` 从 `0.15` 改为 `0.2` 后，RViz 里 `link1` 的长方体外观会沿 `+x` 错位 `0.05 m`（一端脱离第一关节，另一端捅过第二关节）；但 `joint_2` 的 `<origin>` 没变，运动学坐标链完全不受影响，因此 `tool0` 的 FK 和 TF 坐标都仍然是 `(0.5, 0, 0)` m。

排错时养成说清楚“哪个标签下的 `<origin>`”（`<joint><origin>` 还是 `<visual><origin>`）的习惯，就不会把外观偏移和骨架偏移搞混。

<a id="ex2"></a>

## 第 2 题

1. **关节名拼错（`joint1`/`joint2` 对不上 `joint_1`/`joint_2`）**：
   `robot_state_publisher` 按名字查表，找不到匹配的活动关节，因此不会在 `/tf` 上发布 `joint_1` 和 `joint_2` 的动态变换（`/tf_static` 里的 `tool_joint` 依然存在）。RViz 中模型会报错缺变换或完全不动。
   - **修复**：核对 `ros2 topic echo /learn_ch2/joint_states` 和 URDF 里的 `<joint name="...">`，统一两边命名（或在中间节点做明确的名字映射），不要按数组下标硬凑。
2. **单位写错（`q1 = 90.0` 当成 `90°`）**：
   ROS 按弧度解释，`90 rad ≈ 5156.6°`（约 14.32 圈再多 `116.6°`），连杆会停在一个完全错误的角位，而不是 `90°`（`π/2 ≈ 1.5708 rad`）。注意 URDF 里的 `<limit>` 只是模型声明，大多数状态发布者和 RViz 不会替你自动拦截或转换超限角度，单位换算（`math.radians(90)`）必须在发消息之前做好。

<a id="ex3"></a>

## 第 3 题

下面是一份完整的最小 `two_r.urdf`，建议先自己写一遍，再对照检查连杆、关节和偏置：

```xml
<?xml version="1.0"?>
<robot name="learning_two_r">
  <link name="base_link"/>
  <link name="link1">
    <visual>
      <origin xyz="0.15 0 0"/>
      <geometry><box size="0.3 0.03 0.03"/></geometry>
    </visual>
  </link>
  <link name="link2">
    <visual>
      <origin xyz="0.1 0 0"/>
      <geometry><box size="0.2 0.025 0.025"/></geometry>
    </visual>
  </link>
  <link name="tool0"/>
  <joint name="joint_1" type="revolute">
    <parent link="base_link"/><child link="link1"/>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="-3.141592653589793" upper="3.141592653589793" effort="1" velocity="1"/>
  </joint>
  <joint name="joint_2" type="revolute">
    <parent link="link1"/><child link="link2"/>
    <origin xyz="0.3 0 0" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="-3.141592653589793" upper="3.141592653589793" effort="1" velocity="1"/>
  </joint>
  <joint name="tool_joint" type="fixed">
    <parent link="link2"/><child link="tool0"/>
    <origin xyz="0.2 0 0" rpy="0 0 0"/>
  </joint>
</robot>
```

先用命令行验证语法和树结构：

```bash
check_urdf two_r.urdf
```

在 `trajectory_demo` 的 launch 文件里读取安装好的 URDF 并加入 `robot_state_publisher`（片段示例，`urdf_path` 为通过 `get_package_share_directory("trajectory_demo")` 拼出的 `Path`）：

```python
from launch_ros.actions import Node

robot_xml = urdf_path.read_text(encoding="utf-8")
model_node = Node(
    package="robot_state_publisher",
    executable="robot_state_publisher",
    namespace="learn_ch2",
    parameters=[{"robot_description": robot_xml}],
    output="screen",
)
```

对应的 W03 FK 基准值（可直接调用 `学习记录/练习/W3_code/kinematics.py` 的 `fk_xy`）：
- `q = (0, 0)` → `(0.5, 0.0, 0.0)` m
- `q = (π/2, 0)` → `(0.0, 0.5, 0.0)` m
- `q = (0, π/2)` → `(0.3, 0.2, 0.0)` m

启动状态源和 `robot_state_publisher` 后，在另一终端运行：

```bash
ros2 run tf2_ros tf2_echo base_link tool0
```

和上面三组数值比对，误差应在 `1e-6 m` 以内。如果 `tf2_echo` 报错缺 `base_link → link1` 等活动边（只有 `/tf_static` 的 `link2 → tool0`），先查 `/learn_ch2/joint_states` 有没有发数据、关节名是不是 `joint_1`/`joint_2`、两个节点是不是都在 `learn_ch2` 命名空间下。

<a id="ex4"></a>

## 第 4 题

在 `<robot>` 根标签里加上 Xacro 命名空间声明，并定义属性 `l1`：

```xml
<robot name="learning_two_r" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <xacro:property name="l1" value="0.3"/>
  ...
```

需要同步改用 `${l1}` 的三处位置：
1. `link1` 的 `<geometry><box size="${l1} 0.03 0.03"/></geometry>`（只影响外观长度）
2. `link1` 的 `<visual><origin xyz="${l1/2} 0 0"/>`（只影响外观居中对齐）
3. `joint_2` 的 `<origin xyz="${l1} 0 0" rpy="0 0 0"/>`（**真正改变运动学长度**）

把 `l1` 改成 `0.4` 后，展开并检查：

```bash
xacro two_r.urdf.xacro > two_r.expanded.urdf
check_urdf two_r.expanded.urdf
```

展开后确认 `link1` 的 box 变成 `0.4`、visual origin 变成 `0.2`、`joint_2` origin 变成 `0.4`；此时零位 `tool0` 变为 `(0.6, 0, 0)` m。
