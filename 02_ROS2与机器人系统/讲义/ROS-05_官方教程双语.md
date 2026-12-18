# ROS-05 官方教程双语对照（ROS 2 Jazzy）

五篇官方教程按块对照：英文原文 → 中文译文 → 代码说明。`[n]` 是块号，**每篇从 1 重新开始**，与同目录 [ROS-05_英文骨架.md](ROS-05_英文骨架.md) 一一对应（共 127 个原文块 + 53 段代码）。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块的一句话解释，不是原文。
- `> 〔原文此处有……〕` 是编者注，标明原文网页此处插有截图或平台标签页。
- 章节标题保留英文，方便回原文网站定位。

> 这份材料包含哪几篇、为什么读它们：
> - 第 1 篇 Introducing tf2：坐标系树、view_frames、tf2_echo 的概念和工具。
> - 第 2 篇 Writing a listener (Python)：Buffer、TransformListener、lookup_transform 的方向与时间参数。
> - 第 3 篇 Quaternion fundamentals：四元数分量与顺序、RPY 转换、旋转、求逆、相对旋转。
> - 第 4 篇 Using time (C++)：time 0 表示“最新可用”、请求 now 为何会出现未来外推、Buffer 延迟与 timeout。
> - 第 5 篇 Debugging tf2 problems：用 frames 树、tf2_echo、tf2_monitor 和时间戳查错，理解外推报错。

> 和讲义的对应（`ROS-05_TF2与坐标查询.md` 四题）：
> - 第 1 题（解释两条 lookup 的方向、应用变换是两个动作）：第 1、2 篇。
> - 第 2 题（手算 T 与逆、四元数 x,y,z,w）：第 2、3 篇；第 3 篇是手算四元数的前置。
> - 第 3 题（图采时间与 latest 的区别、至少三项证据）：第 2、4、5 篇，尤其第 4、5 篇的时间与报错解释。
> - 第 4 题（订阅 PointStamped、按消息 stamp 查询、失败记录、离线 Buffer）：第 2 篇，配合 ROS-06 的 Clock and Time 和讲义。

> 前因后果与取舍：
> - 第 2 篇 listener 教程在 ROS-06_官方教程双语.md 第 3 节也出现过；这里仍保留原文，方便 ROS-05 单独阅读时上下文完整，编号与本材料一致。
> - listener 教程的前置是 broadcaster / static broadcaster 教程和 `learning_tf2_py` 包；本材料没有收进广播器教程。做 ROS-05 练习不要求先写完广播器：可以用 ROS-04 的 `robot_state_publisher`，或用 `static_transform_publisher` 提供静态变换来测试；如果要完整复现海龟演示，再按官方 Tf2 目录补读那两篇教程。
> - 第 4、5 篇是 C++ 教程，这里只要求读概念、报错和工具用法；C++ 代码块原样保留，不用会写 C++。Python 的对应写法以第 2 篇和讲义为准。
> - 官方其他 TF2 教程（如 Adding a Frame、Time travel with tf2、Using stamped datatypes with tf2 message filter）不在这几道题的必需范围内，没有收录；需要时去官方 Tf2 目录按标题查。

> 建议读法：1 → 2 → 3 → 4 → 5；第 2 篇动手，第 3 篇补四元数，第 4、5 篇补“时间”和“排错”的前因后果。

## 1. Introducing `tf2`

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html

[1] **Goal:** Run a turtlesim demo and see some of the power of tf2 in a multi-robot example using turtlesim.

> [1] **目标：** 运行一个 turtlesim 演示，并在使用 turtlesim 的多机器人示例中了解 tf2 的部分强大功能。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 1.1 Installing the demo

[4] Let's start by installing the demo package and its dependencies.

> [4] 让我们先安装演示功能包及其依赖项。

> 〔原文此处有 Ubuntu Packages / RHEL Packages / From Source 标签页，本材料只保留 Ubuntu Packages 版〕

```bash
$ sudo apt-get install ros-jazzy-rviz2 ros-jazzy-turtle-tf2-py ros-jazzy-tf2-ros ros-jazzy-tf2-tools ros-jazzy-turtlesim
```

> **说明：** 通过 `apt-get` 安装 turtlesim、rviz2 及 tf2 演示与工具包。

### 1.2 Running the demo

[5] Now that we've installed the `turtle_tf2_py` tutorial package let's run the demo. First, open a new terminal and [source your ROS 2 installation](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Configuring-ROS2-Environment.html) so that `ros2` commands will work. Then run the following command:

> [5] 既然我们已经安装了 `turtle_tf2_py` 教程功能包，现在就来运行这个演示。首先，打开一个新终端并[加载你的 ROS 2 安装环境](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Configuring-ROS2-Environment.html)，使 `ros2` 命令可以正常使用。然后运行以下命令：

```bash
$ ros2 launch turtle_tf2_py turtle_tf2_demo.launch.py
```

> **说明：** 启动 `turtle_tf2_py` 演示启动文件，拉起双海龟跟随仿真。

[6] You will see the turtlesim start with two turtles.

> [6] 你将看到 turtlesim 启动并显示两只海龟。

> 〔原文此处有图：images/turtlesim_follow1.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_follow1.png）〕

[7] In the second terminal window type the following command:

> [7] 在第二个终端窗口中输入以下命令：

```bash
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动键盘遥控节点 `turtle_teleop_key`，用于控制第一只海龟移动。

[8] Once the turtlesim is started you can drive the central turtle around in the turtlesim using the keyboard arrow keys, select the second terminal window so that your keystrokes will be captured to drive the turtle.

> [8] turtlesim 启动后，你可以使用键盘方向键在 turtlesim 中驾驶中央那只海龟四处移动，请选中第二个终端窗口，以便捕获你的按键来驾驶海龟。

> 〔原文此处有图：images/turtlesim_follow2.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_follow2.png）〕

[9] You can see that one turtle continuously moves to follow the turtle you are driving around.

> [9] 你可以看到其中一只海龟在持续移动，跟随你所驾驶的海龟。

### 1.3 What is happening?

[10] This demo is using the tf2 library to create three coordinate frames: a `world` frame, a `turtle1` frame, and a `turtle2` frame. This tutorial uses a *tf2 broadcaster* to publish the turtle coordinate frames and a *tf2 listener* to compute the difference in the turtle frames and move one turtle to follow the other.

> [10] 这个演示使用 tf2 库创建了三个坐标系：一个 `world` 坐标系、一个 `turtle1` 坐标系和一个 `turtle2` 坐标系。本教程使用一个 *tf2 广播器*来发布海龟坐标系，并使用一个 *tf2 监听器*来计算海龟坐标系之间的差异，从而移动一只海龟去跟随另一只。

### 1.4 tf2 tools

[11] Now let's look at how tf2 is being used to create this demo. We can use `tf2_tools` to look at what tf2 is doing behind the scenes.

> [11] 现在让我们看看 tf2 是如何被用来实现这个演示的。我们可以使用 `tf2_tools` 来查看 tf2 在幕后正在做什么。

#### 1.4.1 Using view_frames

[12] `view_frames` creates a diagram of the frames being broadcast by tf2 over ROS. Note that this utility only works on Linux; if you are Windows, skip to "Using tf2_echo" below.

> [12] `view_frames` 会生成一张由 tf2 通过 ROS 广播的坐标系关系图。请注意该工具仅在 Linux 上可用；如果你使用 Windows，请跳至下面的“Using tf2_echo”。

```bash
$ ros2 run tf2_tools view_frames
Listening to tf data during 5 seconds...
Generating graph in frames.pdf file...
```

> **说明：** 运行 `view_frames` 监听 5 秒 TF 数据并生成坐标系树结构图 `frames.pdf`。

[13] Here a tf2 listener is listening to the frames that are being broadcast over ROS and drawing a tree of how the frames are connected. To view the tree, open the resulting `frames.pdf` with your favorite PDF viewer.

> [13] 在这里，一个 tf2 监听器正在监听通过 ROS 广播的坐标系，并绘制出这些坐标系如何连接的树。要查看这棵树，请用你喜欢的 PDF 阅读器打开生成的 `frames.pdf`。

> 〔原文此处有图：images/turtlesim_frames.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_frames.png）〕

[14] Here we can see three frames that are broadcast by tf2: `world`, `turtle1`, and `turtle2`. The `world` frame is the parent of the `turtle1` and `turtle2` frames. `view_frames` also reports some diagnostic information about when the oldest and most recent frame transforms were received and how fast the tf2 frame is published to tf2 for debugging purposes.

> [14] 在这里我们可以看到 tf2 广播的三个坐标系：`world`、`turtle1` 和 `turtle2`。`world` 坐标系是 `turtle1` 和 `turtle2` 坐标系的父坐标系。`view_frames` 还会报告一些用于调试的诊断信息，包括最旧和最新坐标系变换的接收时间以及 tf2 坐标系发布到 tf2 的速率。

#### 1.4.2 Using tf2_echo

[15] `tf2_echo` reports the transform between any two frames broadcast over ROS.

> [15] `tf2_echo` 报告通过 ROS 广播的任意两个坐标系之间的变换。

[16] Usage:

> [16] 用法：

```bash
$ ros2 run tf2_ros tf2_echo [source_frame] [target_frame]
```

> **说明：** 展示使用 `tf2_echo` 查询源坐标系到目标坐标系变换的命令语法。

[17] Let's look at the transform of the `turtle2` frame with respect to `turtle1` frame which is equivalent to:

> [17] 让我们查看 `turtle2` 坐标系相对于 `turtle1` 坐标系的变换，等价于：

```bash
$ ros2 run tf2_ros tf2_echo turtle2 turtle1
At time 1683385337.850619099
- Translation: [2.157, 0.901, 0.000]
- Rotation: in Quaternion [0.000, 0.000, 0.172, 0.985]
- Rotation: in RPY (radian) [0.000, -0.000, 0.345]
- Rotation: in RPY (degree) [0.000, -0.000, 19.760]
- Matrix:
  0.941 -0.338  0.000  2.157
  0.338  0.941  0.000  0.901
  0.000  0.000  1.000  0.000
  0.000  0.000  0.000  1.000
At time 1683385338.841997774
- Translation: [1.256, 0.216, 0.000]
- Rotation: in Quaternion [0.000, 0.000, -0.016, 1.000]
- Rotation: in RPY (radian) [0.000, 0.000, -0.032]
- Rotation: in RPY (degree) [0.000, 0.000, -1.839]
- Matrix:
  0.999  0.032  0.000  1.256
 -0.032  0.999 -0.000  0.216
 -0.000  0.000  1.000  0.000
  0.000  0.000  0.000  1.000
```

> **说明：** 实时打印 `turtle2` 与 `turtle1` 之间的平移、四元数、RPY 欧拉角和齐次变换矩阵。

[18] You will see the transform displayed as the `tf2_echo` listener receives the frames broadcast over ROS 2.

> [18] 当 `tf2_echo` 监听器接收到通过 ROS 2 广播的坐标系时，你将看到显示出来的变换。

[19] As you drive your turtle around you will see the transform change as the two turtles move relative to each other.

> [19] 当你驾驶海龟四处移动时，随着两只海龟彼此相对运动，你会看到变换发生变化。

### 1.5 rviz2 and tf2

[20] `rviz2` is a visualization tool that is useful for examining tf2 frames. Let's look at our turtle frames using `rviz2` by starting it with a configuration file using the `-d` option:

> [20] `rviz2` 是一个有助于检查 tf2 坐标系的可视化工具。让我们使用 `-d` 选项加载配置文件来启动 `rviz2`，从而查看我们的海龟坐标系：

> 〔原文此处有 Linux / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ ros2 run rviz2 rviz2 -d $(ros2 pkg prefix --share turtle_tf2_py)/rviz/turtle_rviz.rviz
```

> **说明：** 加载 `turtle_tf2_py` 自带的 `.rviz` 配置文件并启动 `rviz2` 可视化界面。

> 〔原文此处有图：images/turtlesim_rviz.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_rviz.png）〕

[21] In the side bar you will see the frames broadcast by tf2. As you drive the turtle around you will see the frames move in rviz.

> [21] 在侧边栏中你会看到 tf2 广播的坐标系。当你驾驶海龟移动时，你会看到坐标系在 rviz 中随之移动。

## 2. Writing a listener (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.html

[1] **Goal:** Learn how to use tf2 to get access to frame transformations.

> [1] **目标：** 学习如何使用 tf2 获取坐标系变换。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 2.1 Background

[4] In previous tutorials we created a tf2 broadcaster to publish the pose of a turtle to tf2.

> [4] 在前面的教程中，我们创建了一个 tf2 广播器，将海龟的位姿发布到 tf2。

[5] In this tutorial we'll create a tf2 listener to start using tf2.

> [5] 在本教程中，我们将创建一个 tf2 监听器来开始使用 tf2。

### 2.2 Prerequisites

[6] This tutorial assumes you have completed the [tf2 static broadcaster tutorial (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Static-Broadcaster-Py.html) and [tf2 broadcaster tutorial (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Broadcaster-Py.html). In the previous tutorial, we created a `learning_tf2_py` package, which is where we will continue working from.

> [6] 本教程假设你已经完成了 [tf2 静态广播器教程（Python）](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Static-Broadcaster-Py.html) 和 [tf2 广播器教程（Python）](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Broadcaster-Py.html)。在上一篇教程中，我们创建了一个 `learning_tf2_py` 功能包，我们将从那里继续工作。

### 2.3 Tasks

#### 2.3.1 Write the listener node

[7] Let's first create the source files. Go to the `learning_tf2_py` package we created in the previous tutorial. Inside the `src/learning_tf2_py/learning_tf2_py` directory download the example listener code by entering the following command:

> [7] 让我们先创建源文件。转到我们在上一篇教程中创建的 `learning_tf2_py` 功能包。在 `src/learning_tf2_py/learning_tf2_py` 目录内，输入以下命令下载示例监听器代码：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ wget https://raw.githubusercontent.com/ros/geometry_tutorials/jazzy/turtle_tf2_py/turtle_tf2_py/turtle_tf2_listener.py
```

> **说明：** 从 `geometry_tutorials` 仓库下载 `turtle_tf2_listener.py` 示例代码。

[8] Now open the file called `turtle_tf2_listener.py` using your preferred text editor.

> [8] 现在用你喜欢的文本编辑器打开名为 `turtle_tf2_listener.py` 的文件。

```python
import math

from geometry_msgs.msg import Twist

import rclpy
from rclpy.node import Node

from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener

from turtlesim.srv import Spawn

class FrameListener(Node):

    def __init__(self):
        super().__init__('turtle_tf2_frame_listener')

        # Declare and acquire `target_frame` parameter
        self.target_frame = self.declare_parameter(
          'target_frame', 'turtle1').get_parameter_value().string_value

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Create a client to spawn a turtle
        self.spawner = self.create_client(Spawn, 'spawn')
        # Boolean values to store the information
        # if the service for spawning turtle is available
        self.turtle_spawning_service_ready = False
        # if the turtle was successfully spawned
        self.turtle_spawned = False

        # Create turtle2 velocity publisher
        self.publisher = self.create_publisher(Twist, 'turtle2/cmd_vel', 1)

        # Call on_timer function every second
        self.timer = self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        # Store frame names in variables that will be used to
        # compute transformations
        from_frame_rel = self.target_frame
        to_frame_rel = 'turtle2'

        if self.turtle_spawning_service_ready:
            if self.turtle_spawned:
                # Look up for the transformation between target_frame and turtle2 frames
                # and send velocity commands for turtle2 to reach target_frame
                try:
                    t = self.tf_buffer.lookup_transform(
                        to_frame_rel,
                        from_frame_rel,
                        rclpy.time.Time())
                except TransformException as ex:
                    self.get_logger().info(
                        f'Could not transform {to_frame_rel} to {from_frame_rel}: {ex}')
                    return

                msg = Twist()
                scale_rotation_rate = 1.0
                msg.angular.z = scale_rotation_rate * math.atan2(
                    t.transform.translation.y,
                    t.transform.translation.x)

                scale_forward_speed = 0.5
                msg.linear.x = scale_forward_speed * math.sqrt(
                    t.transform.translation.x ** 2 +
                    t.transform.translation.y ** 2)

                self.publisher.publish(msg)
            else:
                if self.result.done():
                    self.get_logger().info(
                        f'Successfully spawned {self.result.result().name}')
                    self.turtle_spawned = True
                else:
                    self.get_logger().info('Spawn is not finished')
        else:
            if self.spawner.service_is_ready():
                # Initialize request with turtle name and coordinates
                # Note that x, y and theta are defined as floats in turtlesim/srv/Spawn
                request = Spawn.Request()
                request.name = 'turtle2'
                request.x = float(4)
                request.y = float(2)
                request.theta = float(0)
                # Call request
                self.result = self.spawner.call_async(request)
                self.turtle_spawning_service_ready = True
            else:
                # Check if the service is ready
                self.get_logger().info('Service is not ready')

def main():
    rclpy.init()
    node = FrameListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    rclpy.shutdown()
```

> **说明：** 定义监听坐标变换、生成 `turtle2` 并按目标偏移发布速度指令的完整节点。

##### 2.3.1.1 Examine the code

[9] To understand how the service behind spawning turtle works, please refer to [writing a simple service and client (Python)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html) tutorial.

> [9] 要了解生成海龟背后的服务如何工作，请参阅[编写简单的服务端和客户端（Python）](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html)教程。

[10] Now, let's take a look at the code that is relevant to get access to frame transformations. The `tf2_ros` package provides an implementation of a `TransformListener` to help make the task of receiving transforms easier.

> [10] 现在，让我们来看一下与获取坐标系变换相关的代码。`tf2_ros` 功能包提供了 `TransformListener` 的实现，以帮助简化接收变换的任务。

```python
from tf2_ros.transform_listener import TransformListener
```

> **说明：** 从 `tf2_ros.transform_listener` 模块导入 `TransformListener` 类。

[11] Here, we create a `TransformListener` object. Once the listener is created, it starts receiving tf2 transformations over the wire, and buffers them for up to 10 seconds.

> [11] 在这里，我们创建一个 `TransformListener` 对象。监听器一旦创建，就会开始通过网络接收 tf2 变换，并将它们缓冲在缓冲区中最多 10 秒。

```python
self.tf_listener = TransformListener(self.tf_buffer, self)
```

> **说明：** 实例化 `TransformListener`，将收到的 tf2 变换自动存入 `self.tf_buffer` 缓冲区。

[12] Finally, we query the listener for a specific transformation. We call `lookup_transform` method with following arguments:

> [12] 最后，我们向监听器查询一个特定的变换。我们按以下参数调用 `lookup_transform` 方法：

[13] #. Target frame

> [13] #. 目标坐标系

[14] #. Source frame

> [14] #. 源坐标系

[15] #. The time at which we want to transform

> [15] #. 我们想要进行变换的时刻

[16] Providing `rclpy.time.Time()` will just get us the latest available transform. All this is wrapped in a try-except block to handle possible exceptions.

> [16] 传入 `rclpy.time.Time()` 将直接为我们获取最新可用的变换。所有这些都包裹在一个 try-except 块中，以处理可能出现的异常。

```python
t = self.tf_buffer.lookup_transform(
    to_frame_rel,
    from_frame_rel,
    rclpy.time.Time())
```

> **说明：** 调用 `lookup_transform` 查询从源坐标系到目标坐标系的最新可用变换。

##### 2.3.1.2 Add an entry point

[17] To allow the `ros2 run` command to run your node, you must add the entry point to `setup.py` (located in the `src/learning_tf2_py` directory).

> [17] 为了让 `ros2 run` 命令能够运行你的节点，你必须在 `setup.py`（位于 `src/learning_tf2_py` 目录中）中添加入口点。

[18] Add the following line between the `'console_scripts':` brackets:

> [18] 在 `'console_scripts':` 的括号之间添加以下行：

```python
'turtle_tf2_listener = learning_tf2_py.turtle_tf2_listener:main',
```

> **说明：** 在 `setup.py` 中注册 `turtle_tf2_listener` 可执行入口点。

#### 2.3.2 Update the launch file

[19] Open the launch file called `turtle_tf2_demo_launch` with extension `.py`, `.xml`, or `.yaml` in the `src/learning_tf2_py/launch` directory with your text editor, add two new nodes to the launch description, add a launch argument, and add the imports. The resulting file should look like:

> [19] 用你的文本编辑器打开位于 `src/learning_tf2_py/launch` 目录中名为 `turtle_tf2_demo_launch`（扩展名为 `.py`、`.xml` 或 `.yaml`）的启动文件，向启动描述中添加两个新节点、添加一个启动参数，并添加导入语句。生成的文件应如下所示：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim'
        ),
        Node(
            package='learning_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster1',
            parameters=[
                {'turtlename': 'turtle1'}
            ]
        ),
        DeclareLaunchArgument(
            'target_frame', default_value='turtle1',
            description='Target frame name.'
        ),
        Node(
            package='learning_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster2',
            parameters=[
                {'turtlename': 'turtle2'}
            ]
        ),
        Node(
            package='learning_tf2_py',
            executable='turtle_tf2_listener',
            name='listener',
            parameters=[
                {'target_frame': LaunchConfiguration('target_frame')}
            ]
        ),
    ])
```

> **说明：** 在启动文件中声明 `target_frame` 参数并启动双海龟广播器与监听器节点。

[20] This will declare a `target_frame` launch argument, start a broadcaster for second turtle that we will spawn and listener that will subscribe to those transformations.

> [20] 这将声明一个 `target_frame` 启动参数，为我们即将生成的第二只海龟启动一个广播器，并启动一个将订阅这些变换的监听器。

#### 2.3.3 Build

[21] Run `rosdep` in the root of your workspace to check for missing dependencies.

> [21] 在工作空间的根目录中运行 `rosdep` 以检查缺失的依赖项。

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ rosdep install -i --from-path src --rosdistro jazzy -y
```

> **说明：** 在工作空间根目录检查并自动安装缺失的功能包依赖。

[22] Still in the root of your workspace, build your package:

> [22] 仍在工作空间的根目录中，构建你的功能包：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ colcon build --packages-select learning_tf2_py
```

> **说明：** 使用 `colcon build` 单独编译构建 `learning_tf2_py` 功能包。

[23] Open a new terminal, navigate to the root of your workspace, and source the setup files:

> [23] 打开一个新终端，导航到你工作空间的根目录，并加载环境设置文件：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```bash
$ . install/setup.bash
```

> **说明：** 在工作空间根目录加载局部构建生成的 `install/setup.bash` 环境配置。

#### 2.3.4 Run

[24] Now you're ready to start your full turtle demo:

> [24] 现在你已准备好启动完整的海龟演示：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```bash
$ ros2 launch learning_tf2_py turtle_tf2_demo_launch.py
```

> **说明：** 运行启动文件以同时拉起 `turtlesim` 仿真与广播/监听节点。

[25] You should see the turtle sim with two turtles. In the second terminal window type the following command:

> [25] 你应该会看到带有两只海龟的 turtlesim 仿真窗口。在第二个终端窗口中输入以下命令：

```bash
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动 `turtle_teleop_key` 键盘遥控节点以手动控制第一只海龟。

[26] To see if things work, simply drive around the first turtle using the arrow keys (make sure your terminal window is active, not your simulator window), and you'll see the second turtle following the first one!

> [26] 要查看是否正常工作，只需使用方向键驾驶第一只海龟四处移动（请确保当前活动的是终端窗口，而不是仿真器窗口），你就会看到第二只海龟跟随着第一只移动！

### 2.4 Summary

[27] In this tutorial you learned how to use tf2 to get access to frame transformations. You also have finished writing your own turtlesim demo that you first tried in [Introduction to tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html) tutorial.

> [27] 在本教程中，你学习了如何使用 tf2 来获取坐标系变换。你还完成了编写自己的 turtlesim 演示，该演示你在 [tf2 简介](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html)教程中曾首次体验过。

## 3. Quaternion fundamentals

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Quaternion-Fundamentals.html

[1] **Goal:** Learn the basics of quaternion usage in ROS 2.

> [1] **目标：** 学习 ROS 2 中四元数用法的基础知识。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 3.1 Background

[4] A quaternion is a 4-tuple representation of orientation, which is more concise than a rotation matrix. Quaternions are very efficient for analyzing situations where rotations in three dimensions are involved. Quaternions are used widely in robotics, quantum mechanics, computer vision, and 3D animation.

> [4] 四元数是朝向的一种四元组表示，它比旋转矩阵更简洁。在涉及三维旋转的情形下，四元数用于分析时非常高效。四元数广泛应用于机器人学、量子力学、计算机视觉和 3D 动画中。

[5] You can learn more about the underlying mathematical concept on [Wikipedia](https://en.wikipedia.org/wiki/Quaternion). You can also take a look at an explorable video series [Visualizing quaternions](https://eater.net/quaternions) made by [3blue1brown](https://www.youtube.com/3blue1brown).

> [5] 你可以在 [Wikipedia](https://en.wikipedia.org/wiki/Quaternion) 上了解更多关于其底层数学概念的知识。你还可以观看由 [3blue1brown](https://www.youtube.com/3blue1brown) 制作的互动探索系列视频 [Visualizing quaternions](https://eater.net/quaternions)。

[6] In this tutorial, you will learn how quaternions and conversion methods work in ROS 2.

> [6] 在本教程中，你将学习四元数及其转换方法在 ROS 2 中是如何工作的。

### 3.2 Prerequisites

[7] You can take a look at libraries like [transforms3d](https://github.com/matthew-brett/transforms3d), [scipy.spatial.transform](https://github.com/scipy/scipy/tree/master/scipy/spatial/transform), [pytransform3d](https://github.com/rock-learning/pytransform3d), [numpy-quaternion](https://github.com/moble/quaternion) or [blender.mathutils](https://docs.blender.org/api/master/mathutils.html).

> [7] 你可以了解一下诸如 [transforms3d](https://github.com/matthew-brett/transforms3d)、[scipy.spatial.transform](https://github.com/scipy/scipy/tree/master/scipy/spatial/transform)、[pytransform3d](https://github.com/rock-learning/pytransform3d)、[numpy-quaternion](https://github.com/moble/quaternion) 或 [blender.mathutils](https://docs.blender.org/api/master/mathutils.html) 等库。

[8] However, this is not a hard requirement and you can stick to any other geometric transformation library that suit you best.

> [8] 不过，这并非硬性要求，你可以继续使用最适合你的任何其他几何变换库。

### 3.3 Components of a quaternion

[9] ROS 2 uses quaternions to track and apply rotations. A quaternion has 4 components `(x, y, z, w)`. In ROS 2, `w` is last, but in some libraries like Eigen, `w` can be placed at the first position.

> [9] ROS 2 使用四元数来跟踪和应用旋转。一个四元数有 4 个分量 `(x, y, z, w)`。在 ROS 2 中，`w` 位于最后，但在 Eigen 等部分库中，`w` 可以放在第一个位置。

[10] The commonly-used unit quaternion that yields no rotation about the x/y/z axes is `(0, 0, 0, 1)`, and can be created in a following way:

> [10] 绕 x/y/z 轴不产生任何旋转的常用单位四元数是 `(0, 0, 0, 1)`，可以通过如下方式创建：

```cpp
#include <tf2/LinearMath/Quaternion.h>
...

tf2::Quaternion q;
// Create a quaternion from roll/pitch/yaw in radians (0, 0, 0)
q.setRPY(0, 0, 0);
// Print the quaternion components (0, 0, 0, 1)
RCLCPP_INFO(this->get_logger(), "%f %f %f %f",
            q.x(), q.y(), q.z(), q.w());
```

> **说明：** 用 `setRPY(0, 0, 0)` 构造无旋转的单位四元数并打印四个分量。

[11] The magnitude of a quaternion should always be one. If numerical errors cause a quaternion magnitude other than one, ROS 2 will print warnings. To avoid these warnings, normalize the quaternion:

> [11] 四元数的模长应始终为 1。如果数值误差导致四元数的模长不为 1，ROS 2 将打印警告。为避免这些警告，请对该四元数进行归一化：

```cpp
q.normalize();
```

> **说明：** 调用 `q.normalize()` 将四元数归一化为单位四元数。

### 3.4 Quaternion types in ROS 2

[12] ROS 2 uses two quaternion datatypes: `tf2::Quaternion` and its equivalent `geometry_msgs::msg::Quaternion`. To convert between them in C++, use the methods of `tf2_geometry_msgs`.

> [12] ROS 2 使用两种四元数数据类型：`tf2::Quaternion` 及其等价的 `geometry_msgs::msg::Quaternion`。要在 C++ 中在两者之间转换，请使用 `tf2_geometry_msgs` 的方法。

```cpp
#include <tf2_geometry_msgs/tf2_geometry_msgs.hpp>
...

tf2::Quaternion tf2_quat, tf2_quat_from_msg;
tf2_quat.setRPY(roll, pitch, yaw);
// Convert tf2::Quaternion to geometry_msgs::msg::Quaternion
geometry_msgs::msg::Quaternion msg_quat = tf2::toMsg(tf2_quat);

// Convert geometry_msgs::msg::Quaternion to tf2::Quaternion
tf2::convert(msg_quat, tf2_quat_from_msg);
// or
tf2::fromMsg(msg_quat, tf2_quat_from_msg);
```

> **说明：** 演示 `tf2::Quaternion` 与 `geometry_msgs::msg::Quaternion` 消息类型之间的相互转换。

[13] There is no `tf2::Quaternion` equivalent in Python. Instead, the builtin `list` is used.

> [13] 在 Python 中没有与 `tf2::Quaternion` 等价的类型。取而代之的是使用内置的 `list`。

```python
from geometry_msgs.msg import Quaternion
...

# Create a list of floats, which is compatible with tf2
# Quaternion methods
quat_tf = [0.0, 1.0, 0.0, 0.0]

# Convert a list to geometry_msgs.msg.Quaternion
msg_quat = Quaternion(x=quat_tf[0], y=quat_tf[1], z=quat_tf[2], w=quat_tf[3])
```

> **说明：** 在 Python 中用四元浮点列表表示四元数并构造 `Quaternion` 消息对象。

### 3.5 Quaternion operations

#### 3.5.1 Think in RPY then convert to quaternion

[14] It's easy for us to think of rotations about axes, but hard to think in terms of quaternions. A suggestion is to calculate target rotations in terms of the three individual rotations *roll* (about an X-axis), *pitch* (about the Y-axis), and *yaw* (about the Z-axis), and then convert to a quaternion.

> [14] 我们很容易思考绕轴的旋转，但很难直接用四元数思考。一个建议是以三个独立的旋转——*横滚*（绕 X 轴）、*俯仰*（绕 Y 轴）和*偏航*（绕 Z 轴）——来计算目标旋转，然后再转换为四元数。

```python
# quaternion_from_euler method is available in turtle_tf2_py/turtle_tf2_py/turtle_tf2_broadcaster.py
q = quaternion_from_euler(1.5707, 0, -1.5707)
print(f'The quaternion representation is x: {q[0]} y: {q[1]} z: {q[2]} w: {q[3]}.')
```

> **说明：** 调用 `quaternion_from_euler` 将 RPY 欧拉角转换为 `(x, y, z, w)` 四元数并打印。

[15] This method relates to [Euler angles](https://en.wikipedia.org/wiki/Euler_angles). There are several ways of applying Euler angles. The one described above, which ROS 2 adopts, is called *fixed (or static) frame* RPY.

> [15] 这种方法与[欧拉角](https://en.wikipedia.org/wiki/Euler_angles)有关。应用欧拉角有多种方式。上面描述的、也是 ROS 2 所采用的方式，被称为*固定（或静态）坐标系* RPY。

[16] This means that the three individual rotations are applied to the original, unmoving coordinate axes. This is contrary to *relative frame*, where rotations are applied to the coordinate axes that get transformed by preceding rotations.

> [16] 这意味着三个独立的旋转都是施加在原始的、不动的坐标轴上的。这与*相对坐标系*相反，在后者中，旋转是施加在经由前面旋转变换后的坐标轴上的。

#### 3.5.2 Applying a quaternion rotation

[17] To apply the rotation of one quaternion to a pose, simply multiply the previous quaternion of the pose by the quaternion representing the desired rotation. The order of this multiplication matters.

> [17] 要将一个四元数的旋转应用到一个位姿上，只需将该位姿先前的四元数与表示所需旋转的四元数相乘即可。该乘法的顺序很重要。

[18] C++

> [18] C++

```cpp
#include <tf2_geometry_msgs/tf2_geometry_msgs.hpp>
...

tf2::Quaternion q_orig, q_rot, q_new;

q_orig.setRPY(0.0, 0.0, 0.0);
// Rotate the previous pose by 180* about X
q_rot.setRPY(3.14159, 0.0, 0.0);
q_new = q_rot * q_orig;
q_new.normalize();
```

> **说明：** 在 C++ 中通过四元数左乘将绕 X 轴旋转 180° 应用到原位姿并归一化。

[19] Python

> [19] Python

```python
q_orig = quaternion_from_euler(0, 0, 0)
# Rotate the previous pose by 180* about X
q_rot = quaternion_from_euler(3.14159, 0, 0)
q_new = quaternion_multiply(q_rot, q_orig)
```

> **说明：** 在 Python 中调用 `quaternion_multiply` 将旋转四元数乘到原位姿四元数上。

#### 3.5.3 Inverting a quaternion

[20] An easy way to invert a quaternion is to negate the x-, y-, and z-components:

> [20] 对四元数求逆的一种简便方法是将 x、y 和 z 分量取反：

```python
q[0] = -q[0]
q[1] = -q[1]
q[2] = -q[2]
```

> **说明：** 保持 `w` 不变而对四元数的 `x/y/z` 分量取反，求得单位四元数的逆（共轭）。

[21] Note: This should not be confused with negating *all* elements of the quaternion.

> [21] 注意：不要将此与把四元数的*所有*元素都取反混淆。

#### 3.5.4 Relative rotations

[22] Say you have two quaternions from the same frame, `q_1` and `q_2`. You want to find the relative rotation, `q_r`, that converts `q_1` to `q_2` in a following manner:

> [22] 假设你有两个来自同一坐标系的四元数 `q_1` 和 `q_2`。你想找到按如下方式将 `q_1` 转换到 `q_2` 的相对旋转 `q_r`：

```cpp
q_2 = q_r * q_1
```

> **说明：** 写出相对旋转 `q_r` 将 `q_1` 变为 `q_2` 的四元数乘法关系式。

[23] You can solve for `q_r` similarly to solving a matrix equation. Invert `q_1` and right-multiply both sides. Again, the order of multiplication is important:

> [23] 你可以像解矩阵方程那样求解 `q_r`。对 `q_1` 求逆并在等式两边右乘。同样，乘法的顺序非常重要：

```cpp
q_r = q_2 * q_1_inverse
```

> **说明：** 两边右乘 `q_1` 的逆得到求解相对旋转 `q_r` 的表达式。

[24] Here's an example to get the relative rotation from the previous robot pose to the current robot pose in python:

> [24] 下面是在 Python 中求从上一个机器人位姿到当前机器人位姿的相对旋转的示例：

```python
def quaternion_multiply(q0, q1):
    """
    Multiplies two quaternions.

    Input
    :param q0: A 4 element array containing the first quaternion (q01, q11, q21, q31)
    :param q1: A 4 element array containing the second quaternion (q02, q12, q22, q32)

    Output
    :return: A 4 element array containing the final quaternion (q03,q13,q23,q33) in (w, x, y, z) order

    """
    # Extract the values from q0
    x0 = q0[0]
    y0 = q0[1]
    z0 = q0[2]
    w0 = q0[3]

    # Extract the values from q1
    x1 = q1[0]
    y1 = q1[1]
    z1 = q1[2]
    w1 = q1[3]

    # Compute the product of the two quaternions, term by term
    q0q1_w = w0 * w1 - x0 * x1 - y0 * y1 - z0 * z1
    q0q1_x = w0 * x1 + x0 * w1 + y0 * z1 - z0 * y1
    q0q1_y = w0 * y1 - x0 * z1 + y0 * w1 + z0 * x1
    q0q1_z = w0 * z1 + x0 * y1 - y0 * x1 + z0 * w1

    # Create a 4 element array containing the final quaternion
    final_quaternion = np.array([q0q1_w, q0q1_x, q0q1_y, q0q1_z])

    # Return a 4 element array containing the final quaternion (q02,q12,q22,q32)
    return final_quaternion

q1_inv[0] = -prev_pose.pose.orientation.x   # Negate for inverse
q1_inv[1] = -prev_pose.pose.orientation.y   # Negate for inverse
q1_inv[2] = -prev_pose.pose.orientation.z   # Negate for inverse
q1_inv[3] = prev_pose.pose.orientation.w

q2[0] = current_pose.pose.orientation.x
q2[1] = current_pose.pose.orientation.y
q2[2] = current_pose.pose.orientation.z
q2[3] = current_pose.pose.orientation.w

qr = quaternion_multiply(q2, q1_inv)
```

> **说明：** 实现四元数乘法，通过对上一位姿四元数求逆并右乘求得相对旋转 `qr`。

### 3.6 Summary

[25] In this tutorial, you learned about the fundamental concepts of a quaternion and its related mathematical operations, like inversion and rotation. You also learned about its usage examples in ROS 2 and conversion methods between two separate Quaternion classes.

> [25] 在本教程中，你学习了四元数的基本概念及其相关数学运算，如求逆和旋转。你还学习了它在 ROS 2 中的使用示例以及两个不同的 Quaternion 类之间的转换方法。

## 4. Using time (C++)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Learning-About-Tf2-And-Time-Cpp.html

[1] **Goal:** Learn how to get a transform at a specific time and wait for a transform to be available on the tf2 tree using `lookupTransform()` function.

> [1] **目标：** 学习如何使用 `lookupTransform()` 函数获取特定时刻的变换，并等待 tf2 树上的变换可用。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 4.1 Background

[4] In previous tutorials, we recreated the turtle demo by writing a [tf2 broadcaster](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Broadcaster-Cpp.html) and a [tf2 listener](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Cpp.html). We also learned how to [add a new frame to the transformation tree](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Cpp.html) and learned how tf2 keeps track of a tree of coordinate frames. This tree changes over time, and tf2 stores a time snapshot for every transform (for up to 10 seconds by default).

> [4] 在前面的教程中，我们通过编写一个 [tf2 广播器](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Broadcaster-Cpp.html)和一个 [tf2 监听器](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Cpp.html)重现了海龟演示。我们还学习了如何[向变换树添加新坐标系](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Cpp.html)，并了解了 tf2 如何跟踪坐标系树。这棵树随时间变化，且 tf2 会为每个变换存储一个时间快照（默认最多保存 10 秒）。

[5] Until now we used the `lookupTransform()` function to get access to the latest available transforms in that tf2 tree, without knowing at what time that transform was recorded. This tutorial will teach you how to get a transform at a specific time.

> [5] 到目前为止，我们使用 `lookupTransform()` 函数来获取该 tf2 树中最新可用的变换，而并不知道该变换是在什么时刻记录的。本教程将教你如何在特定时刻获取变换。

### 4.2 Tasks

#### 4.2.1 Update the listener node

[6] Let's go back to where we ended in the [adding a frame tutorial](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Cpp.html). Go to the `learning_tf2_cpp` package. Open `turtle_tf2_listener.cpp` and take a look at the `lookupTransform()` call:

> [6] 让我们回到[添加坐标系教程](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Cpp.html)结束的地方。转到 `learning_tf2_cpp` 功能包。打开 `turtle_tf2_listener.cpp` 并看一下其中的 `lookupTransform()` 调用：

```cpp
try {
    t = tf_buffer_->lookupTransform(
       toFrameRel,
       fromFrameRel,
       tf2::TimePointZero);
} catch (const tf2::TransformException & ex) {
```

> **说明：** 传入 `tf2::TimePointZero` 调用 `lookupTransform` 获取最新可用变换。

[7] You can see that we specified a time equal to 0 by calling `tf2::TimePointZero`.

> [7] 你可以看到我们通过调用 `tf2::TimePointZero` 指定了一个等于 0 的时间。

[8] Note: The `tf2` package has it's own time type `tf2::TimePoint`, which is different from `rclcpp::Time`. Many APIs in the package `tf2_ros` automatically convert between `rclcpp::Time` and `tf2::TimePoint`.

> [8] 注意：`tf2` 功能包有它自己的时间类型 `tf2::TimePoint`，这与 `rclcpp::Time` 不同。`tf2_ros` 功能包中的许多 API 会在 `rclcpp::Time` 和 `tf2::TimePoint` 之间自动转换。

[9] `rclcpp::Time(0, 0, this->get_clock()->get_clock_type())` could have been used here, but it would have been converted to `tf2::TimePointZero` anyways.

> [9] 这里本也可以使用 `rclcpp::Time(0, 0, this->get_clock()->get_clock_type())`，但无论如何它都会被转换为 `tf2::TimePointZero`。

[10] For tf2, time 0 means "the latest available" transform in the buffer. Now, change this line to get the transform at the current time, `this->get_clock()->now()`:

> [10] 对 tf2 而言，时间 0 表示缓冲区中“最新可用”的变换。现在，修改这一行以获取当前时刻 `this->get_clock()->now()` 的变换：

```cpp
rclcpp::Time now = this->get_clock()->now();
try {
    t = tf_buffer_->lookupTransform(
        toFrameRel, fromFrameRel,
        now);
} catch (const tf2::TransformException & ex) {
```

> **说明：** 改用 `this->get_clock()->now()` 作为时间参数查询当前时刻的变换。

[11] Now build the package and try to run the launch file.

> [11] 现在构建功能包并尝试运行启动文件。

```bash
$ ros2 launch learning_tf2_cpp turtle_tf2_demo_launch.xml # .py or .yaml are also acceptable
[INFO] [1629873136.345688064] [listener]: Could not transform turtle2 to turtle1: Lookup would
require extrapolation into the future.  Requested time 1629873136.345539 but the latest data
is at time 1629873136.338804, when looking up transform from frame [turtle1] to frame [turtle2]
```

> **说明：** 运行演示后触发需要向未来外推（future extrapolation）的查询异常输出。

[12] The output tells you that the frame does not exist or that the data is in the future.

> [12] 该输出告诉你坐标系不存在或者数据位于未来。

[13] To understand why is this happening we need to understand how buffers work. Firstly, each listener has a buffer where it stores all the coordinate transforms coming from the different tf2 broadcasters. Secondly, when a broadcaster sends out a transform, it takes some time before that transform gets into the buffer (usually a couple of milliseconds).

> [13] 要理解为什么会发生这种情况，我们需要理解缓冲区是如何工作的。首先，每个监听器都有一个缓冲区，用于存储来自不同 tf2 广播器的所有坐标变换。其次，当广播器发出一个变换时，该变换到达缓冲区需要一些时间（通常为几毫秒）。

[14] As a result, when you request a frame transform at time "now", you should wait a few milliseconds for that information to arrive.

> [14] 因此，当你在“now”时刻请求一个坐标系变换时，你应该等待几毫秒让该信息到达。

#### 4.2.2 Fix the listener node

[15] tf2 provides a nice tool that will wait until a transform becomes available. You use this by adding a timeout parameter to `lookupTransform()`. To fix this, edit your code as shown below (add the last timeout parameter):

> [15] tf2 提供了一个好用的机制，可以一直等待直到变换变为可用。你通过向 `lookupTransform()` 添加一个超时参数来使用它。要修复此问题，请按如下所示编辑你的代码（添加最后一个超时参数）：

```cpp
rclcpp::Time now = this->get_clock()->now();
try {
    t = tf_buffer_->lookupTransform(
        toFrameRel,
        fromFrameRel,
        now,
        50ms);
} catch (const tf2::TransformException & ex) {
```

> **说明：** 为 `lookupTransform` 增加第 4 个 `50ms` 超时参数，等待当前时刻变换到达缓冲区。

[16] The `lookupTransform()` can take four arguments, where the last one is an optional timeout. It will block for up to that duration waiting for it to timeout.

> [16] `lookupTransform()` 可以接受四个参数，其中最后一个是可选的超时时间。它将最多阻塞该时长以等待变换到达或超时。

#### 4.2.3 Check the results

[17] You can now build the package and run the launch file.

> [17] 现在你可以构建功能包并运行启动文件了。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```bash
$ ros2 launch learning_tf2_cpp turtle_tf2_demo_launch.py
```

> **说明：** 重新运行启动文件以验证加入 50 ms 超时后的坐标查询表现。

[18] You should notice that `lookupTransform()` will actually block until the transform between the two turtles becomes available (this will usually take a few milliseconds). Once the timeout has been reached (fifty milliseconds in this case), an exception will be raised only if the transform is still not available.

> [18] 你应该会注意到 `lookupTransform()` 实际上会一直阻塞，直到两只海龟之间的变换变为可用（这通常需要几毫秒）。一旦达到超时时间（本例中为五十毫秒），只有当变换仍不可用时才会抛出异常。

### 4.3 Summary

[19] In this tutorial, you learned how to acquire a transform at a specific timestamp and how to wait for a transform to be available on the tf2 tree when using the `lookupTransform()` function.

> [19] 在本教程中，你学习了如何在特定时间戳获取变换，以及在使用 `lookupTransform()` 函数时如何等待变换在 tf2 树上变为可用。

## 5. Debugging

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Debugging-Tf2-Problems.html

[1] **Goal:** Learn how to use a systematic approach for debugging tf2 related problems.

> [1] **目标：** 学习如何使用系统化的方法来调试 tf2 相关问题。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 5.1 Background

[4] This tutorial walks you through the steps to debug a typical tf2 problem. It will also use many of the tf2 debugging tools, such as `tf2_echo`, `tf2_monitor`, and `view_frames`. This tutorial assumes you have completed the [learning tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html) tutorials.

> [4] 本教程将带你逐步完成调试一个典型 tf2 问题的步骤。它还将使用许多 tf2 调试工具，例如 `tf2_echo`、`tf2_monitor` 和 `view_frames`。本教程假设你已经完成了 [学习 tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html) 系列教程。

### 5.2 Debugging example

#### 5.2.1 Setting and starting the example

[5] For this tutorial we will set up a demo application that has a number of problems. The goal of this tutorial is to apply a systematic approach to find and tackle these problems. First, let's create the source file.

> [5] 在本教程中，我们将搭建一个存在多个问题的演示应用。本教程的目标是应用系统化的方法来发现并解决这些问题。首先，让我们创建源文件。

[6] Go to the `learning_tf2_cpp` package we created in [tf2 tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html). Inside the `src` directory make a copy of the source file `turtle_tf2_listener.cpp` and rename it to `turtle_tf2_listener_debug.cpp`.

> [6] 转到我们在 [tf2 教程](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html)中创建的 `learning_tf2_cpp` 功能包。在 `src` 目录内复制一份源文件 `turtle_tf2_listener.cpp`，并将其重命名为 `turtle_tf2_listener_debug.cpp`。

[7] Open the file using your preferred text editor, and change line 65 from

> [7] 用你喜欢的文本编辑器打开该文件，并将第 65 行从

```cpp
std::string toFrameRel = "turtle2";
```

> **说明：** 展示调试示例中修改前的目标坐标系变量定义（`"turtle2"`）。

[8] to

> [8] 修改为

```cpp
std::string toFrameRel = "turtle3";
```

> **说明：** 故意将目标坐标系改成不存在的 `"turtle3"` 以构造排查故障场景。

[9] and change `lookupTransform()` call in lines 73-77 from

> [9] 并将第 73–77 行的 `lookupTransform()` 调用从

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    tf2::TimePointZero);
} catch (const tf2::TransformException & ex) {
```

> **说明：** 展示修改前使用 `tf2::TimePointZero` 查询最新可用变换的代码段。

[10] to

> [10] 修改为

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    this->now());
} catch (const tf2::TransformException & ex) {
```

> **说明：** 故意改用不带超时的 `this->now()` 请求变换以构造时间戳报错。

[11] And save changes to the file. In order to run this demo, we need to create a launch file `start_tf2_debug_demo_launch` with extension `.py`, `.xml`, or `.yaml` in the `launch` subdirectory of package `learning_tf2_cpp`:

> [11] 并保存对文件的更改。为了运行这个演示，我们需要在 `learning_tf2_cpp` 功能包的 `launch` 子目录中创建一个名为 `start_tf2_debug_demo_launch`（扩展名为 `.py`、`.xml` 或 `.yaml`）的启动文件：

> 〔原文此处有 Python / XML / YAML 标签页，本材料只保留 Python 版〕

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'target_frame', default_value='turtle1',
            description='Target frame name.'
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            output='screen'
        ),
        Node(
            package='learning_tf2_cpp',
            executable='turtle_tf2_broadcaster',
            name='broadcaster1',
            parameters=[
                {'turtlename': 'turtle1'}
            ]
        ),
        Node(
            package='learning_tf2_cpp',
            executable='turtle_tf2_broadcaster',
            name='broadcaster2',
            parameters=[
                {'turtlename': 'turtle2'}
            ]
        ),
        Node(
            package='learning_tf2_cpp',
            executable='turtle_tf2_listener_debug',
            name='listener_debug',
            parameters=[
                {'target_frame': LaunchConfiguration('target_frame')}
            ]
        ),
    ])
```

> **说明：** 编写调试演示启动文件，启动 `turtlesim`、两个广播器和带故障的监听器节点。

[12] Don't forget to add the `turtle_tf2_listener_debug` executable to the `CMakeLists.txt` and build the package.

> [12] 别忘了将 `turtle_tf2_listener_debug` 可执行文件添加到 `CMakeLists.txt` 中并构建该功能包。

[13] Now let's run it to see what happens:

> [13] 现在让我们运行它，看看会发生什么：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```bash
$ ros2 launch learning_tf2_cpp start_tf2_debug_demo_launch.py
```

> **说明：** 启动带有已知故障的 TF2 调试演示。

[14] You will now see that the turtlesim came up. At the same time, if you run the `turtle_teleop_key` in another terminal window, you can use the arrow keys to drive the `turtle1` around.

> [14] 你现在会看到 turtlesim 已经启动。同时，如果你在另一个终端窗口中运行 `turtle_teleop_key`，你可以使用方向键驾驶 `turtle1` 四处移动。

```bash
$ ros2 run turtlesim turtle_teleop_key
[turtle_tf2_listener_debug-4] [INFO] [1630223454.942322623] [listener_debug]: Could not
transform turtle3 to turtle1: "turtle3" passed to lookupTransform argument target_frame
does not exist
```

> **说明：** 启动遥控节点时，调试监听器输出 `target_frame` `"turtle3"` 不存在的报错。

[15] You will also notice that there is a second turtle in the lower, left corner. If the demo would be working correctly, this second turtle should be following the turtle you can command with the arrow keys. However, it is not the case because we have to solve some problems first.

> [15] 你还会注意到在左下角有第二只海龟。如果演示工作正常，这只第二只海龟应该跟随着你能用方向键控制的那只海龟。然而情况并非如此，因为我们必须先解决一些问题。

#### 5.2.2 Finding the tf2 request

[16] Firstly, we need to find out what exactly we are asking tf2 to do. Therefore, we go into the part of the code that is using tf2. Open the `src/turtle_tf2_listener_debug.cpp` file, and take a look at line 65:

> [16] 首先，我们需要弄清楚我们到底在请求 tf2 做什么。因此，我们查看使用 tf2 的那部分代码。打开 `src/turtle_tf2_listener_debug.cpp` 文件，看一看第 65 行：

```cpp
std::string toFrameRel = "turtle3";
```

> **说明：** 检查目标坐标系变量定义，发现代码中请求的是 `"turtle3"`。

[17] and lines 73-77:

> [17] 以及第 73–77 行：

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    this->now());
} catch (const tf2::TransformException & ex) {
```

> **说明：** 检查 `lookupTransform` 调用参数，确认请求时刻为 `this->now()`。

[18] Here we do the actual request to tf2. The three arguments tell us directly what we are asking tf2: transform from frame `turtle3` to frame `turtle1` at time `now`.

> [18] 在这里我们发出了对 tf2 的实际请求。这三个参数直接告诉了我们正在向 tf2 请求什么：在 `now` 时刻从坐标系 `turtle3` 到坐标系 `turtle1` 的变换。

[19] Now, let's take a look at why this request to tf2 is failing.

> [19] 现在，让我们看一看为什么这个向 tf2 发出的请求会失败。

#### 5.2.3 Checking the frames

[20] Firstly, to find out if tf2 knows about our transform between `turtle3` and `turtle1`, we will use `tf2_echo` tool.

> [20] 首先，为了查明 tf2 是否知道 `turtle3` 和 `turtle1` 之间的变换，我们将使用 `tf2_echo` 工具。

```bash
$ ros2 run tf2_ros tf2_echo turtle3 turtle1
[INFO] [1630223557.477636052] [tf2_echo]: Waiting for transform turtle3 ->  turtle1:
Invalid frame ID "turtle3" passed to canTransform argument target_frame - frame does
not exist
```

> **说明：** 用 `tf2_echo` 检测 `turtle3` 到 `turtle1`，输出确认 `turtle3` 坐标系不存在。

[21] The output tells us that frame `turtle3` does not exist.

> [21] 该输出告诉我们坐标系 `turtle3` 不存在。

[22] Then what frames do exist? If you like to get a graphical representation of this, use `view_frames` tool.

> [22] 那么到底存在哪些坐标系呢？如果你想获得它们的图形化表示，请使用 `view_frames` 工具。

```bash
$ ros2 run tf2_tools view_frames
```

> **说明：** 运行 `view_frames` 采集当前系统广播的所有坐标系并导出树形图。

[23] Open the generated `frames.pdf` file to see the following output:

> [23] 打开生成的 `frames.pdf` 文件以查看如下输出：

> 〔原文此处有图：images/turtlesim_frames.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_frames.png）〕

[24] So obviously the problem is that we are requesting transform from frame `turtle3`, which does not exist. To fix this bug, just replace `turtle3` with `turtle2` in line 65.

> [24] 因此很明显，问题在于我们正在请求来自坐标系 `turtle3` 的变换，而它并不存在。要修复这个错误，只需在第 65 行中将 `turtle3` 替换为 `turtle2`。

[25] And now stop the running demo, build it, and run it again:

> [25] 现在停止正在运行的演示，构建它，然后再次运行：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```bash
$ ros2 launch learning_tf2_cpp start_tf2_debug_demo_launch.py
[turtle_tf2_listener_debug-4] [INFO] [1630223704.617382464] [listener_debug]: Could not
transform turtle2 to turtle1: Lookup would require extrapolation into the future. Requested
time 1630223704.617054 but the latest data is at time 1630223704.616726, when looking up
transform from frame [turtle1] to frame [turtle2]
```

> **说明：** 修正坐标系名后重启演示，暴露出请求时刻略超前于最新数据的外推错误。

[26] And right away we run into the next problem.

> [26] 紧接着我们又遇到了下一个问题。

#### 5.2.4 Checking the timestamp

[27] Now that we solved the frame name problem, it is time to look at the timestamps. Remember, we are trying to get the transform between `turtle2` and `turtle1` at the current time (i.e., `now`). To get statistics on the timing, call `tf2_monitor` with corresponding frames.

> [27] 既然我们已经解决了坐标系名称的问题，现在是时候查看时间戳了。记住，我们正试图在当前时间（即 `now`）获取 `turtle2` 和 `turtle1` 之间的变换。为了获取定时的统计信息，请使用相应的坐标系调用 `tf2_monitor`。

```bash
$ ros2 run tf2_ros tf2_monitor turtle2 turtle1
RESULTS: for turtle2 to turtle1
Chain is: turtle1
Net delay     avg = 0.00287347: max = 0.0167241

Frames:
Frame: turtle1, published by <no authority available>, Average Delay: 0.000295833, Max Delay: 0.000755072

All Broadcasters:
Node: <no authority available> 125.246 Hz, Average Delay: 0.000290237 Max Delay: 0.000786781
```

> **说明：** 运行 `tf2_monitor` 统计变换链延迟与广播频率，测得平均净延迟约 3 毫秒。

[28] The key part here is the delay for the chain from `turtle2` to `turtle1`. The output shows there is an average delay of about 3 milliseconds. This means that tf2 can only transform between the turtles after 3 milliseconds are passed.

> [28] 这里的关键部分是从 `turtle2` 到 `turtle1` 这条链的延迟。输出显示存在约 3 毫秒的平均延迟。这意味着 tf2 只能在经过 3 毫秒之后才能在两只海龟之间进行变换。

[29] So, if we would be asking tf2 for the transformation between the turtles 3 milliseconds ago instead of `now`, tf2 would be able to give us an answer sometimes. Let's test this quickly by changing lines 73-77 to:

> [29] 因此，如果我们向 tf2 请求两只海龟在 3 毫秒前而不是 `now` 时刻的变换，tf2 有时就能给我们答案。让我们通过将第 73–77 行修改为以下内容来快速测试这一点：

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    this->now() - rclcpp::Duration::from_seconds(0.1));
} catch (const tf2::TransformException & ex) {
```

> **说明：** 临时将查询时间戳回退 100 毫秒以验证传输延迟是导致外推报错的原因。

[30] In the new code we are asking for the transform between the turtles 100 milliseconds ago. It is usual to use a longer periods, just to make sure that the transform will arrive. Stop the demo, build and run:

> [30] 在新代码中，我们请求的是两只海龟在 100 毫秒前的变换。通常会使用更长的时间段，以确保变换一定能够到达。停止演示，构建并运行：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```bash
$ ros2 launch learning_tf2_cpp start_tf2_debug_demo_launch.py
```

> **说明：** 重新运行调试演示，验证回退查询时间后海龟跟随恢复正常。

[31] And you should finally see the turtle move!

> [31] 然后你终于应该能看到海龟动起来了！

> 〔原文此处有图：images/turtlesim_follow1.png（链接：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/images/turtlesim_follow1.png）〕

[32] That last fix we made is not really what you want to do, it was just to make sure that was our problem. The real fix would look like this:

> [32] 我们刚才做的那个修复其实并不是你真正想用的做法，它只是为了确认问题出在那里。真正的修复方式应该如下所示：

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    tf2::TimePointZero);
} catch (const tf2::TransformException & ex) {
```

> **说明：** 使用 `tf2::TimePointZero` 请求缓冲区中最新可用的变换作为正式修复方式之一。

[33] Or like this:

> [33] 或者像这样：

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    tf2::TimePoint());
} catch (const tf2::TransformException & ex) {
```

> **说明：** 使用默认构造的 `tf2::TimePoint()`（等价于零时刻）获取最新可用变换。

[34] You can learn more about timeouts in the [Using time](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Learning-About-Tf2-And-Time-Cpp.html) tutorial, and use them as below:

> [34] 你可以在[使用时间](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Learning-About-Tf2-And-Time-Cpp.html)教程中了解更多关于超时的内容，并按如下方式使用它们：

```cpp
try {
  t = tf_buffer_->lookupTransform(
    toFrameRel, fromFrameRel,
    this->now(),
    rclcpp::Duration::from_seconds(0.05));
} catch (const tf2::TransformException & ex) {
```

> **说明：** 在请求 `this->now()` 时传入 0.05 秒超时参数，等待最新变换进入缓冲区。

### 5.3 Summary

[35] In this tutorial you learned how to use a systematic approach for debugging tf2 related problems. You also learned how to use tf2 debugging tools, such as `tf2_echo`, `tf2_monitor`, and `view_frames` to help you debug those tf2 problems.

> [35] 在本教程中，你学习了如何使用系统化的方法来调试 tf2 相关问题。你还学习了如何使用 `tf2_echo`、`tf2_monitor` 和 `view_frames` 等 tf2 调试工具来帮助你调试这些 tf2 问题。
