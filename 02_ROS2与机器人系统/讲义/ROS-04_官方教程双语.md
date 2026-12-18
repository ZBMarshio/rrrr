# ROS-04 官方教程双语对照（ROS 2 Jazzy）

四篇官方教程按块对照：英文原文 → 中文译文 → 代码说明。`[n]` 是块号，**每篇从 1 重新开始**，与同目录 [ROS-04_英文骨架.md](ROS-04_英文骨架.md) 一一对应（共 135 个原文块 + 44 段代码）。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块的一句话解释，不是原文。
- `> 〔原文此处有……〕` 是编者注，标明原文网页此处插有截图或平台标签页。
- 章节标题保留英文，方便回原文网站定位。

> 这份材料包含哪几篇、为什么读它们：
> - 第 1 篇 Building a visual robot model from scratch：连杆（link）、外观（visual）、关节原点（joint origin）的基本概念。
> - 第 2 篇 Building a movable robot model：关节类型、限位（limits）与关节状态发布。
> - 第 3 篇 Using Xacro to clean up your code：属性（property）、数学表达式与宏（macro），用来给模型参数化。
> - 第 4 篇 Using URDF with robot_state_publisher (Python)：启动文件、`robot_state_publisher`、JointState 与 TF 的完整衔接。

> 和讲义的对应（`ROS-04_URDFXacro与模型.md` 四题）：
> - 第 1 题（画坐标链、算零位）：第 1、2 篇的 link/joint/origin 概念。
> - 第 2 题（关节名与单位）：第 2 篇的 joint 类型、limits 单位、JointState。
> - 第 3 题（最小 2R URDF + 启动 + 复用 W02 合成 JointState）：第 3、4 篇；重点是第 4 篇的 launch 与 `robot_state_publisher` 输入。
> - 第 4 题（Xacro 参数化，L1 从 0.3 改到 0.4）：第 3 篇。

> 前因后果与取舍：讲义要求你的是最小 2R 模型；官方教程用 R2D2 当例子，这里完整保留 R2D2 的教程原文，是为了让 link、joint、visual、launch 的来龙去脉完整。读例子时重点看概念和写法，不要把 R2D2 的关节名直接套到 2R 模型上。物理与碰撞属性教程（Adding Physical and Collision Properties to a URDF Model）在讲义里被标记为“动力学以后补”，本材料没有收录；需要时去官方 URDF 教程目录按标题查。第 4 篇里的 `r2d2.urdf.xml`、`r2d2.rviz` 文件不在材料里，原文的下载链接已经保留。

> 建议读法：按 1 → 2 → 3 → 4 读；先弄清 link/joint/visual，再看 Xacro 如何清理重复，最后看启动文件和 `robot_state_publisher` 怎样把 URDF 和 JointState 变成 TF。

## 1. Building a visual robot model from scratch

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html

[1] **Goal:** Learn how to build a visual model of a robot that you can view in Rviz

> [1] **目标：** 学习如何构建一个可以在 RViz 中查看的机器人外观模型

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 20 minutes

> [3] **耗时：** 20 分钟

[4] Note: This tutorial assumes you know how to write well-formatted XML code

> [4] 注意：本教程假设你了解如何编写格式良好的 XML 代码

[5] In this tutorial, we're going to build a visual model of a robot that vaguely looks like R2D2. In later tutorials, you'll learn how to [articulate the model](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html), [add in some physical properties](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html), and [generate neater code with xacro](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html), but for now, we're going to focus on getting the visual geometry correct.

> [5] 在本教程中，我们将构建一个外观大致像 R2D2 的机器人可视模型。在后续教程中，你将学习如何[让模型可活动](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html)、[添加一些物理属性](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html)以及[使用 Xacro 生成更整洁的代码](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html)，但现在，我们先专注于把外观几何形状做正确。

[6] Before continuing, make sure you have the [joint_state_publisher](https://index.ros.org/p/joint_state_publisher) package installed. If you installed [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) binaries, this should already be the case. If not, please update your installation to include that package (use `rosdep` to check).

> [6] 在继续之前，请确保你已安装 [joint_state_publisher](https://index.ros.org/p/joint_state_publisher) 功能包。如果你安装了 [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) 二进制包，情况应该已经如此。如果没有，请更新你的安装以包含该功能包（使用 `rosdep` 检查）。

[7] All of the robot models mentioned in this tutorial (and the source files) can be found in the [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) package.

> [7] 本教程中提到的所有机器人模型（以及源文件）都可以在 [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) 功能包中找到。

### 1.1 One Shape

[8] First, we're just going to explore one simple shape. Here's about as simple as a urdf as you can make. [Source: 01-myfirst.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/01-myfirst.urdf)

> [8] 首先，我们只探讨一个简单的形状。下面是你能制作出的几乎最简单的 URDF。[源码：01-myfirst.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/01-myfirst.urdf)

```xml
<?xml version="1.0"?>
<robot name="myfirst">
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
    </visual>
  </link>
</robot>
```

> **说明：** 定义仅含单个圆柱体外观连杆 `base_link` 的最简 URDF 模型 `myfirst`。

[9] To translate the XML into English, this is a robot with the name `myfirst`, that contains only one link (a.k.a. part), whose visual component is just a cylinder 0.6 meters long with a 0.2 meter radius. This may seem like a lot of enclosing tags for a simple "hello world" type example.

> [9] 把这段 XML 翻译成自然语言就是：这是一个名为 `myfirst` 的机器人，它只包含一个连杆（也就是部件），其可视组件仅仅是一个长 0.6 米、半径 0.2 米的圆柱体。对于一个简单的“hello world”式示例来说，这看起来可能包含了相当多的嵌套标签。

[10] To examine the model, launch the `display.launch.py` file:

> [10] 要查看该模型，请启动 `display.launch.py` 文件：

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/01-myfirst.urdf
```

> **说明：** 启动 `urdf_tutorial` 的展示文件并传入 `01-myfirst.urdf` 模型路径。

[11] This does three things:

> [11] 这会做三件事：

[12] * Loads the specified model and saves it as a parameter for the `robot_state_publisher` node.

> [12] * 加载指定的模型，并将其作为参数保存给 `robot_state_publisher` 节点。

[13] * Runs nodes to publish [sensor_msgs/msg/JointState](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/JointState.msg) and transforms (more on these later)

> [13] * 运行节点以发布 [sensor_msgs/msg/JointState](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/JointState.msg) 和坐标变换（稍后详述）

[14] * Starts Rviz with a configuration file

> [14] * 使用一个配置文件启动 RViz

[15] After launching `display.launch.py`, you should end up with RViz showing you the following:

> [15] 启动 `display.launch.py` 后，RViz 最终应该会向你显示如下画面：

> 〔原文此处有图：my first image（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/myfirst.png）〕

[16] Things to note:

> [16] 需要注意的事项：

[17] * The fixed frame is the transform frame where the center of the grid is located. Here, it's a frame defined by our one link, base_link.

> [17] * 固定坐标系是网格中心所在的坐标变换坐标系。在这里，它是由我们唯一的连杆 base_link 定义的坐标系。

[18] * The visual element (the cylinder) has its origin at the center of its geometry as a default. Hence, half the cylinder is below the grid.

> [18] * 可视元素（该圆柱体）的原点默认位于其几何体的中心。因此，有一半圆柱体位于网格下方。

### 1.2 Multiple Shapes

[19] Now let's look at how to add multiple shapes/links. If we just add more link elements to the urdf, the parser won't know where to put them. So, we have to add joints.

> [19] 现在我们来看看如何添加多个形状/连杆。如果我们只是向 URDF 中添加更多 link 元素，解析器将不知道把它们放在哪里。因此，我们必须添加关节。

[20] Joint elements can refer to both flexible and inflexible joints. We'll start with inflexible, or fixed joints. [Source: 02-multipleshapes.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/02-multipleshapes.urdf)

> [20] 关节元素既可以指可活动的关节，也可以指不可活动的关节。我们将从不可活动的关节，即固定关节开始。[源码：02-multipleshapes.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/02-multipleshapes.urdf)

```xml
<?xml version="1.0"?>
<robot name="multipleshapes">
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
    </visual>
  </link>

  <link name="right_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
    </visual>
  </link>

  <joint name="base_to_right_leg" type="fixed">
    <parent link="base_link"/>
    <child link="right_leg"/>
  </joint>

</robot>
```

> **说明：** 添加长方体连杆 `right_leg`，并通过固定关节 `base_to_right_leg` 连接到 `base_link`。

[21] * Note how we defined a 0.6m x 0.1m x 0.2m box

> [21] * 注意我们是如何定义一个 0.6m x 0.1m x 0.2m 的长方体的

[22] * The joint is defined in terms of a parent and a child. URDF is ultimately a tree structure with one root link. This means that the leg's position is dependent on the base_link's position.

> [22] * 关节是通过父连杆和子连杆来定义的。URDF 归根结底是一个具有单个根连杆的树形结构。这意味着腿部的位置依赖于 base_link 的位置。

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/02-multipleshapes.urdf
```

> **说明：** 启动 RViz 展示包含两个连杆且尚未设置原点偏移的 `02-multipleshapes.urdf` 模型。

> 〔原文此处有图：Multiple Shapes（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/multipleshapes.png）〕

[23] Both of the shapes overlap with each other, because they share the same origin. If we want them not to overlap we must define more origins.

> [23] 两个形状彼此重叠在一起，因为它们共享相同的原点。如果我们希望它们不重叠，就必须定义更多的原点。

### 1.3 Origins

[24] R2D2's leg attaches to the top half of his torso, on the side. So that's where we specify the origin of the JOINT to be. Also, it doesn't attach to the middle of the leg, it attaches to the upper part, so we must offset the origin for the leg as well.

> [24] R2D2 的腿部连接在他躯干上半部分的侧面。所以这就是我们指定关节原点所在的位置。此外，它不是连接在腿的中间，而是连接在腿的上部，因此我们也必须偏移腿部的原点。

[25] We also rotate the leg so it is upright. [Source: 03-origins.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/03-origins.urdf)

> [25] 我们还旋转腿部使其竖直立起。[源码：03-origins.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/03-origins.urdf)

```xml
<?xml version="1.0"?>
<robot name="origins">
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
    </visual>
  </link>

  <link name="right_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
      <origin rpy="0 1.57075 0" xyz="0 0 -0.3"/>
    </visual>
  </link>

  <joint name="base_to_right_leg" type="fixed">
    <parent link="base_link"/>
    <child link="right_leg"/>
    <origin xyz="0 -0.22 0.25"/>
  </joint>

</robot>
```

> **说明：** 为关节与 `right_leg` 的 `<visual>` 分别添加 `xyz` 与 `rpy` 原点偏移，使腿部竖直并连于躯干侧面。

[26] * Let's start by examining the joint's origin. It is defined in terms of the parent's reference frame. So we are -0.22 meters in the y direction (to our left, but to the right relative to the axes) and 0.25 meters in the z direction (up). This means that the origin for the child link will be up and to the right, regardless of the child link's visual origin tag. Since we didn't specify a rpy (roll pitch yaw) attribute, the child frame will be default have the same orientation as the parent frame.

> [26] * 让我们先检查关节的原点。它是相对于父连杆的参考坐标系定义的。因此我们在 y 方向偏移 -0.22 米（在我们的左侧，但相对于坐标轴而言是右侧），并在 z 方向偏移 0.25 米（向上）。这意味着无论子连杆的 visual origin 标签如何设置，子连杆的原点都将位于上方且偏右。由于我们没有指定 rpy（横滚-俯仰-偏航）属性，子坐标系默认将与父坐标系具有相同的朝向。

[27] * Now, looking at the leg's visual origin, it has both a xyz and rpy offset. This defines where the center of the visual element should be, relative to its origin. Since we want the leg to attach at the top, we offset the origin down by setting the z offset to be -0.3 meters. And since we want the long part of the leg to be parallel to the z axis, we rotate the visual part PI/2 around the Y axis.

> [27] * 现在来看腿部的外观原点，它同时具有 xyz 和 rpy 偏移。这定义了可视元素的中心相对于其连杆原点应该位于何处。由于我们希望腿部在顶部连接，我们通过将 z 偏移设为 -0.3 米来使外观原点下移。并且由于我们希望腿部的较长部分与 z 轴平行，我们将外观部分绕 Y 轴旋转 PI/2。

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/03-origins.urdf
```

> **说明：** 启动 RViz 预览添加了关节与外观原点偏移的 `03-origins.urdf` 模型。

> 〔原文此处有图：Origins Screenshot（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/origins.png）〕

[28] * The launch file runs packages that will create TF frames for each link in your model based on your URDF. Rviz uses this information to figure out where to display each shape.

> [28] * 启动文件会运行一些功能包，它们会根据你的 URDF 为模型中的每个连杆创建 TF 坐标变换坐标系。RViz 使用这些信息来确定在何处显示每个形状。

[29] * If a TF frame does not exist for a given URDF link, then it will be placed at the origin in white ([related question](http://answers.ros.org/question/207947/how-do-you-use-externally-defined-materials-in-a-urdfxacro-file/)).

> [29] * 如果给定 URDF 连杆不存在对应的 TF 坐标系，那么它将被以白色放置在原点处（[相关问题](http://answers.ros.org/question/207947/how-do-you-use-externally-defined-materials-in-a-urdfxacro-file/)）。

### 1.4 Material Girl

[30] "Alright," I hear you say. "That's very cute, but not everyone owns a B21. My robot and R2D2 are not red!" That's a good point.

> [30] “好吧，”我仿佛听到你在说，“这确实挺可爱的，但并不是每个人都拥有一台 B21。我的机器人和 R2D2 都不是红色的！”说得很有道理。

[31] Let's take a look at the material tag. [Source: 04-materials.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/04-materials.urdf)

> [31] 让我们来看一看 material 标签。[源码：04-materials.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/04-materials.urdf)

```xml
<?xml version="1.0"?>
<robot name="materials">

  <material name="blue">
    <color rgba="0 0 0.8 1"/>
  </material>

  <material name="white">
    <color rgba="1 1 1 1"/>
  </material>

  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
      <material name="blue"/>
    </visual>
  </link>

  <link name="right_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
      <origin rpy="0 1.57075 0" xyz="0 0 -0.3"/>
      <material name="white"/>
    </visual>
  </link>

  <joint name="base_to_right_leg" type="fixed">
    <parent link="base_link"/>
    <child link="right_leg"/>
    <origin xyz="0 -0.22 0.25"/>
  </joint>

  <link name="left_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
      <origin rpy="0 1.57075 0" xyz="0 0 -0.3"/>
      <material name="white"/>
    </visual>
  </link>

  <joint name="base_to_left_leg" type="fixed">
    <parent link="base_link"/>
    <child link="left_leg"/>
    <origin xyz="0 0.22 0.25"/>
  </joint>

</robot>
```

> **说明：** 定义 `blue` 和 `white` 材质，补齐 `left_leg` 并为各连杆外观指定颜色。

[32] * The body is now blue. We've defined a new material called "blue", with the red, green, blue and alpha channels defined as 0,0,0.8 and 1 respectively. All of the values can be in the range [0,1]. This material is then referenced by the base_link's visual element. The white material is defined similarly.

> [32] * 躯干现在是蓝色的了。我们定义了一个名为“blue”的新材质，其红、绿、蓝和透明度（alpha）通道分别定义为 0、0、0.8 和 1。所有的值都可以处于 [0,1] 范围内。随后该材质被 base_link 的可视元素所引用。白色材质也以类似方式定义。

[33] * You could also define the material tag from within the visual element, and even reference it in other links. No one will even complain if you redefine it though.

> [33] * 你也可以在可视元素内部定义 material 标签，甚至在其他连杆中引用它。不过即使你重新定义它，也不会有人报错。

[34] * You can also use a texture to specify an image file to be used for coloring the object

> [34] * 你还可以使用纹理（texture）来指定一个图像文件，用于为物体着色

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/04-materials.urdf
```

> **说明：** 启动 RViz 预览已上色并包含左右双腿的 `04-materials.urdf` 模型。

> 〔原文此处有图：Materials Screenshot（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/materials.png）〕

### 1.5 Finishing the Model

[35] Now we finish the model off with a few more shapes: feet, wheels, and head. Most notably, we add a sphere and some meshes. We'll also add few other pieces that we'll use later.

> [35] 现在我们再添加几个形状来完成整个模型：脚部、轮子和头部。最值得注意的是，我们添加一个球体和一些网格模型（meshes）。我们还会加上几个稍后会用到的其他部件。

[36] [Source: 05-visual.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/05-visual.urdf)

> [36] [源码：05-visual.urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/05-visual.urdf)

```xml
<?xml version="1.0"?>
<robot name="visual">

  <material name="blue">
    <color rgba="0 0 0.8 1"/>
  </material>
  <material name="black">
    <color rgba="0 0 0 1"/>
  </material>
  <material name="white">
    <color rgba="1 1 1 1"/>
  </material>

  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
      <material name="blue"/>
    </visual>
  </link>

  <link name="right_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
      <origin rpy="0 1.57075 0" xyz="0 0 -0.3"/>
      <material name="white"/>
    </visual>
  </link>

  <joint name="base_to_right_leg" type="fixed">
    <parent link="base_link"/>
    <child link="right_leg"/>
    <origin xyz="0 -0.22 0.25"/>
  </joint>

  <link name="right_base">
    <visual>
      <geometry>
        <box size="0.4 0.1 0.1"/>
      </geometry>
      <material name="white"/>
    </visual>
  </link>

  <joint name="right_base_joint" type="fixed">
    <parent link="right_leg"/>
    <child link="right_base"/>
    <origin xyz="0 0 -0.6"/>
  </joint>

  <link name="right_front_wheel">
    <visual>
      <origin rpy="1.57075 0 0" xyz="0 0 0"/>
      <geometry>
        <cylinder length="0.1" radius="0.035"/>
      </geometry>
      <material name="black"/>
    </visual>
  </link>
  <joint name="right_front_wheel_joint" type="fixed">
    <parent link="right_base"/>
    <child link="right_front_wheel"/>
    <origin rpy="0 0 0" xyz="0.133333333333 0 -0.085"/>
  </joint>

  <link name="right_back_wheel">
    <visual>
      <origin rpy="1.57075 0 0" xyz="0 0 0"/>
      <geometry>
        <cylinder length="0.1" radius="0.035"/>
      </geometry>
      <material name="black"/>
    </visual>
  </link>
  <joint name="right_back_wheel_joint" type="fixed">
    <parent link="right_base"/>
    <child link="right_back_wheel"/>
    <origin rpy="0 0 0" xyz="-0.133333333333 0 -0.085"/>
  </joint>

  <link name="left_leg">
    <visual>
      <geometry>
        <box size="0.6 0.1 0.2"/>
      </geometry>
      <origin rpy="0 1.57075 0" xyz="0 0 -0.3"/>
      <material name="white"/>
    </visual>
  </link>

  <joint name="base_to_left_leg" type="fixed">
    <parent link="base_link"/>
    <child link="left_leg"/>
    <origin xyz="0 0.22 0.25"/>
  </joint>

  <link name="left_base">
    <visual>
      <geometry>
        <box size="0.4 0.1 0.1"/>
      </geometry>
      <material name="white"/>
    </visual>
  </link>

  <joint name="left_base_joint" type="fixed">
    <parent link="left_leg"/>
    <child link="left_base"/>
    <origin xyz="0 0 -0.6"/>
  </joint>

  <link name="left_front_wheel">
    <visual>
      <origin rpy="1.57075 0 0" xyz="0 0 0"/>
      <geometry>
        <cylinder length="0.1" radius="0.035"/>
      </geometry>
      <material name="black"/>
    </visual>
  </link>
  <joint name="left_front_wheel_joint" type="fixed">
    <parent link="left_base"/>
    <child link="left_front_wheel"/>
    <origin rpy="0 0 0" xyz="0.133333333333 0 -0.085"/>
  </joint>

  <link name="left_back_wheel">
    <visual>
      <origin rpy="1.57075 0 0" xyz="0 0 0"/>
      <geometry>
        <cylinder length="0.1" radius="0.035"/>
      </geometry>
      <material name="black"/>
    </visual>
  </link>
  <joint name="left_back_wheel_joint" type="fixed">
    <parent link="left_base"/>
    <child link="left_back_wheel"/>
    <origin rpy="0 0 0" xyz="-0.133333333333 0 -0.085"/>
  </joint>

  <joint name="gripper_extension" type="fixed">
    <parent link="base_link"/>
    <child link="gripper_pole"/>
    <origin rpy="0 0 0" xyz="0.19 0 0.2"/>
  </joint>

  <link name="gripper_pole">
    <visual>
      <geometry>
        <cylinder length="0.2" radius="0.01"/>
      </geometry>
      <origin rpy="0 1.57075 0 " xyz="0.1 0 0"/>
    </visual>
  </link>

  <joint name="left_gripper_joint" type="fixed">
    <origin rpy="0 0 0" xyz="0.2 0.01 0"/>
    <parent link="gripper_pole"/>
    <child link="left_gripper"/>
  </joint>

  <link name="left_gripper">
    <visual>
      <origin rpy="0.0 0 0" xyz="0 0 0"/>
      <geometry>
        <mesh filename="package://urdf_tutorial/meshes/l_finger.dae"/>
      </geometry>
    </visual>
  </link>

  <joint name="left_tip_joint" type="fixed">
    <parent link="left_gripper"/>
    <child link="left_tip"/>
  </joint>

  <link name="left_tip">
    <visual>
      <origin rpy="0.0 0 0" xyz="0.09137 0.00495 0"/>
      <geometry>
        <mesh filename="package://urdf_tutorial/meshes/l_finger_tip.dae"/>
      </geometry>
    </visual>
  </link>
  <joint name="right_gripper_joint" type="fixed">
    <origin rpy="0 0 0" xyz="0.2 -0.01 0"/>
    <parent link="gripper_pole"/>
    <child link="right_gripper"/>
  </joint>

  <link name="right_gripper">
    <visual>
      <origin rpy="-3.1415 0 0" xyz="0 0 0"/>
      <geometry>
        <mesh filename="package://urdf_tutorial/meshes/l_finger.dae"/>
      </geometry>
    </visual>
  </link>

  <joint name="right_tip_joint" type="fixed">
    <parent link="right_gripper"/>
    <child link="right_tip"/>
  </joint>

  <link name="right_tip">
    <visual>
      <origin rpy="-3.1415 0 0" xyz="0.09137 0.00495 0"/>
      <geometry>
        <mesh filename="package://urdf_tutorial/meshes/l_finger_tip.dae"/>
      </geometry>
    </visual>
  </link>

  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.2"/>
      </geometry>
      <material name="white"/>
    </visual>
  </link>
  <joint name="head_swivel" type="fixed">
    <parent link="base_link"/>
    <child link="head"/>
    <origin xyz="0 0 0.3"/>
  </joint>

  <link name="box">
    <visual>
      <geometry>
        <box size="0.08 0.08 0.08"/>
      </geometry>
      <material name="blue"/>
    </visual>
  </link>

  <joint name="tobox" type="fixed">
    <parent link="head"/>
    <child link="box"/>
    <origin xyz="0.1814 0 0.1414"/>
  </joint>
</robot>
```

> **说明：** 定义包含足底、轮子、夹爪网格和球形头部的完整 R2D2 静态外观 URDF 模型。

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/05-visual.urdf
```

> **说明：** 启动 RViz 预览完整组装好的静态外观模型 `05-visual.urdf`。

> 〔原文此处有图：Visual Screenshot（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/visual.png）〕

[37] How to add the sphere should be fairly self explanatory:

> [37] 如何添加球体应该是不言自明的：

```xml
<link name="head">
  <visual>
    <geometry>
      <sphere radius="0.2"/>
    </geometry>
    <material name="white"/>
  </visual>
</link>
```

> **说明：** 用 `<sphere radius="0.2"/>` 标签定义白色球形头部连杆 `head`。

[38] The meshes here were borrowed from the PR2. They are separate files which you have to specify the path for. You should use the `package://NAME_OF_PACKAGE/path` notation.

> [38] 这里的网格是从 PR2 借用过来的。它们是单独的文件，你必须为其指定路径。你应该使用 `package://NAME_OF_PACKAGE/path` 记号。

[39] The meshes for this tutorial are located within the `urdf_tutorial` package, in a folder called meshes.

> [39] 本教程的网格位于 `urdf_tutorial` 功能包内一个名为 meshes 的文件夹中。

```xml
<link name="left_gripper">
  <visual>
    <origin rpy="0.0 0 0" xyz="0 0 0"/>
    <geometry>
      <mesh filename="package://urdf_tutorial/meshes/l_finger.dae"/>
    </geometry>
  </visual>
</link>
```

> **说明：** 通过 `package://` 路径引用 DAE 网格文件作为 `left_gripper` 的几何外观。

[40] * The meshes can be imported in a number of different formats. STL is fairly common, but the engine also supports DAE, which can have its own color data, meaning you don't have to specify the color/material. Often these are in separate files. These meshes reference the `.tif` files also in the meshes folder.

> [40] * 网格可以以多种不同的格式导入。STL 相当常见，但渲染引擎也支持 DAE，后者可以自带颜色数据，意味着你不必指定颜色/材质。通常这些纹理位于单独的文件中。这里的网格引用了同样位于 meshes 文件夹中的 `.tif` 文件。

[41] * Meshes can also be sized using relative scaling parameters or a bounding box size.

> [41] * 网格还可以使用相对缩放参数或包围盒尺寸来调整大小。

[42] * We could have also referred to meshes in a completely different package.

> [42] * 我们本也可以引用完全不同的另一个功能包中的网格。

[43] There you have it. A R2D2-like URDF model. Now you can continue on to the next step, [making it move](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html).

> [43] 这样就完成了。一个类似 R2D2 的 URDF 模型。现在你可以继续下一步，[让它动起来](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html)。

## 2. Building a movable robot model

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html

[1] **Goal:** Learn how to define movable joints in URDF.

> [1] **目标：** 学习如何在 URDF 中定义可活动关节。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

[4] In this tutorial, we're going to revise the R2D2 model we made in the [previous tutorial](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html) so that it has movable joints. In the previous model, all of the joints were fixed. Now we'll explore three other important types of joints: continuous, revolute and prismatic.

> [4] 在本教程中，我们将修改在[上一篇教程](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html)中制作的 R2D2 模型，使其具有可活动关节。在之前的模型中，所有关节都是固定关节。现在我们将探讨另外三种重要的关节类型：连续关节、旋转关节（带限位）和移动关节。

[5] Make sure you have installed all prerequisites before continuing. See the [previous tutorial](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html) for information on what is required.

> [5] 在继续之前，请确保你已安装所有前置依赖。有关所需内容的信息，请参阅[上一篇教程](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html)。

[6] Again, all of the robot models mentioned in this tutorial can be found in the [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) package.

> [6] 同样，本教程中提到的所有机器人模型都可以在 [urdf_tutorial](https://index.ros.org/p/urdf_tutorial) 功能包中找到。

[7] [Here is the new urdf](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/06-flexible.urdf) with flexible joints. You can compare it to the previous version to see everything that has changed, but we're just going to focus on three example joints.

> [7] [这里是带有可活动关节的新 URDF](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/06-flexible.urdf)。你可以将它与上一个版本进行比较以查看所有改动，但我们在这里只重点关注三个示例关节。

[8] To visualize and control this model, run the same command as the last tutorial:

> [8] 要可视化并控制这个模型，请运行与上一篇教程相同的命令：

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/06-flexible.urdf
```

> **说明：** 启动 RViz 与关节状态滑块界面，展示并控制可活动的 `06-flexible.urdf` 模型。

[9] However now this will also pop up a GUI that allows you to control the values of all the non-fixed joints. Play with the model some and see how it moves. Then, we can take a look at how we accomplished this.

> [9] 不过现在这还会弹出一个 GUI，允许你控制所有非固定关节的值。先玩一下这个模型，看看它是如何运动的。然后，我们再来看看我们是如何实现这一点的。

> 〔原文此处有图：Screenshot of Flexible Model（链接：https://raw.githubusercontent.com/ros/urdf_tutorial/ros2/images/flexible.png）〕

### 2.1 The Head

```xml
<joint name="head_swivel" type="continuous">
  <parent link="base_link"/>
  <child link="head"/>
  <axis xyz="0 0 1"/>
  <origin xyz="0 0 0.3"/>
</joint>
```

> **说明：** 将头部关节 `head_swivel` 定义为绕 z 轴无限旋转的连续关节。

[10] The connection between the body and the head is a continuous joint, meaning that it can take on any angle from negative infinity to positive infinity. The wheels are also modeled like this, so that they can roll in both directions forever.

> [10] 躯干与头部之间的连接是一个连续关节，这意味着它可以取从负无穷到正无穷之间的任意角度。轮子也是这样建模的，从而可以向两个方向无限滚动。

[11] The only additional information we have to add is the axis of rotation, here specified by an xyz triplet, which specifies a vector around which the head will rotate. Since we want it to go around the z axis, we specify the vector "0 0 1".

> [11] 我们唯一需要额外添加的信息是旋转轴，这里由一个 xyz 三元组指定，它指定了一个头部将围绕其旋转的向量。由于我们希望它绕 z 轴旋转，因此我们指定向量“0 0 1”。

### 2.2 The Gripper

```xml
<joint name="left_gripper_joint" type="revolute">
  <axis xyz="0 0 1"/>
  <limit effort="1000.0" lower="0.0" upper="0.548" velocity="0.5"/>
  <origin rpy="0 0 0" xyz="0.2 0.01 0"/>
  <parent link="gripper_pole"/>
  <child link="left_gripper"/>
</joint>
```

> **说明：** 将左夹爪关节定义为带弧度限位、力/力矩上限与速度上限的旋转关节。

[12] Both the right and the left gripper joints are modeled as revolute joints. This means that they rotate in the same way that the continuous joints do, but they have strict limits. Hence, we must include the limit tag specifying the upper and lower limits of the joint (in radians).

> [12] 左右两个夹爪关节都被建模为旋转关节（带限位）。这意味着它们以与连续关节相同的方式旋转，但具有严格的限位。因此，我们必须包含 limit 标签来指定该关节的上限和下限（单位为弧度）。

[13] We also must specify a maximum velocity and effort for this joint but the actual values don't matter for our purposes here.

> [13] 我们还必须为该关节指定最大速度上限和力/力矩上限，不过在这里实际数值对我们的目的并不重要。

### 2.3 The Gripper Arm

```xml
<joint name="gripper_extension" type="prismatic">
  <parent link="base_link"/>
  <child link="gripper_pole"/>
  <limit effort="1000.0" lower="-0.38" upper="0" velocity="0.5"/>
  <origin rpy="0 0 0" xyz="0.19 0 0.2"/>
</joint>
```

> **说明：** 将夹爪伸缩臂定义为沿轴向平移的移动关节，限位单位为米。

[14] The gripper arm is a different kind of joint, namely a prismatic joint. This means that it moves along an axis, not around it. This translational movement is what allows our robot model to extend and retract its gripper arm.

> [14] 夹爪臂是一种不同类型的关节，即移动关节。这意味着它沿着某条轴运动，而不是绕轴旋转。正是这种平移运动使我们的机器人模型能够伸出和缩回它的夹爪臂。

[15] The limits of the prismatic arm are specified in the same way as a revolute joint, except that the units are meters, not radians.

> [15] 移动臂的限位指定方式与旋转关节（带限位）相同，只是单位是米，而不是弧度。

### 2.4 Other Types of Joints

[16] There are two other kinds of joints that move around in space. Whereas the prismatic joint can only move along one dimension, a planar joint can move around in a plane, or two dimensions. Furthermore, a floating joint is unconstrained, and can move around in any of the three dimensions.

> [16] 还有另外两种在空间中运动的关节。移动关节只能沿着一维运动，而平面关节可以在一个平面内（即二维）运动。此外，浮动关节不受约束，可以在三维空间的任意维度中运动。

[17] These joints cannot be specified by just one number, and therefore aren't included in this tutorial.

> [17] 这些关节不能仅由一个数值来指定，因此未包含在本教程中。

### 2.5 Specifying the Pose

[18] As you move the sliders around in the GUI, the model moves in Rviz. How is this done? First the [GUI](https://index.ros.org/p/joint_state_publisher_gui) parses the URDF and finds all the non-fixed joints and their limits.

> [18] 当你在 GUI 中来回移动滑块时，模型就会在 RViz 中运动。这是如何实现的？首先，[GUI](https://index.ros.org/p/joint_state_publisher_gui) 解析 URDF，找出所有非固定关节及其限位。

[19] Then, it uses the values of the sliders to publish [sensor_msgs/msg/JointState](https://github.com/ros2/common_interfaces/blob/eloquent/sensor_msgs/msg/JointState.msg) messages. Those are then used by [robot_state_publisher](https://index.ros.org/p/robot_state_publisher) to calculate all of transforms between the different parts. The resulting transform tree is then used to display all of the shapes in Rviz.

> [19] 然后，它利用滑块的值发布 [sensor_msgs/msg/JointState](https://github.com/ros2/common_interfaces/blob/eloquent/sensor_msgs/msg/JointState.msg) 消息。接着 [robot_state_publisher](https://index.ros.org/p/robot_state_publisher) 使用这些消息来计算不同部件之间的所有坐标变换。所得到的坐标变换树随后用于在 RViz 中显示所有形状。

### 2.6 Next steps

[20] Now that you have a visibly functional model, you can [add in some physical properties](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html), or [start using xacro to simplify your code](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html).

> [20] 现在你已经有了一个外观上功能完整的模型，你可以[添加一些物理属性](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html)，或者[开始使用 Xacro 来简化你的代码](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html)。

## 3. Using Xacro to clean up your code

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html

[1] **Goal:** Learn some tricks to reduce the amount of code in a URDF file using Xacro

> [1] **目标：** 学习一些使用 Xacro 减少 URDF 文件代码量的技巧

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 20 minutes

> [3] **耗时：** 20 分钟

[4] By now, if you're following all these steps at home with your own robot design, you might be sick of doing all sorts of math to get very simple robot descriptions to parse correctly. Fortunately, you can use the [xacro](https://index.ros.org/p/xacro) package to make your life simpler. It does three things that are very helpful.

> [4] 到目前为止，如果你在家里跟着所有这些步骤设计自己的机器人，你可能已经受够了为了正确解析非常简单的机器人描述而做各种数学计算。幸运的是，你可以使用 [xacro](https://index.ros.org/p/xacro) 功能包让你的生活更轻松。它能完成三件非常有用的事情。

[5] * Constants

> [5] * 常量

[6] * Simple Math

> [6] * 简单数学运算

[7] * Macros

> [7] * 宏

[8] In this tutorial, we take a look at all these shortcuts to help reduce the overall size of the URDF file and make it easier to read and maintain.

> [8] 在本教程中，我们将了解所有这些快捷方式，以帮助减小 URDF 文件的整体体积，并使其更易于阅读和维护。

### 3.1 Using Xacro

[9] As its name implies, [xacro](https://index.ros.org/p/xacro) is a macro language for XML. The xacro program runs all of the macros and outputs the result. Typical usage looks something like this:

> [9] 顾名思义，[xacro](https://index.ros.org/p/xacro) 是一种面向 XML 的宏语言。xacro 程序会运行所有宏并输出结果。典型用法如下所示：

```bash
$ xacro model.xacro > model.urdf
```

> **说明：** 运行 `xacro` 命令行工具，将 `.xacro` 宏文件展开并输出为标准 `.urdf` 文件。

[10] You can also automatically generate the urdf in a launch file. This is convenient because it stays up to date and doesn't use up hard drive space. However, it does take time to generate, so be aware that your launch file might take longer to start up.

> [10] 你也可以在启动文件中自动生成 URDF。这很方便，因为它能保持最新且不占用硬盘空间。然而，生成过程确实需要时间，因此请注意你的启动文件可能需要更长时间来启动。

[11] To run xacro within your launch file, you need to put the `Command` substitution as a parameter to the `robot_state_publisher`.

> [11] 要在启动文件中运行 xacro，你需要将 `Command` 替换作为参数传给 `robot_state_publisher`。

```python
path_to_urdf = get_package_share_path('turtlebot3_description') / 'urdf' / 'turtlebot3_burger.urdf'
robot_state_publisher_node = launch_ros.actions.Node(
    package='robot_state_publisher',
    executable='robot_state_publisher',
    parameters=[{
        'robot_description': ParameterValue(
            Command(['xacro ', str(path_to_urdf)]), value_type=str
        )
    }]
)
```

> **说明：** 在启动文件中使用 `Command` 动态执行 `xacro` 并将其作为 `robot_description` 参数传入。

[12] An easier way to load the robot model is to use the [urdf_launch](https://github.com/ros/urdf_launch) package to automatically load the xacro/urdf.

> [12] 一种更简单的加载机器人模型的方法是使用 [urdf_launch](https://github.com/ros/urdf_launch) 功能包来自动加载 xacro/urdf。

```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('urdf_launch'), 'launch', 'display.launch.py']),
            launch_arguments={
                'urdf_package': 'turtlebot3_description',
                'urdf_package_path': PathJoinSubstitution(['urdf', 'turtlebot3_burger.urdf'])
            }.items()
        )
    ])
```

> **说明：** 包含 `urdf_launch` 包的 `display.launch.py` 并传入目标模型包与路径参数。

[13] At the top of the URDF file, you must specify a namespace in order for the file to parse properly. For example, these are the first two lines of a valid xacro file:

> [13] 在 URDF 文件的顶部，你必须指定一个命名空间，以便文件能够正确解析。例如，以下是一个有效 xacro 文件的前两行：

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="firefighter">
```

> **说明：** 在 `<robot>` 根标签上声明 `xmlns:xacro` XML 命名空间以启用 Xacro 解析。

### 3.2 Constants

[14] Let's take a quick look at our base_link in R2D2.

> [14] 让我们快速看一下 R2D2 中的 base_link。

```xml
<link name="base_link">
  <visual>
    <geometry>
      <cylinder length="0.6" radius="0.2"/>
    </geometry>
    <material name="blue"/>
  </visual>
  <collision>
    <geometry>
      <cylinder length="0.6" radius="0.2"/>
    </geometry>
  </collision>
</link>
```

> **说明：** 展示在 `<visual>` 和 `<collision>` 中重复硬编码圆柱尺寸的原始 `base_link` 写法。

[15] The information here is a little redundant. We specify the length and radius of the cylinder twice. Worse, if we want to change that, we need to do so in two different places.

> [15] 这里的信息有些冗余。我们把圆柱体的长度和半径指定了两次。更糟的是，如果我们想要修改它，就需要在两个不同的地方进行修改。

[16] Fortunately, xacro allows you to specify properties which act as constants. Instead, of the above code, we can write this.

> [16] 幸运的是，xacro 允许你指定充当常量的属性。我们可以不写上面的代码，而是写成下面这样。

```xml
<xacro:property name="width" value="0.2" />
<xacro:property name="bodylen" value="0.6" />
<link name="base_link">
    <visual>
        <geometry>
            <cylinder radius="${width}" length="${bodylen}"/>
        </geometry>
        <material name="blue"/>
    </visual>
    <collision>
        <geometry>
            <cylinder radius="${width}" length="${bodylen}"/>
        </geometry>
    </collision>
</link>
```

> **说明：** 用 `xacro:property` 定义 `width` 和 `bodylen` 属性，并在外观与碰撞几何中用 `${}` 引用。

[17] * The two values are specified in the first two lines. They can be defined just about anywhere (assuming valid XML), at any level, before or after they are used. Usually they go at the top.

> [17] * 这两个值是在前两行中指定的。它们几乎可以定义在任何位置（前提是符合有效 XML）、任何层级，无论是在使用之前还是之后。通常它们放在顶部。

[18] * Instead of specifying the actual radius in the geometry element, we use a dollar sign and curly brackets to signify the value.

> [18] * 我们没有在 geometry 元素中指定具体的半径数值，而是使用美元符号和花括号来表示该值。

[19] * This code will generate the same code shown above.

> [19] * 这段代码将生成与上面所示相同的代码。

[20] The value of the contents of the ${} construct are then used to replace the ${}. This means you can combine it with other text in the attribute.

> [20] 然后会用 ${} 结构内部内容的值来替换 ${}。这意味着你可以将它与属性中的其他文本组合在一起。

```xml
<xacro:property name="robotname" value="marvin" />
<link name="${robotname}s_leg" />
```

> **说明：** 将属性 `robotname` 嵌入字符串拼接为连杆名称 `${robotname}s_leg`。

[21] This will generate

> [21] 这将生成

```xml
<link name="marvins_leg" />
```

> **说明：** 展示 Xacro 替换属性后生成的连杆名称 `marvins_leg`。

[22] However, the contents in the ${} don't have to only be a property, which brings us to our next point...

> [22] 然而，${} 里面的内容不一定只能是一个属性，这就引出了我们的下一个要点……

### 3.3 Math

[23] You can build up arbitrarily complex expressions in the ${} construct using the four basic operations (+,-,*,/), the unary minus, and parenthesis. Examples:

> [23] 你可以在 ${} 结构中使用四种基本运算（+、-、*、/）、一元负号和括号来构建任意复杂的表达式。示例：

```xml
<cylinder radius="${wheeldiam/2}" length="0.1"/>
<origin xyz="${reflect*(width+.02)} 0 0.25" />
```

> **说明：** 在 `${}` 中使用除法与乘法数学表达式计算圆柱半径与 `origin` 偏移坐标。

[24] You can also use more than the basic mathematical operations, like `sin` and `cos`.

> [24] 你还可以使用基本数学运算之外的功能，例如 `sin` 和 `cos`。

### 3.4 Macros

[25] Here's the biggest and most useful component to the xacro package.

> [25] 以下是 xacro 功能包中最大且最有用的组成部分。

#### 3.4.1 Simple Macro

[26] Let's take a look at a simple useless macro.

> [26] 让我们来看一个简单但没什么用的宏。

```xml
<xacro:macro name="default_origin">
    <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:macro>
<xacro:default_origin />
```

> **说明：** 定义无参数的 `default_origin` 宏并在下一行直接调用展开。

[27] (This is useless, since if the origin is not specified, it has the same value as this.) This code will generate the following.

> [27] （这没什么用，因为如果未指定 origin，它的值就与此相同。）这段代码将生成以下内容。

```xml
<origin rpy="0 0 0" xyz="0 0 0"/>
```

> **说明：** 展示无参宏展开后生成的 `<origin rpy="0 0 0" xyz="0 0 0"/>` 标签。

[28] * The name is not technically a required element, but you need to specify it to be able to use it.

> [28] * 从技术上讲，name 并不是必需的元素，但你需要指定它才能使用该宏。

[29] * Every instance of the `<xacro:$NAME />` is replaced with the contents of the `xacro:macro` tag.

> [29] * 每一个 `<xacro:$NAME />` 实例都会被替换为 `xacro:macro` 标签的内容。

[30] * Note that even though its not exactly the same (the two attributes have switched order), the generated XML is equivalent.

> [30] * 请注意，尽管不完全一模一样（两个属性互换了顺序），但生成的 XML 是等价的。

[31] * If the xacro with a specified name is not found, it will not be expanded and will NOT generate an error.

> [31] * 如果找不到具有指定名称的 xacro 宏，它不会被展开，并且不会报错。

#### 3.4.2 Parameterized Macro

[32] You can also parameterize macros so that they don't generate the same exact text every time. When combined with the math functionality, this is even more powerful.

> [32] 你还可以对宏进行参数化，使它们不必每次都生成完全相同的文本。当与数学运算功能结合时，这会更加强大。

[33] First, let's take an example of a simple macro used in R2D2.

> [33] 首先，让我们看一个在 R2D2 中使用的简单宏的例子。

```xml
<xacro:macro name="default_inertial" params="mass">
    <inertial>
            <mass value="${mass}" />
            <inertia ixx="1e-3" ixy="0.0" ixz="0.0"
                 iyy="1e-3" iyz="0.0"
                 izz="1e-3" />
    </inertial>
</xacro:macro>
```

> **说明：** 定义带 `mass` 参数的 `default_inertial` 宏，用于复用默认惯性块模板。

[34] This can be used with the code

> [34] 这可以通过以下代码使用

```xml
<xacro:default_inertial mass="10"/>
```

> **说明：** 传入 `mass="10"` 调用 `default_inertial` 宏以生成对应惯性参数块。

[35] The parameters act just like properties, and you can use them in expressions

> [35] 参数的作用就像属性一样，并且你可以在表达式中使用它们

[36] You can also use entire blocks as parameters too.

> [36] 你也可以将整个 XML 块用作参数。

```xml
<xacro:macro name="blue_shape" params="name *shape">
    <link name="${name}">
        <visual>
            <geometry>
                <xacro:insert_block name="shape" />
            </geometry>
            <material name="blue"/>
        </visual>
        <collision>
            <geometry>
                <xacro:insert_block name="shape" />
            </geometry>
        </collision>
    </link>
</xacro:macro>

<xacro:blue_shape name="base_link">
    <cylinder radius=".42" length=".01" />
</xacro:blue_shape>
```

> **说明：** 定义带块参数 `*shape` 的宏，并通过 `xacro:insert_block` 复用到外观与碰撞中。

[37] * To specify a block parameter, include an asterisk before its parameter name.

> [37] * 要指定块参数，请在其参数名称前加上一个星号。

[38] * A block can be inserted using the insert_block command

> [38] * 可以使用 insert_block 命令插入一个块

[39] * Insert the block as many times as you wish.

> [39] * 你可以按需任意多次插入该块。

### 3.5 Practical Usage

[40] The xacro language is rather flexible in what it allows you to do. Here are a few useful ways that xacro is used in the [R2D2 model](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/08-macroed.urdf.xacro), in addition to the default inertial macro shown above.

> [40] xacro 语言在允许你完成的工作方面相当灵活。除了上面展示的默认惯性宏之外，下面是在 [R2D2 模型](https://github.com/ros/urdf_tutorial/blob/ros2/urdf/08-macroed.urdf.xacro) 中使用 xacro 的几种实用方式。

[41] To see the model generated by a xacro file, run the same command as with previous tutorials:

> [41] 要查看由 xacro 文件生成的模型，请运行与前面教程相同的命令：

```bash
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/08-macroed.urdf.xacro
```

> **说明：** 启动 RViz 预览由宏化 Xacro 文件 `08-macroed.urdf.xacro` 展开生成的模型。

[42] (The launch file has been running the xacro command this whole time, but since there were no macros to expand, it didn't matter)

> [42] （启动文件其实一直在运行 xacro 命令，但由于之前没有需要展开的宏，所以没有产生影响）

#### 3.5.1 Leg macro

[43] Often you want to create multiple similar looking objects in different locations. You can use a macro and some simple math to reduce the amount of code you have to write, like we do with R2's two legs.

> [43] 通常你想在不同位置创建多个外观相似的物体。你可以使用宏和一些简单的数学运算来减少必须编写的代码量，就像我们对 R2 的两条腿所做的那样。

```xml
<xacro:macro name="leg" params="prefix reflect">
    <link name="${prefix}_leg">
        <visual>
            <geometry>
                <box size="${leglen} 0.1 0.2"/>
            </geometry>
            <origin xyz="0 0 -${leglen/2}" rpy="0 ${pi/2} 0"/>
            <material name="white"/>
        </visual>
        <collision>
            <geometry>
                <box size="${leglen} 0.1 0.2"/>
            </geometry>
            <origin xyz="0 0 -${leglen/2}" rpy="0 ${pi/2} 0"/>
        </collision>
        <xacro:default_inertial mass="10"/>
    </link>

    <joint name="base_to_${prefix}_leg" type="fixed">
        <parent link="base_link"/>
        <child link="${prefix}_leg"/>
        <origin xyz="0 ${reflect*(width+.02)} 0.25" />
    </joint>
    <!-- A bunch of stuff cut -->
</xacro:macro>
<xacro:leg prefix="right" reflect="1" />
<xacro:leg prefix="left" reflect="-1" />
```

> **说明：** 用 `prefix` 和镜像符号 `reflect` 参数化 `leg` 宏，一次生成左右两侧腿部连杆与关节。

[44] * Common Trick 1: Use a name prefix to get two similarly named objects.

> [44] * 常见技巧 1：使用名称前缀来得到两个命名相似的对象。

[45] * Common Trick 2: Use math to calculate joint origins. In the case that you change the size of your robot, changing a property with some math to calculate the joint offset will save a lot of trouble.

> [45] * 常见技巧 2：使用数学运算来计算关节原点。当你改变机器人的尺寸时，修改一个属性并配合一些数学运算来计算关节偏移会省去很多麻烦。

[46] * Common Trick 3: Using a reflect parameter, and setting it to 1 or -1. See how we use the reflect parameter to put the legs on either side of the body in the base_to_${prefix}_leg origin.

> [46] * 常见技巧 3：使用 reflect 参数，并将其设为 1 或 -1。请看我们如何在 base_to_${prefix}_leg 的原点中使用 reflect 参数把两条腿分别放到躯干的两侧。

## 4. Using URDF with `robot_state_publisher` (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-URDF-with-Robot-State-Publisher-py.html

[1] **Goal:** Simulate a walking robot modeled in URDF and view it in Rviz.

> [1] **目标：** 仿真一个用 URDF 建模的行走机器人并在 RViz 中查看。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 15 minutes

> [3] **耗时：** 15 分钟

### 4.1 Background

[4] This tutorial will show you how to model a walking robot, publish the state as a [tf2](https://wiki.ros.org/tf2) message and view the simulation in Rviz. First, we create the URDF model describing the robot assembly. Next we write a node which simulates the motion and publishes the JointState and transforms.

> [4] 本教程将向你展示如何为一个行走机器人建模、将状态作为 [tf2](https://wiki.ros.org/tf2) 消息发布并在 RViz 中查看仿真。首先，我们创建描述机器人装配体的 URDF 模型。接着我们编写一个节点来仿真运动并发布 JointState 和坐标变换。

[5] We then use `robot_state_publisher` to publish the entire robot state to `/tf2`.

> [5] 然后我们使用 `robot_state_publisher` 将整个机器人状态发布到 `/tf2`。

> 〔原文此处有图：images/r2d2_rviz_demo.gif（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/images/r2d2_rviz_demo.gif）〕

### 4.2 Prerequisites

[6] - [rviz2](https://index.ros.org/p/rviz2/)

> [6] - [rviz2](https://index.ros.org/p/rviz2/)

[7] As always, don't forget to source ROS 2 in [every new terminal you open](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Configuring-ROS2-Environment.html).

> [7] 一如既往，别忘了在[你打开的每个新终端中](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Configuring-ROS2-Environment.html)加载 ROS 2 环境。

### 4.3 Tasks

#### 4.3.1 Create a package

[8] Create the directory:

> [8] 创建目录：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ mkdir -p second_ros2_ws/src
```

> **说明：** 创建新的工作空间及其 `src` 源码目录 `second_ros2_ws/src`。

[9] Then create the package:

> [9] 然后创建功能包：

```bash
$ cd second_ros2_ws/src
$ ros2 pkg create --build-type ament_python --license Apache-2.0 urdf_tutorial_r2d2 --dependencies rclpy
$ cd urdf_tutorial_r2d2
```

> **说明：** 在 `src` 下创建依赖 `rclpy` 的 Python 功能包 `urdf_tutorial_r2d2` 并进入包目录。

[10] You should now see a `urdf_tutorial_r2d2` folder. Next you will make several changes to it.

> [10] 现在你应该会看到一个 `urdf_tutorial_r2d2` 文件夹。接下来你将对它进行几处修改。

#### 4.3.2 Create the URDF File

[11] Create the directory where we will store some assets:

> [11] 创建用于存放部分资源文件的目录：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ mkdir -p urdf
```

> **说明：** 在功能包内创建 `urdf` 子目录，用于存放 URDF 与 RViz 配置文件。

[12] Download the [URDF file](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/documents/r2d2.urdf.xml) and save it as `second_ros2_ws/src/urdf_tutorial_r2d2/urdf/r2d2.urdf.xml`. Download the [Rviz configuration file](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/documents/r2d2.rviz) and save it as `second_ros2_ws/src/urdf_tutorial_r2d2/urdf/r2d2.rviz`.

> [12] 下载 [URDF 文件](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/documents/r2d2.urdf.xml) 并将其保存为 `second_ros2_ws/src/urdf_tutorial_r2d2/urdf/r2d2.urdf.xml`。下载 [RViz 配置文件](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/documents/r2d2.rviz) 并将其保存为 `second_ros2_ws/src/urdf_tutorial_r2d2/urdf/r2d2.rviz`。

#### 4.3.3 Publish the state

[13] Now we need a method for specifying what state the robot is in. To do this, we must specify all three joints and the overall odometry.

> [13] 现在我们需要一种方法来指定机器人处于什么状态。为此，我们必须指定全部三个关节以及整体里程计。

[14] Fire up your favorite editor and paste the following code into `second_ros2_ws/src/urdf_tutorial_r2d2/urdf_tutorial_r2d2/state_publisher.py`

> [14] 打开你喜欢的编辑器，将以下代码粘贴到 `second_ros2_ws/src/urdf_tutorial_r2d2/urdf_tutorial_r2d2/state_publisher.py` 中

```python
from math import sin, cos, pi
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile
from geometry_msgs.msg import Quaternion
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster, TransformStamped

class StatePublisher(Node):

    def __init__(self):
        rclpy.init()
        super().__init__('state_publisher')

        qos_profile = QoSProfile(depth=10)
        self.joint_pub = self.create_publisher(JointState, 'joint_states', qos_profile)
        self.broadcaster = TransformBroadcaster(self, qos=qos_profile)
        self.nodeName = self.get_name()
        self.get_logger().info("{0} started".format(self.nodeName))

        degree = pi / 180.0
        loop_rate = self.create_rate(30)

        # robot state
        tilt = 0.
        tinc = degree
        swivel = 0.
        angle = 0.
        height = 0.
        hinc = 0.005

        # message declarations
        odom_trans = TransformStamped()
        odom_trans.header.frame_id = 'odom'
        odom_trans.child_frame_id = 'axis'
        joint_state = JointState()

        try:
            while rclpy.ok():
                rclpy.spin_once(self)

                # update joint_state
                now = self.get_clock().now()
                joint_state.header.stamp = now.to_msg()
                joint_state.name = ['swivel', 'tilt', 'periscope']
                joint_state.position = [swivel, tilt, height]

                # update transform
                # (moving in a circle with radius=2)
                odom_trans.header.stamp = now.to_msg()
                odom_trans.transform.translation.x = cos(angle)*2
                odom_trans.transform.translation.y = sin(angle)*2
                odom_trans.transform.translation.z = 0.7
                odom_trans.transform.rotation = \
                    euler_to_quaternion(0, 0, angle + pi/2) # roll,pitch,yaw

                # send the joint state and transform
                self.joint_pub.publish(joint_state)
                self.broadcaster.sendTransform(odom_trans)

                # Create new robot state
                tilt += tinc
                if tilt < -0.5 or tilt > 0.0:
                    tinc *= -1
                height += hinc
                if height > 0.2 or height < 0.0:
                    hinc *= -1
                swivel += degree
                angle += degree/4

                # This will adjust as needed per iteration
                loop_rate.sleep()

        except KeyboardInterrupt:
            pass

def euler_to_quaternion(roll, pitch, yaw):
    qx = sin(roll/2) * cos(pitch/2) * cos(yaw/2) - cos(roll/2) * sin(pitch/2) * sin(yaw/2)
    qy = cos(roll/2) * sin(pitch/2) * cos(yaw/2) + sin(roll/2) * cos(pitch/2) * sin(yaw/2)
    qz = cos(roll/2) * cos(pitch/2) * sin(yaw/2) - sin(roll/2) * sin(pitch/2) * cos(yaw/2)
    qw = cos(roll/2) * cos(pitch/2) * cos(yaw/2) + sin(roll/2) * sin(pitch/2) * sin(yaw/2)
    return Quaternion(x=qx, y=qy, z=qz, w=qw)

def main():
    node = StatePublisher()

if __name__ == '__main__':
    main()
```

> **说明：** 定义 `StatePublisher` 节点，按 30 Hz 持续发布 `joint_states` 关节角和 `odom` 到 `axis` 坐标变换。

#### 4.3.4 Create a launch file

[15] Create a new `second_ros2_ws/src/urdf_tutorial_r2d2/launch` folder. Open your editor and paste the following code, saving it as `second_ros2_ws/src/urdf_tutorial_r2d2/launch/demo_launch.py`

> [15] 新建一个 `second_ros2_ws/src/urdf_tutorial_r2d2/launch` 文件夹。打开编辑器并将以下代码粘贴保存为 `second_ros2_ws/src/urdf_tutorial_r2d2/launch/demo_launch.py`

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import FileContent, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time', default='false')
    urdf = FileContent(
        PathJoinSubstitution([FindPackageShare('urdf_tutorial_r2d2'), 'r2d2.urdf.xml']))

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time, 'robot_description': urdf}],
            arguments=[urdf]),
        Node(
            package='urdf_tutorial_r2d2',
            executable='state_publisher',
            name='state_publisher',
            output='screen'),
    ])
```

> **说明：** 在启动文件中读取 URDF 传给 `robot_state_publisher`，并同时启动 `state_publisher` 节点。

#### 4.3.5 Edit the setup.py file

[16] You must tell the **colcon** build tool how to install your Python package. Edit the `second_ros2_ws/src/urdf_tutorial_r2d2/setup.py` file as follows:

> [16] 你必须告诉 **colcon** 构建工具如何安装你的 Python 功能包。按如下方式编辑 `second_ros2_ws/src/urdf_tutorial_r2d2/setup.py` 文件：

[17] - include these import statements

> [17] - 包含以下导入语句

```python
import os
from glob import glob
from setuptools import setup
from setuptools import find_packages
```

> **说明：** 导入 `os`、`glob` 和 `setuptools` 模块，以便在打包时收集安装资源路径。

[18] - append these 2 lines inside `data_files`

> [18] - 在 `data_files` 内追加这两行

```python
data_files=[
  ...
  (os.path.join('share', package_name, 'launch'), glob('launch/*')),
  (os.path.join('share', package_name), glob('urdf/*')),
],
```

> **说明：** 配置 `data_files`，使 `launch` 启动文件和 `urdf` 模型及 RViz 配置随包安装到 `share` 目录。

[19] - modify the `entry_points` table so you can later run 'state_publisher' from a console

> [19] - 修改 `entry_points` 表，以便稍后可以从控制台运行“state_publisher”

```python
'console_scripts': [
    'state_publisher = urdf_tutorial_r2d2.state_publisher:main'
],
```

> **说明：** 在 `console_scripts` 中注册 `state_publisher` 可执行入口点。

[20] Save the `setup.py` file with your changes.

> [20] 保存包含你修改的 `setup.py` 文件。

#### 4.3.6 Install the package

```bash
$ cd second_ros2_ws
$ colcon build --symlink-install --packages-select urdf_tutorial_r2d2
```

> **说明：** 使用 `colcon build` 构建并安装 `urdf_tutorial_r2d2` 功能包。

[21] Source the setup files:

> [21] 加载环境设置文件：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ source install/setup.bash
```

> **说明：** 加载当前工作空间的 `install/setup.bash` 环境配置。

#### 4.3.7 View the results

[22] Launch the package

> [22] 启动功能包

```bash
$ ros2 launch urdf_tutorial_r2d2 demo_launch.py
```

> **说明：** 运行 `demo_launch.py`，启动 `robot_state_publisher` 与 `state_publisher` 节点。

[23] Open a new terminal, the run Rviz using

> [23] 打开一个新终端，然后使用以下命令运行 RViz

```bash
$ rviz2 -d `ros2 pkg prefix urdf_tutorial_r2d2 --share`/r2d2.rviz
```

> **说明：** 加载已安装的功能包共享目录中的 `r2d2.rviz` 配置并启动 `rviz2` 可视化界面。

[24] See the [User Guide](http://wiki.ros.org/rviz/UserGuide) for details on how to use Rviz.

> [24] 有关如何使用 RViz 的详细信息，请参阅[用户指南](http://wiki.ros.org/rviz/UserGuide)。

### 4.4 Summary

[25] You created a `JointState` publisher node and coupled it with `robot_state_publisher` to simulate a walking robot. The code used in these examples is originally from [here](https://github.com/benbongalon/ros2-migration/tree/master/urdf_tutorial).

> [25] 你创建了一个 `JointState` 发布者节点，并将其与 `robot_state_publisher` 耦合起来以仿真一个行走机器人。这些示例中使用的代码最初来自[此处](https://github.com/benbongalon/ros2-migration/tree/master/urdf_tutorial)。

[26] Credit is given to the authors of this [ROS 1 tutorial](http://wiki.ros.org/urdf/Tutorials/Using%20urdf%20with%20robot_state_publisher) from which some content was reused.

> [26] 本教程部分内容复用了这篇 [ROS 1 教程](http://wiki.ros.org/urdf/Tutorials/Using%20urdf%20with%20robot_state_publisher)，特此向原作者致谢。
