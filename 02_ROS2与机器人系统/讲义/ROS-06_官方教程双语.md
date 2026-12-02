# ROS-06 官方教程双语对照（ROS 2 Jazzy）

三篇官方资料按块对照：英文原文 → 中文译文 → 代码说明（第 2 篇为 `.msg` 接口定义原文，照抄不译）。`[n]` 是块号，**每篇从 1 重新开始**，与同目录 `ROS-06_英文骨架.md` 一一对应。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块的一句话解释，不是原文。
- 教程里的 `{DISTRO}` 是占位符，实际运行时换成 `jazzy`。
- 第 2 篇（接口定义）保留 `.msg` 原文，字段名、类型、注释与空行均未修改，不产生译文块。
- 章节标题保留英文，方便回原文网站定位。

## 1. Clock and Time (design article)

> 原文：https://design.ros2.org/articles/clock_and_time.html


### 1.1 Background

[1] Many robotics algorithms inherently rely on timing as well as synchronization. To this end we require that nodes running in the ROS network have a synchronized system clock such that they can accurately report timestamps for events.

> [1] 许多机器人算法本质上依赖于定时以及同步。为此，我们要求在 ROS 网络中运行的节点具有同步的系统时钟，以便它们能够准确地报告事件的时间戳。

[2] There are however several use cases where being able to control the progress of the system is important.

> [2] 然而，在若干用例中，能够控制系统的时间推进进度是很重要的。


#### 1.1.1 Real Time vs real-time computing

[3] In this article the term ‘real time’ is used to express the true rate of progression of time. This is not connected to ‘real-time’ computing with deterministic deadlines.

> [3] 在本文中，术语“real time”（真实时间）用于表示时间推进的真实速率。这与具有确定性截止时间的“real-time”（实时）计算无关。


### 1.2 Use cases requiring time abstraction

[4] When playing back logged data it is often very valuable to support accelerated, slowed, or stepped control over the progress of time. This control can allow you to get to a specific time and pause the system so that you can debug it in depth. It is possible to do this with a log of the sensor data, however if the sensor data is out of synchronization with the rest of the system it will break many algorithms.

> [4] 在回放记录的数据时，支持对时间推进的加速、减速或步进控制往往非常有价值。这种控制可以让你到达特定时刻并暂停系统，从而对其进行深入调试。对于传感器数据日志来说可以这样做，但如果传感器数据与系统其余部分不同步，就会破坏许多算法。

[5] Another important use case for using an abstracted time source is when you are running logged data against a simulated robot instead of a real robot. Depending on the simulation characteristics, the simulator may be able to run much faster than real time or it may need to run much slower. Running faster than real time can be valuable for high level testing as well allowing for repeated system tests. Slower than real time simulation is necessary for complicated systems where accuracy is more important than speed. Often the simulation is the limiting factor for the system and as such the simulator can be a time source for faster or slower playback. Additionally if the simulation is paused the system can also pause using the same mechanism.

> [5] 使用抽象时间源的另一个重要用例，是将记录的数据运行在仿真机器人而不是真实机器人上。根据仿真的特性，仿真器可能能够以远快于真实时间的速度运行，也可能需要运行得慢得多。比真实时间更快的运行对于高层测试以及允许重复的系统测试很有价值。对于精度比速度更重要的复杂系统，比真实时间更慢的仿真是必要的。通常仿真器是系统的限制因素，因此仿真器可以作为更快或更慢回放的时间源。此外，如果仿真暂停，系统也可以使用同一机制暂停。


### 1.3 Approach

[6] To provide a simplified time interface we will provide a ROS time and duration datatype. To query for the latest time a ROS Clock interface will be provided. A TimeSource can manage one or more Clock instances.

> [6] 为了提供简化的时间接口，我们将提供 ROS 时间（time）和时长（duration）数据类型。为了查询最新时间，将提供 ROS 时钟（Clock）接口。一个 TimeSource 可以管理一个或多个 Clock 实例。


### 1.4 Clock


#### 1.4.1 Challenges in using abstracted time

[7] There are many algorithms for synchronization and they can typically achieve accuracies which are better than the latency of the network communications between devices on the network. However, these algorithms take advantage of assumptions about the constant and continuous nature of time.

> [7] 有许多用于同步的算法，它们通常能达到优于网络中设备间通信延迟的精度。然而，这些算法利用了关于时间恒定且连续性质的假设。

[8] An important aspect of using an abstracted time is to be able to manipulate time. In some cases, speeding up, slowing down, or pausing time entirely is important for debugging.

> [8] 使用抽象时间的一个重要方面是能够操纵时间。在某些情况下，加速、减速或完全暂停时间对于调试是很重要的。

[9] The ability to support pausing time requires that we not assume that the time values are always increasing.

> [9] 支持暂停时间的能力要求我们不能假设时间值总是递增的。

[10] When communicating the changes in time propagation, the latencies in the communication network becomes a challenge. Any change in the time abstraction must be communicated to the other nodes in the graph, but will be subject to normal network communication latency. This inaccuracy is proportional to the latency of communications and also proportional to the increase in the rate at which simulated time advances compared to real time (the “real time factor”). If very accurate timestamping is required when using the time abstraction, it can be achieved by slowing down the real time factor such that the communication latency is comparatively small.

> [10] 在传递时间推进的变化时，通信网络中的延迟会成为一个挑战。时间抽象中的任何变化都必须传递给图中的其他节点，但会受到正常网络通信延迟的影响。这种不精确性正比于通信延迟，也正比于仿真时间相对于真实时间推进速率的倍率（即“实时因子”）。如果在使用时间抽象时需要非常精确的时间戳标记，可以通过降低实时因子来实现，使通信延迟相对较小。

[11] The final challenge is that the time abstraction must be able to jump backwards in time, a feature that is useful for log file playback. This behavior is similar to a system clock after a negative date change, and requires developers using the time abstraction to make sure their algorithm can deal with the discontinuity. Appropriate APIs must be provided for to the developer API to enable notifications of jumps in time, both forward and backwards.

> [11] 最后一个挑战是时间抽象必须能够向过去跳变（时间倒退），这一特性对日志文件回放很有用。这种行为类似于系统时钟在日期向负方向修改后的情况，要求使用时间抽象的开发者确保其算法能够处理这种不连续性。必须向开发者 API 提供适当的接口，以启用向前和向后时间跳变的通知。


#### 1.4.2 Time Abstractions

[12] There will be at least three versions of these abstractions with the following types, SystemTime, SteadyTime and ROSTime. These choices are designed to parallel the std::chrono system_clock and steady_clock. It is expected that the default choice of time will be to use the ROSTime source, however the parallel implementations supporting steady_clock and system_clock will be maintained for use cases where the alternate time source is required.

> [12] 这些抽象至少会有三个版本，具有以下类型：SystemTime、SteadyTime 和 ROSTime。这些选择旨在与 std::chrono 的 system_clock 和 steady_clock 相对应。预计默认的时间选择将是使用 ROSTime 源，不过对于需要替代时间源的用例，仍会维护支持 steady_clock 和 system_clock 的并行实现。

[13] For convenience in these cases we will also provide the same API as above, but use the name SystemTime.

> [13] 为了在这些情况下提供便利，我们还将提供与上述相同的 API，但使用名称 SystemTime。

[14] SystemTime will be directly tied to the system clock.

> [14] SystemTime 将直接绑定到系统时钟。

[15] The ROSTime will report the same as SystemTime when a ROS Time Source is not active. When the ROS time source is active ROSTime will return the latest value reported by the Time Source. ROSTime is considered active when the parameter use_sim_time is set on the node.

> [15] 当 ROS 时间源未激活时，ROSTime 将报告与 SystemTime 相同的值。当 ROS 时间源激活时，ROSTime 将返回由时间源报告的最新值。当节点上设置了使用仿真时间（use_sim_time）参数时，ROSTime 被视为处于激活状态。

[16] Example use cases for this include hardware drivers which are interacting with peripherals with hardware timeouts.

> [16] 这方面的示例用例包括与具有硬件超时的外设交互的硬件驱动。

[17] In nodes which require the use of SteadyTime or SystemTime for interacting with hardware or other peripherals it is expected that they do a best effort to isolate any SystemTime or SteadyTime information inside their implementation and translate external interfaces to use the ROS time abstraction when communicating over the ROS network.

> [17] 在需要使用 SteadyTime 或 SystemTime 与硬件或其他外设交互的节点中，期望它们尽最大努力将任何 SystemTime 或 SteadyTime 信息隔离在其实现内部，并在通过 ROS 网络通信时将外部接口转换为使用 ROS 时间抽象。


#### 1.4.3 ROS Time Source

[18] To implement the time abstraction the following approach will be used.

> [18] 为实现时间抽象，将采用以下方法。

[19] The time abstraction can be published by one source on the /clock topic. The topic will contain the most up to date time for the ROS system. If a publisher exists for the topic, it will override the system time when using the ROS time abstraction. If /clock is being published, calls to the ROS time abstraction will return the latest time received from the /clock topic. If time has not been set it will return zero if nothing has been received. A time value of zero should be considered an error meaning that time is uninitialized.

> [19] 时间抽象可以由一个时间源在 /clock 话题上发布。该话题将包含 ROS 系统的最新时间。如果该话题存在发布者，在使用 ROS 时间抽象时它将覆盖系统时间。如果 /clock 正在被发布，对 ROS 时间抽象的调用将返回从 /clock 话题收到的最新时间。如果时间尚未设置且未收到任何消息，它将返回零。零时间值应被视为表示时间未初始化的错误。

[20] If the time on the clock jumps backwards, a callback handler will be invoked and be required to complete before any calls to the ROS time abstraction report the new time. Calls that come in before that must block. The developer has the opportunity to register callbacks with the handler to clear any state from their system if necessary before time will be in the past.

> [20] 如果时钟上的时间向后跳变，将调用一个回调处理器，并要求在任何对 ROS 时间抽象的调用报告新时间之前完成该处理器。在此之前到达的调用必须阻塞。开发者有机会向该处理器注册回调，以便在时间倒退到过去之前根据需要清除系统中的任何状态。

[21] The frequency of publishing the /clock as well as the granularity are not specified as they are application specific.

> [21] /clock 的发布频率以及粒度并未作规定，因为它们取决于具体应用。

[22] There are more advanced techniques which could be included to attempt to estimate the propagation properties and extrapolate between time ticks. However all of these techniques will require making assumptions about the future behavior of the time abstraction. And in the case that playback or simulation is instantaneously paused, it will break any of these assumptions. There are techniques which would allow potential interpolation, however to make these possible it would require providing guarantees about the continuity of time into the future. For more accuracy the progress of time can be slowed, or the frequency of publishing can be increased. Tuning the parameters for the /clock topic lets you trade off time for computational effort and/or bandwidth.

> [22] 可以包含更高级的技术来尝试估计时间推进属性并在时间滴答之间进行外推。然而，所有这些技术都需要对时间抽象的未来行为作出假设。在回放或仿真被瞬间暂停的情况下，这会打破上述任何假设。也存在可以实现潜在插值的技术，但要使其成为可能，就需要对时间在未来的连续性提供保证。为了获得更高精度，可以放慢时间推进速度，或者提高发布频率。调节 /clock 话题的参数可以让你在时间精度与计算开销和/或带宽之间进行权衡。

[23] It is possible that the user may have access to an out of band time source which can provide better performance than the default source the /clock topic. It might be possible that for their use case a more advanced algorithm would be needed to propagate the simulated time with adequate precision or latency with restricted bandwidth or connectivity. The user will be able to switch out the time source for the instance of their Time object as well as have the ability to override the default for the process.

> [23] 用户可能会使用带外时间源，它能够提供比默认源 /clock 话题更好的性能。对于他们的用例而言，在带宽或连接受限的情况下，可能需要更先进的算法以足够的精度或延迟来传播仿真时间。用户将能够为其 Time 对象实例替换时间源，并且能够覆盖进程的默认时间源。

[24] It is possible to use an external time source such as GPS as a ROSTime source, but it is recommended to integrate a time source like that using standard NTP integrations with the system clock since that is already an established mechanism and will not need to deal with more complicated changes such as time jumps.

> [24] 可以使用诸如 GPS 等外部时间源作为 ROSTime 源，但建议通过标准的 NTP 集成方式将此类时间源与系统时钟集成，因为这已经是成熟机制，而且不需要处理诸如时间跳变之类更复杂的变化。

[25] For the current implementation a TimeSource API will be defined such that it can be overridden in code. If in the future a common implementation is found that would be generally useful it could be extended to optionally dynamically select the alternative TimeSource via a parameter similar to enabling the simulated time.

> [25] 对于当前实现，将定义一个 TimeSource API，使其可以在代码中被覆盖。如果未来发现某个普遍有用的通用实现，它可以被扩展为通过类似启用仿真时间的参数来可选地动态选择替代的 TimeSource。


### 1.5 Implementation

[26] The SystemTime, SteadyTime, and ROSTime API’s will be provided by each client library in an idiomatic way, but they may share a common implementation, e.g. provided by rcl. However, if a client library chooses to not use the shared implementation then it must implement the functionality itself.

> [26] SystemTime、SteadyTime 和 ROSTime API 将由各个客户端库以符合自身习惯的方式提供，但它们可以共享一个公共实现，例如由 rcl 提供。然而，如果某个客户端库选择不使用共享实现，那么它必须自行实现该功能。

[27] SteadyTime will be typed differently than the interchangable SystemTime and ROSTime. This is because SystemTime and ROSTime have a common base class with runtime checks that they are valid to compare against each other. However SteadyTime is never comparable to SystemTime or ROSTime so it would actually have a separate implementation of the same API. Thus you could get protection from misusing them at compile time (in compiled languages) instead of only catching it at runtime.

> [27] SteadyTime 的类型将不同于可互换的 SystemTime 和 ROSTime。这是因为 SystemTime 和 ROSTime 具有一个公共基类，并在运行时检查它们相互比较是否有效。然而 SteadyTime 永远不能与 SystemTime 或 ROSTime 比较，因此它实际上将拥有同一 API 的独立实现。这样你就可以在编译时（在编译型语言中）获得防止误用的保护，而不是仅在运行时才捕获错误。


#### 1.5.1 Public API

[28] The implementation from client library will provide Time, Duration, and Rate datatypes, for all three time source abstractions.

> [28] 客户端库的实现将为全部三种时间源抽象提供 Time、Duration 和 Rate 数据类型。

[29] The Clock will support a sleep_for function as well as a sleep_until method using a Duration or Time argument respectively. The implementation will also provide a Timer object which will provide periodic callback functionality for all the abstractions.

> [29] Clock 将支持分别使用 Duration 或 Time 参数的 sleep_for 函数以及 sleep_until 方法。该实现还将提供一个 Timer 对象，为所有抽象提供周期性回调功能。

[30] It will also support registering callbacks for before and after a time jump. The first callback will be to allow proper preparations for a time jump. The latter will allow code to respond to the change in time and include the new time specifically as well as a quantification of the jump.

> [30] 它还将支持为时间跳变之前和之后注册回调。第一个回调将用于为时间跳变做好适当准备。后者将允许代码响应时间变化，并具体包含新的时间以及跳变的量化值。

[31] Any API which is blocking will allow a set of flags to indicate the appropriate behavior in case of time jump. This will allow the user to choose to error immediately on a time jump or choose to ignore. When registering a callback for jumps a filter for the minimum backwards or forwards distance will be possible and well as whether a clock change is to be included.

> [31] 任何阻塞型 API 都将允许一组标志，用于在发生时间跳变时指示适当的行为。这将允许用户选择在发生时间跳变时立即报错，或选择忽略。在为跳变注册回调时，还可以设置最小向后或向前跳变距离的过滤器，以及是否包含时钟变更。


#### 1.5.2 RCL implementation

[32] In rcl there will be datatypes and methods to implement each of the three time abstractions for each of the core datatypes. However at the rcl level the implementation will be incomplete as it will not have a threading model and will rely on the higher level implementation to provide any threading functionality which is required by sleep methods. It also will require appropriate threading to support the reception of TimeSource data.

> [32] 在 rcl 中，将有用于为每个核心数据类型实现这三种时间抽象的数据类型和方法。然而在 rcl 层面上该实现是不完整的，因为它没有线程模型，并且将依赖更高层的实现来提供 sleep 方法所需的任何线程功能。它还需要适当的线程支持来接收 TimeSource 数据。

[33] It will provide implementations parallel to the public datastructures and storage which the client library can depend upon and to which it can delegate. The underlying datatypes will also provide ways to register notifications, however it is the responsibility of the client library implementation to collect and dispatch user callbacks.

> [33] 它将提供与公共数据结构和存储平行的实现，客户端库可以依赖并委托给这些实现。底层数据类型还将提供注册通知的方式，但收集和分发用户回调是客户端库实现的责任。

[34] TODO: Enumerate the rcl datastructures and methods here.

> [34] TODO：在此处列举 rcl 数据结构和方法。


### 1.6 References

[35] The default time source is modeled on the ROS Clock and ROS Time system used in ROS 1.0. For more information on the implementation in ROS 1.0 see:

> [35] 默认时间源是以 ROS 1.0 中使用的 ROS 时钟和 ROS 时间系统为蓝本建模的。有关 ROS 1.0 中实现的更多信息，请参阅：

[36] [ROS Clock Documentation](http://wiki.ros.org/Clock)

> [36] [ROS 时钟文档](http://wiki.ros.org/Clock)

[37] [rospy Time Documentation](http://wiki.ros.org/rospy/Overview/Time)

> [37] [rospy 时间文档](http://wiki.ros.org/rospy/Overview/Time)

[38] [roscpp Time Documentation](http://wiki.ros.org/roscpp/Overview/Time)

> [38] [roscpp 时间文档](http://wiki.ros.org/roscpp/Overview/Time)

## 2. 接口定义（照抄不译）

> 以下为 `.msg` 原文，照抄不译（字段名、类型、注释与空行均保持原样；这一节不产生译文块）。

### 2.1 sensor_msgs/msg/JointState.msg

```text
# This is a message that holds data to describe the state of a set of torque controlled joints.
#
# The state of each joint (revolute or prismatic) is defined by:
#  * the position of the joint (rad or m),
#  * the velocity of the joint (rad/s or m/s) and
#  * the effort that is applied in the joint (Nm or N).
#
# Each joint is uniquely identified by its name
# The header specifies the time at which the joint states were recorded. All the joint states
# in one message have to be recorded at the same time.
#
# This message consists of a multiple arrays, one for each part of the joint state.
# The goal is to make each of the fields optional. When e.g. your joints have no
# effort associated with them, you can leave the effort array empty.
#
# All arrays in this message should have the same size, or be empty.
# This is the only way to uniquely associate the joint name with the correct
# states.

std_msgs/Header header

string[] name
float64[] position
float64[] velocity
float64[] effort
```

### 2.2 std_msgs/msg/Header.msg

```text
# Standard metadata for higher-level stamped data types.
# This is generally used to communicate timestamped data
# in a particular coordinate frame.

# Two-integer timestamp that is expressed as seconds and nanoseconds.
builtin_interfaces/Time stamp

# Transform frame with which this data is associated.
string frame_id
```

### 2.3 builtin_interfaces/msg/Time.msg

```text
# This message communicates ROS Time defined here:
# https://design.ros2.org/articles/clock_and_time.html

# The seconds component, valid over all int32 values.
int32 sec

# The nanoseconds component, valid in the range [0, 1e9), to be added to the seconds component. 
# e.g.
# The time -1.7 seconds is represented as {sec: -2, nanosec: 3e8}
# The time 1.7 seconds is represented as {sec: 1, nanosec: 7e8}
uint32 nanosec
```

### 2.4 sensor_msgs/msg/Image.msg

```text
# This message contains an uncompressed image
# (0, 0) is at top-left corner of image

std_msgs/Header header # Header timestamp should be acquisition time of image
                             # Header frame_id should be optical frame of camera
                             # origin of frame should be optical center of cameara
                             # +x should point to the right in the image
                             # +y should point down in the image
                             # +z should point into to plane of the image
                             # If the frame_id here and the frame_id of the CameraInfo
                             # message associated with the image conflict
                             # the behavior is undefined

uint32 height                # image height, that is, number of rows
uint32 width                 # image width, that is, number of columns

# The legal values for encoding are in file include/sensor_msgs/image_encodings.hpp
# If you want to standardize a new string format, join
# ros-users@lists.ros.org and send an email proposing a new encoding.

string encoding       # Encoding of pixels -- channel meaning, ordering, size
                      # taken from the list of strings in include/sensor_msgs/image_encodings.hpp

uint8 is_bigendian    # is this data bigendian?
uint32 step           # Full row length in bytes
uint8[] data          # actual matrix data, size is (step * rows)
```

## 3. Writing a listener (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.html

### 3.1 Background

[1] In previous tutorials we created a tf2 broadcaster to publish the pose of a turtle to tf2.

> [1] 在之前的教程中，我们创建了一个 tf2 广播器，将海龟的位姿发布到 tf2。

[2] In this tutorial we'll create a tf2 listener to start using tf2.

> [2] 在本教程中，我们将创建一个 tf2 监听器来开始使用 tf2。

### 3.2 Prerequisites

[3] This tutorial assumes you have completed the tf2 static broadcaster tutorial (Python) and tf2 broadcaster tutorial (Python). In the previous tutorial, we created a `learning_tf2_py` package, which is where we will continue working from.

> [3] 本教程假设你已经完成了 tf2 静态广播器教程（Python）和 tf2 广播器教程（Python）。在上一篇教程中，我们创建了一个 `learning_tf2_py` 包，我们将从那里继续开展工作。

### 3.3 Tasks

#### 3.3.1 Write the listener node

[4] Let's first create the source files. Go to the `learning_tf2_py` package we created in the previous tutorial. Inside the `src/learning_tf2_py/learning_tf2_py` directory download the example listener code by entering the following command:

> [4] 让我们先创建源文件。转到我们在上一篇教程中创建的 `learning_tf2_py` 包。在 `src/learning_tf2_py/learning_tf2_py` 目录内，输入以下命令下载示例监听器代码：

```console
$ wget https://raw.githubusercontent.com/ros/geometry_tutorials/{DISTRO}/turtle_tf2_py/turtle_tf2_py/turtle_tf2_listener.py
```

> **说明：** 使用 `wget` 下载对应发行版的 `turtle_tf2_listener.py` 示例代码（`{DISTRO}` 换为 `jazzy`）。

[5] Now open the file called `turtle_tf2_listener.py` using your preferred text editor.

> [5] 现在使用你喜欢的文本编辑器打开名为 `turtle_tf2_listener.py` 的文件。

```python
# Copyright 2021 Open Source Robotics Foundation, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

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
                request.x = 4.0
                request.y = 2.0
                request.theta = 0.0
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

#### 3.3.2 Examine the code

[6] To understand how the service behind spawning turtle works, please refer to the "writing a simple service and client (Python)" tutorial.

> [6] 要理解生成海龟背后的服务如何工作，请参阅“编写简单的服务端和客户端（Python）”教程。

[7] Now, let's take a look at the code that is relevant to get access to frame transformations. The `tf2_ros` package provides an implementation of a `TransformListener` to help make the task of receiving transforms easier.

> [7] 现在，让我们来看一下与获取坐标系变换相关的代码。`tf2_ros` 包提供了 `TransformListener` 的实现，以帮助简化接收变换的任务。

```python
from tf2_ros.transform_listener import TransformListener
```

> **说明：** 从 `tf2_ros.transform_listener` 模块导入 `TransformListener` 类。

[8] Here, we create a `TransformListener` object. Once the listener is created, it starts receiving tf2 transformations over the wire, and buffers them for up to 10 seconds.

> [8] 在这里，我们创建一个 `TransformListener` 对象。监听器一旦创建，就会开始通过网络接收 tf2 变换，并将它们缓冲最多 10 秒。

```python
self.tf_listener = TransformListener(self.tf_buffer, self)
```

> **说明：** 实例化 `TransformListener`，将收到的 tf2 变换自动存入 `self.tf_buffer`。

[9] Finally, we query the listener for a specific transformation. We call `lookup_transform` method with following arguments:

> [9] 最后，我们向监听器查询一个特定的变换。我们按以下参数调用 `lookup_transform` 方法：

[10] * Target frame

> [10] * 目标坐标系

[11] * Source frame

> [11] * 源坐标系

[12] * The time at which we want to transform

> [12] * 我们想要进行变换的时刻

[13] Providing `rclpy.time.Time()` will just get us the latest available transform. All this is wrapped in a try-except block to handle possible exceptions.

> [13] 传入 `rclpy.time.Time()` 将直接为我们获取最新的可用变换。所有这些都包裹在一个 try-except 块中，以处理可能出现的异常。

```python
t = self.tf_buffer.lookup_transform(
    to_frame_rel,
    from_frame_rel,
    rclpy.time.Time())
```

> **说明：** 查询从源坐标系到目标坐标系的最新可用变换并返回结果。

#### 3.3.3 Add an entry point

[14] To allow the `ros2 run` command to run your node, you must add the entry point to `setup.py` (located in the `src/learning_tf2_py` directory). Add the following line between the `'console_scripts':` brackets:

> [14] 为了让 `ros2 run` 命令能够运行你的节点，你必须在 `setup.py`（位于 `src/learning_tf2_py` 目录中）中添加入口点。在 `'console_scripts':` 的括号之间添加以下行：

```python
'turtle_tf2_listener = learning_tf2_py.turtle_tf2_listener:main',
```

> **说明：** 在 `setup.py` 中注册 `turtle_tf2_listener` 节点可执行入口点。

#### 3.3.4 Update the launch file

[15] Open the launch file called `turtle_tf2_demo_launch` with extension `.py`, `.xml`, or `.yaml` in the `src/learning_tf2_py/launch` directory with your text editor, add two new nodes to the launch description, add a launch argument, and add the imports. The resulting file should look like:

> [15] 用你的文本编辑器打开位于 `src/learning_tf2_py/launch` 目录中名为 `turtle_tf2_demo_launch`（扩展名为 `.py`、`.xml` 或 `.yaml`）的启动文件，向启动描述中添加两个新节点、添加一个启动参数，并添加导入语句。生成的文件应如下所示：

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

[16] This will declare a `target_frame` launch argument, start a broadcaster for second turtle that we will spawn and listener that will subscribe to those transformations.

> [16] 这将声明一个 `target_frame` 启动参数，为我们即将生成的第二只海龟启动一个广播器，并启动一个将订阅这些变换的监听器。

### 3.4 Build

[17] Run `rosdep` in the root of your workspace to check for missing dependencies.

> [17] 在工作空间的根目录中运行 `rosdep` 以检查缺失的依赖项。

```console
$ rosdep install -i --from-path src --rosdistro {DISTRO} -y
```

> **说明：** 在工作空间根目录检查并自动安装缺失的软件包依赖（`{DISTRO}` 换为 `jazzy`）。

[18] Still in the root of your workspace, build your package:

> [18] 仍在工作空间的根目录中，构建你的包：

```console
$ colcon build --packages-select learning_tf2_py
```

> **说明：** 使用 `colcon build` 单独编译构建 `learning_tf2_py` 功能包。

[19] Open a new terminal, navigate to the root of your workspace, and source the setup files:

> [19] 打开一个新终端，导航到你工作空间的根目录，并加载环境设置文件：

```console
$ . install/setup.bash
```

> **说明：** 在工作空间根目录加载局部构建生成的 `install/setup.bash` 环境配置。

### 3.5 Run

[20] Now you're ready to start your full turtle demo:

> [20] 现在你已准备好启动完整的海龟演示：

```console
$ ros2 launch learning_tf2_py turtle_tf2_demo_launch.py
```

> **说明：** 运行启动文件以同时拉起 `turtlesim` 仿真与广播/监听节点。

[21] You should see the turtle sim with two turtles. In the second terminal window type the following command:

> [21] 你应该会看到带有两只海龟的 turtlesim 仿真窗口。在第二个终端窗口中输入以下命令：

```console
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动 `turtle_teleop_key` 键盘遥控节点以手动控制第一只海龟。

[22] To see if things work, simply drive around the first turtle using the arrow keys (make sure your terminal window is active, not your simulator window), and you'll see the second turtle following the first one!

> [22] 要查看是否正常工作，只需使用方向键驾驶第一只海龟四处移动（请确保当前活动的是终端窗口，而不是仿真器窗口），你就会看到第二只海龟跟随着第一只移动！

### 3.6 Summary

[23] In this tutorial you learned how to use tf2 to get access to frame transformations. You also have finished writing your own turtlesim demo that you first tried in "Introduction to tf2" tutorial.

> [23] 在本教程中，你学习了如何使用 tf2 来获取坐标系变换。你还完成了编写自己的 turtlesim 演示，该演示你在“tf2 简介”教程中曾首次体验过。
