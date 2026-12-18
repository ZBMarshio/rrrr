# ROS-04：URDF、Xacro 与机器人模型

[学习指南](../学习指南.md) · [知识索引](../知识索引.md#ros-04) · [提示与答案](../参考答案/ROS-04_参考答案.md) · [TF2](ROS-05_TF2与坐标查询.md)

<a id="intro"></a>

## 这一节解决什么问题

在 W02 里，你已经能用 `state_source` 往 `/learn_ch2/joint_states` 发布关节角；在 W03 里，你也自己写了 `kinematics.py` 计算 2R 机械臂的末端位置。但 ROS 2 系统（以及 RViz）目前还不知道“这台机械臂有几节、每节多长、关节绕哪根轴转”。

这一节用 **URDF** 把 W03 的平面 2R 机械臂写成一份 ROS 2 看得懂的模型文件，交给 `robot_state_publisher` 结合 `JointState` 自动算出所有连杆位姿并发布到 TF，最后在 RViz 里看到它动起来，并把 ROS 算出的末端位置和你 W03 手写的 FK 数值逐一核对。

## 官方资料怎么查

| 官方资料 | 遇到什么时查它 |
|---|---|
| [URDF 与 robot_state_publisher 教程](https://github.com/ros2/ros2_documentation/blob/jazzy/source/Tutorials/Intermediate/URDF/Using-URDF-with-Robot-State-Publisher-py.rst) | 查 URDF 基本写法、在 launch 里加载 URDF、`setup.py` 如何安装模型文件 |
| [robot_state_publisher README](https://github.com/ros/robot_state_publisher/blob/jazzy/README.md) | 查它读什么参数（`robot_description`）、订阅什么话题（`joint_states`）、往哪发布（`/tf`、`/tf_static`） |
| [Jazzy 教程中的 URDF 专题](https://docs.ros.org/en/jazzy/Tutorials.html) | 按标题查 `<visual>`、`<joint>` 和 Xacro 语法；惯性/动力学部分 W07 再补 |

配套阅读：[ROS-04 英文骨架](ROS-04_英文骨架.md)（四篇官方教程，135 个原文块 + 44 段代码，按 `[n]` 编号，每篇从 1 重新开始）；译文回填后由脚本合并成 `ROS-04_官方教程双语.md`。给翻译模型的提示词见 [ROS-04_双语材料提示词.md](ROS-04_双语材料提示词.md)。

## 用 2R 模型看懂 URDF 的核心结构

先明确我们要描述的机构骨架——沿用 W03 同一套平面 2R 约定（$L_1 = 0.3\text{ m}$、$L_2 = 0.2\text{ m}$，两个旋转轴都沿 `+z`）：

```text
base_link ──[joint_1: revolute, 原点 (0, 0, 0), 绕 +z]────▶ link1
link1     ──[joint_2: revolute, 原点 (0.3, 0, 0), 绕 +z]──▶ link2
link2     ──[tool_joint: fixed, 原点 (0.2, 0, 0)]─────────▶ tool0
```

落到 URDF 文件里，核心就是 `<link>` 和 `<joint>` 两种标签。下面截取 `link1` 和 `joint_2` 这两段实际 XML，把最容易混淆的字段一次对上号：

```xml
<!-- link1：第一段连杆，本身定义了一套叫 link1 的坐标系 -->
<link name="link1">
  <visual>
    <!-- 长方体默认中心在 (0,0,0)；往 +x 挪 0.15m，正好铺在 x=0 到 x=0.3m 之间 -->
    <origin xyz="0.15 0 0" rpy="0 0 0"/>
    <geometry>
      <box size="0.3 0.03 0.03"/>
    </geometry>
  </visual>
</link>

<!-- joint_2：连接 link1 和 link2 的旋转关节 -->
<joint name="joint_2" type="revolute">
  <parent link="link1"/>
  <child link="link2"/>
  <!-- 决定运动学！零位时，link2 的坐标系原点落在 link1 的 +x 方向 0.3m 处 -->
  <origin xyz="0.3 0 0" rpy="0 0 0"/>
  <!-- 在 joint_2 自身坐标系下绕 +z 轴旋转 -->
  <axis xyz="0 0 1"/>
  <limit lower="-3.141592653589793" upper="3.141592653589793" effort="1" velocity="1"/>
</joint>
```

对照上面这段 XML，把四个核心概念拆开看：

1. **`<link>` 和 `<joint>` 各自管什么**
   - `<link>` 定义一个刚体以及附着在它上面的坐标系（如 `base_link`、`link1`）。
   - `<joint>` 定义父子连杆的连接关系（`<parent>` / `<child>`）、运动类型（`revolute` 旋转、`prismatic` 平移、`fixed` 固连）、转轴方向（`<axis>`）和限位（`<limit>`）。
2. **`<visual>`、`<collision>`、`<inertial>` 分别给谁用**
   - `<visual>`：**画图用**，给 RViz 渲染机器人外观。
   - `<collision>`：**算碰撞用**，给避障规划器（如 MoveIt）或仿真器做碰撞检测，通常会比外观更简化。
   - `<inertial>`：**物理仿真用**，记录质量、质心和惯性张量，给 Gazebo/MuJoCo 算重力和动力学。
   - W04 我们只在 RViz 里看运动学位置，不做碰撞检测也不跑动力学仿真，所以现在只写 `<visual>` 就够了；等后续进入物理仿真阶段再补后两项。
3. **`<joint>` 里的 `<origin>` vs `<visual>` 里的 `<origin>`（最容易混）**
   - `<joint><origin>` 决定**运动学骨架**：它规定关节角为 0 时，子坐标系原点相对父坐标系在哪里。上面 `joint_2` 的 `xyz="0.3 0 0"` 正好对应你在 W03 写的齐次矩阵 `TransX(L1)`；关节转动会在这个位置上继续叠加。
   - `<visual><origin>` 只管**贴皮（摆正几何体外观）**：URDF 的 `<box>` 默认以几何中心为原点。如果 `link1` 的方块长 `0.3 m` 但 `<visual><origin>` 留成 `0 0 0`，方块就会从 `-0.15 m` 伸到 `+0.15 m`，一半捅进基座后面。把它设成 `xyz="0.15 0 0"` 只是让方块视觉上铺在 `0` 到 `0.3 m` 之间。**只改 `<visual><origin>` 只会挪动画面里的方块，不会改变任何关节或末端 `tool0` 的数学坐标。**
4. **为什么一定要多建一个 `tool0`，不能直接查 `link2`**
   - 看上面的骨架图：`joint_2` 把 `link2` 的坐标系原点放在了第二关节转轴处（距离 `base_link` 只有 `0.3 m`），而不是第二根连杆的远端。
   - 必须通过固定关节 `tool_joint`（沿 `link2` 的 `+x` 再平移 `0.2 m`）引出 `tool0`。查询末端位姿时要查 `base_link → tool0`；错查 `link2` 会刚好少掉一整段 `L2 = 0.2 m`。

## 状态怎样让模型在 RViz 里动起来

URDF 本身只是一份静态 XML 文件。让它动起来靠的是官方节点 `robot_state_publisher`，整个数据链正好接上你在 W02 搭的 `trajectory_demo`：

```text
two_r.urdf ──(参数 robot_description)──▶ robot_state_publisher ──▶ /tf_static (固定关节: tool_joint)
                                                ▲               ──▶ /tf        (活动关节: joint_1, joint_2)
state_source ──(/learn_ch2/joint_states)────────┘               ──▶ /learn_ch2/robot_description (供 RViz 读外观)
```

- **读取模型**：在 launch 里把 `two_r.urdf` 的文本内容作为 `robot_description` 参数传给 `robot_state_publisher`；它同时会把这份模型发到同命名空间下的 `robot_description` 话题，供 RViz 读取外观。
- **订阅关节角**：把 `robot_state_publisher` 放到 `namespace="learn_ch2"` 下时，它默认订阅的相对话题 `joint_states` 会自动变成 `/learn_ch2/joint_states`，正好接上 W02 的 `state_source`。
- **计算并发布 TF**：它内部替你做正运动学——固定关节（`tool_joint`）发到 `/tf_static`，活动关节（`joint_1`、`joint_2`）每收到新角度就重新计算并发到 `/tf`。
- **在 RViz2 里看模型**：终端运行 `rviz2` 后按三步配置即可：
  1. 左侧 `Global Options → Fixed Frame` 改成 `base_link`；
  2. 点击 `Add` 添加 `RobotModel`，将其 `Description Topic` 设为 `/learn_ch2/robot_description`；
  3. 点击 `Add` 添加 `TF`（可勾选 `Show Names`），就能同时看到 4 套坐标轴和两段连杆方块。

## 动手前先避开的 6 个实际细节

1. **单位一律用米（m）和弧度（rad）**
   URDF 的 `xyz`、`size` 单位是米，`<limit>` 和 `JointState.position` 单位是弧度。如果误把 `90°` 写成 `90.0` 发出去，ROS 会按 `90 rad`（约 14.3 圈多 116.6°）去转，RViz 里机械臂会转到一个完全不对的朝向。
2. **`<axis>` 是关节自身的局部轴，不是世界坐标轴**
   `<axis xyz="0 0 1"/>` 表示“绕当前关节坐标系的 `+z` 轴转”，这个轴会跟着所有父连杆一起转动。我们的平面 2R 因为两个关节都绕 `+z`，局部 `+z` 碰巧始终与世界 `+z` 平行；换成 3D 机械臂时，肩部转完后肘部的局部轴方向就会跟着变。
3. **`JointState.name` 按名字查表，不按数组下标匹配**
   `robot_state_publisher` 是拿消息里的 `msg.name` 去匹配 URDF 的 `<joint name="...">`。如果 URDF 写的是 `joint_1`、`joint_2`，消息里却发成 `joint1`、`joint2`，即使 `position` 数组长度正好是 2，它也会直接忽略——表现是 `/tf` 里压根不发活动关节变换，RViz 里模型卡死不动或提示缺 TF。
4. **不要同时开两个发 `joint_states` 的节点**
   调试时如果一边开着官方滑条工具 `joint_state_publisher_gui`，一边又跑着自己的 `state_source`，两个节点会往同一个 `joint_states` 话题抢着发不同角度，RViz 里的连杆就会在两个姿态之间疯狂抽搐闪烁。每次只留一个状态发布源。
5. **`namespace` 会给话题加前缀，但不会给 TF 坐标系名加前缀**
   给 `robot_state_publisher` 设了 `namespace="learn_ch2"` 后，它订阅 `/learn_ch2/joint_states`、发布 `/learn_ch2/robot_description`，但发到全局 `/tf` 里的 `frame_id` 依然是 `base_link`、`link1`、`link2`、`tool0`，不会自动变成 `learn_ch2/base_link`（多台同名机器人要隔离坐标系，需要额外配置 `frame_prefix` 参数）。
6. **不同工具各查各的，别用错检查手段**
   - `check_urdf two_r.urdf`：只查 XML 语法对不对、所有 `link` 和 `joint` 能不能连成一棵没有环的树；它不会帮你查尺寸写得合不合理。
   - `ros2 run tf2_ros tf2_echo base_link tool0` / `ros2 run tf2_tools view_frames`：查 TF 有没有发出来、变换数值对不对。
   - RViz2：直观检查方块位置、转轴方向和坐标系朝向是否符合预期。
   - **Xacro 展开**：Xacro（`.urdf.xacro`）本质上是带变量和表达式的 XML 模板。排错时运行 `xacro two_r.urdf.xacro > two_r.expanded.urdf`，直接看展开后的纯 URDF 文件最清楚。

## 练习

<a id="ex1"></a>

### 第 1 题：分清骨架和外观——末端究竟是哪一个 frame？（约 20 分钟）

**为什么要做**：写 URDF 时最常踩的两个坑，一是查末端时错查了 `link2`，二是以为改 `<visual><origin>` 就能改连杆长度。动手写 XML 前，先用纸笔把这两件事彻底分开。

**任务**：
1. 画出我们的 2R 坐标链（`base_link → link1 → link2 → tool0`），写出零位 $q_1 = q_2 = 0$ 时，`link1`、`link2`、`tool0` 三个坐标系原点在 `base_link` 下的坐标。
2. 假设你把 `link1` 的 `<visual><origin>` 从 `0.15 0 0` 改成了 `0.2 0 0`，但 `joint_2` 的 `<origin>` 仍然是 `0.3 0 0`。预测 RViz 画面里的长方体和 `tool0` 的运动学坐标（FK/TF）分别会不会变，并说明原因。

<a id="ex2"></a>

### 第 2 题：提前预判两种接入翻车——名字拼错与单位写错（约 20 分钟）

**为什么要做**：把 W02 的 `state_source` 接到 `robot_state_publisher` 时，很多配置错误不会让程序崩溃，只会让模型不动或转到奇怪的角度。提前推演症状，后面排错能一眼定位。

**任务**：URDF 里的关节名是 `joint_1` 和 `joint_2`。假设收到以下两组异常的 `JointState` 消息：
1. `msg.name = ["joint1", "joint2"]`（少了下划线）；
2. `msg.name = ["joint_1", "joint_2"]`，但发了 `q1 = 90.0`（发消息的人本意是 90°）。

分别预测 `/tf` 输出、末端数值和 RViz 画面会发生什么，并说明在系统里应该从哪里核对并修复（不要靠猜数组下标来硬凑）。

<a id="ex3"></a>

### 第 3 题：搭出最小 2R 模型，与 W03 的 FK 做数值对照（约 45—60 分钟，W04 核心）

**为什么要做**：把 W02 的状态发布节点、W03 的 `kinematics.py` 和本节的 URDF/TF 正式串起来，用 ROS 算出来的 TF 交叉验证你自己推导的正运动学。

**任务**：
1. 按本节的骨架约定写出 `two_r.urdf`（只写 `<visual>` 简单长方体即可），在终端运行 `check_urdf two_r.urdf` 确认树结构无误。
2. 在 `trajectory_demo` 中配置 launch 文件（并安装 URDF 资源文件），启动 `robot_state_publisher`（放在 `learn_ch2` 命名空间下）和你的状态发布源。
3. 将发布的关节角分别设为 `(0, 0)`、`(π/2, 0)`、`(0, π/2)`（可以先临时改 `state_source` 的常量或用测试发布脚本），用 `ros2 run tf2_ros tf2_echo base_link tool0` 记录三组末端位置，与 W03 的 `学习记录/练习/W3_code/kinematics.py` 输出逐一对照（容差可先设为 `1e-6 m`）。
4. 打开 RViz2 加载模型与 TF，确认三组姿态的外观和坐标轴与直觉一致。

**过关标准**：URDF 通过 `check_urdf`；三组角度的 TF 与 FK 数值对照一致并留有记录；RViz 中能正常显示运动（无桌面环境时保留数值对照即可）。

<a id="ex4"></a>

### 第 4 题（按需选做）：用 Xacro 把连杆长度参数化（约 25 分钟）

**为什么要做**：在第 3 题的纯 URDF 里，`L1 = 0.3` 其实悄悄关联了三个地方——`link1` 方块的长度（`0.3`）、方块的 `<visual><origin>`（`0.15`）、以及 `joint_2` 的 `<origin>`（`0.3`）。手动改尺寸很容易漏改一处，造成“图里变长了，末端坐标没变”。Xacro 用变量把这三处绑在一起。

**任务**：
1. 把 `two_r.urdf` 改成 `two_r.urdf.xacro`，定义 `<xacro:property name="l1" value="0.3"/>`，将上述三处全部改成 `${l1}` 或 `${l1/2}`。
2. 将 `l1` 改为 `0.4`，执行 `xacro two_r.urdf.xacro > two_r.expanded.urdf` 展开并用 `check_urdf` 检查。
3. 查看展开后的纯 URDF，确认零位 `tool0` 变成了多远，并指出这三处里哪些只改了外观、哪一处真正改变了运动学。

## 一分钟回顾

把 URDF 看成“**坐标骨架（`link` + `joint`）** + **贴在骨架上的皮肤（`visual`）**”。以后只要遇到画面看起来对了但坐标算不对（或者反过来），先按这个顺序排查：`<joint><origin>` 和 `<axis>` 对不对 → `JointState` 的关节名和弧度对不对 → 查的是不是 `tool0` 而不是 `link2`。
