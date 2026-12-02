# ROS-06 英文骨架（原文分块 + 译文空位 + 接口定义照抄）

这份文件只有英文原文与编号，供翻译使用（流程同 ROS-02）：

- `[n] 英文`：一个待翻译的小块，译文写在紧随其后的 `> [n] 〔译〕`。
- `> 〔Cn 说明〕`：一段代码后的一句话说明位。
- **第 2 篇是消息/接口定义，标了 〔照抄不译〕：不要翻译，原样复制字段名、类型、注释与空行，也不产生 `[n]`。**
- 编号在每篇（`## k.`）内从 `[1]` 开始；**一次只把一篇粘给翻译**。
- 本文件覆盖 W02 范围：Clock and Time 设计文章（System/Steady/ROS Time、`use_sim_time`、`/clock`、跳变与暂停）；`JointState`/`Image`/`Header`/`Time` 接口定义；TF2 listener 教程（按时刻查询与 latest 的区别）。

第 1 篇原文：https://design.ros2.org/articles/clock_and_time.html
第 2 篇原文：https://github.com/ros2/common_interfaces/tree/jazzy/sensor_msgs/msg
第 3 篇原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.html

教程里的 `{DISTRO}` 是占位符，实际运行时换成 `jazzy`。第 2 篇（接口定义）不用发给翻译。

---

## 1. Clock and Time (design article)

> 原文：https://design.ros2.org/articles/clock_and_time.html


### 1.1 Background

[1] Many robotics algorithms inherently rely on timing as well as synchronization. To this end we require that nodes running in the ROS network have a synchronized system clock such that they can accurately report timestamps for events.

> [1] 〔译〕

[2] There are however several use cases where being able to control the progress of the system is important.

> [2] 〔译〕


#### 1.1.1 Real Time vs real-time computing

[3] In this article the term ‘real time’ is used to express the true rate of progression of time. This is not connected to ‘real-time’ computing with deterministic deadlines.

> [3] 〔译〕


### 1.2 Use cases requiring time abstraction

[4] When playing back logged data it is often very valuable to support accelerated, slowed, or stepped control over the progress of time. This control can allow you to get to a specific time and pause the system so that you can debug it in depth. It is possible to do this with a log of the sensor data, however if the sensor data is out of synchronization with the rest of the system it will break many algorithms.

> [4] 〔译〕

[5] Another important use case for using an abstracted time source is when you are running logged data against a simulated robot instead of a real robot. Depending on the simulation characteristics, the simulator may be able to run much faster than real time or it may need to run much slower. Running faster than real time can be valuable for high level testing as well allowing for repeated system tests. Slower than real time simulation is necessary for complicated systems where accuracy is more important than speed. Often the simulation is the limiting factor for the system and as such the simulator can be a time source for faster or slower playback. Additionally if the simulation is paused the system can also pause using the same mechanism.

> [5] 〔译〕


### 1.3 Approach

[6] To provide a simplified time interface we will provide a ROS time and duration datatype. To query for the latest time a ROS Clock interface will be provided. A TimeSource can manage one or more Clock instances.

> [6] 〔译〕


### 1.4 Clock


#### 1.4.1 Challenges in using abstracted time

[7] There are many algorithms for synchronization and they can typically achieve accuracies which are better than the latency of the network communications between devices on the network. However, these algorithms take advantage of assumptions about the constant and continuous nature of time.

> [7] 〔译〕

[8] An important aspect of using an abstracted time is to be able to manipulate time. In some cases, speeding up, slowing down, or pausing time entirely is important for debugging.

> [8] 〔译〕

[9] The ability to support pausing time requires that we not assume that the time values are always increasing.

> [9] 〔译〕

[10] When communicating the changes in time propagation, the latencies in the communication network becomes a challenge. Any change in the time abstraction must be communicated to the other nodes in the graph, but will be subject to normal network communication latency. This inaccuracy is proportional to the latency of communications and also proportional to the increase in the rate at which simulated time advances compared to real time (the “real time factor”). If very accurate timestamping is required when using the time abstraction, it can be achieved by slowing down the real time factor such that the communication latency is comparatively small.

> [10] 〔译〕

[11] The final challenge is that the time abstraction must be able to jump backwards in time, a feature that is useful for log file playback. This behavior is similar to a system clock after a negative date change, and requires developers using the time abstraction to make sure their algorithm can deal with the discontinuity. Appropriate APIs must be provided for to the developer API to enable notifications of jumps in time, both forward and backwards.

> [11] 〔译〕


#### 1.4.2 Time Abstractions

[12] There will be at least three versions of these abstractions with the following types, SystemTime, SteadyTime and ROSTime. These choices are designed to parallel the std::chrono system_clock and steady_clock. It is expected that the default choice of time will be to use the ROSTime source, however the parallel implementations supporting steady_clock and system_clock will be maintained for use cases where the alternate time source is required.

> [12] 〔译〕

[13] For convenience in these cases we will also provide the same API as above, but use the name SystemTime.

> [13] 〔译〕

[14] SystemTime will be directly tied to the system clock.

> [14] 〔译〕

[15] The ROSTime will report the same as SystemTime when a ROS Time Source is not active. When the ROS time source is active ROSTime will return the latest value reported by the Time Source. ROSTime is considered active when the parameter use_sim_time is set on the node.

> [15] 〔译〕

[16] Example use cases for this include hardware drivers which are interacting with peripherals with hardware timeouts.

> [16] 〔译〕

[17] In nodes which require the use of SteadyTime or SystemTime for interacting with hardware or other peripherals it is expected that they do a best effort to isolate any SystemTime or SteadyTime information inside their implementation and translate external interfaces to use the ROS time abstraction when communicating over the ROS network.

> [17] 〔译〕


#### 1.4.3 ROS Time Source

[18] To implement the time abstraction the following approach will be used.

> [18] 〔译〕

[19] The time abstraction can be published by one source on the /clock topic. The topic will contain the most up to date time for the ROS system. If a publisher exists for the topic, it will override the system time when using the ROS time abstraction. If /clock is being published, calls to the ROS time abstraction will return the latest time received from the /clock topic. If time has not been set it will return zero if nothing has been received. A time value of zero should be considered an error meaning that time is uninitialized.

> [19] 〔译〕

[20] If the time on the clock jumps backwards, a callback handler will be invoked and be required to complete before any calls to the ROS time abstraction report the new time. Calls that come in before that must block. The developer has the opportunity to register callbacks with the handler to clear any state from their system if necessary before time will be in the past.

> [20] 〔译〕

[21] The frequency of publishing the /clock as well as the granularity are not specified as they are application specific.

> [21] 〔译〕

[22] There are more advanced techniques which could be included to attempt to estimate the propagation properties and extrapolate between time ticks. However all of these techniques will require making assumptions about the future behavior of the time abstraction. And in the case that playback or simulation is instantaneously paused, it will break any of these assumptions. There are techniques which would allow potential interpolation, however to make these possible it would require providing guarantees about the continuity of time into the future. For more accuracy the progress of time can be slowed, or the frequency of publishing can be increased. Tuning the parameters for the /clock topic lets you trade off time for computational effort and/or bandwidth.

> [22] 〔译〕

[23] It is possible that the user may have access to an out of band time source which can provide better performance than the default source the /clock topic. It might be possible that for their use case a more advanced algorithm would be needed to propagate the simulated time with adequate precision or latency with restricted bandwidth or connectivity. The user will be able to switch out the time source for the instance of their Time object as well as have the ability to override the default for the process.

> [23] 〔译〕

[24] It is possible to use an external time source such as GPS as a ROSTime source, but it is recommended to integrate a time source like that using standard NTP integrations with the system clock since that is already an established mechanism and will not need to deal with more complicated changes such as time jumps.

> [24] 〔译〕

[25] For the current implementation a TimeSource API will be defined such that it can be overridden in code. If in the future a common implementation is found that would be generally useful it could be extended to optionally dynamically select the alternative TimeSource via a parameter similar to enabling the simulated time.

> [25] 〔译〕


### 1.5 Implementation

[26] The SystemTime, SteadyTime, and ROSTime API’s will be provided by each client library in an idiomatic way, but they may share a common implementation, e.g. provided by rcl. However, if a client library chooses to not use the shared implementation then it must implement the functionality itself.

> [26] 〔译〕

[27] SteadyTime will be typed differently than the interchangable SystemTime and ROSTime. This is because SystemTime and ROSTime have a common base class with runtime checks that they are valid to compare against each other. However SteadyTime is never comparable to SystemTime or ROSTime so it would actually have a separate implementation of the same API. Thus you could get protection from misusing them at compile time (in compiled languages) instead of only catching it at runtime.

> [27] 〔译〕


#### 1.5.1 Public API

[28] The implementation from client library will provide Time, Duration, and Rate datatypes, for all three time source abstractions.

> [28] 〔译〕

[29] The Clock will support a sleep_for function as well as a sleep_until method using a Duration or Time argument respectively. The implementation will also provide a Timer object which will provide periodic callback functionality for all the abstractions.

> [29] 〔译〕

[30] It will also support registering callbacks for before and after a time jump. The first callback will be to allow proper preparations for a time jump. The latter will allow code to respond to the change in time and include the new time specifically as well as a quantification of the jump.

> [30] 〔译〕

[31] Any API which is blocking will allow a set of flags to indicate the appropriate behavior in case of time jump. This will allow the user to choose to error immediately on a time jump or choose to ignore. When registering a callback for jumps a filter for the minimum backwards or forwards distance will be possible and well as whether a clock change is to be included.

> [31] 〔译〕


#### 1.5.2 RCL implementation

[32] In rcl there will be datatypes and methods to implement each of the three time abstractions for each of the core datatypes. However at the rcl level the implementation will be incomplete as it will not have a threading model and will rely on the higher level implementation to provide any threading functionality which is required by sleep methods. It also will require appropriate threading to support the reception of TimeSource data.

> [32] 〔译〕

[33] It will provide implementations parallel to the public datastructures and storage which the client library can depend upon and to which it can delegate. The underlying datatypes will also provide ways to register notifications, however it is the responsibility of the client library implementation to collect and dispatch user callbacks.

> [33] 〔译〕

[34] TODO: Enumerate the rcl datastructures and methods here.

> [34] 〔译〕


### 1.6 References

[35] The default time source is modeled on the ROS Clock and ROS Time system used in ROS 1.0. For more information on the implementation in ROS 1.0 see:

> [35] 〔译〕

[36] ROS Clock Documentation

> [36] 〔译〕

[37] rospy Time Documentation

> [37] 〔译〕

[38] roscpp Time Documentation

> [38] 〔译〕

## 2. 接口定义（照抄不译）

> 以下为 `.msg` 原文。翻译时整块复制，不要改字段名、类型、注释和空行；这一节不产生译文块。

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

> 〔照抄不译：字段名、类型、注释、空行都不要改〕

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

> 〔照抄不译：字段名、类型、注释、空行都不要改〕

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

> 〔照抄不译：字段名、类型、注释、空行都不要改〕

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

> 〔照抄不译：字段名、类型、注释、空行都不要改〕

## 3. Writing a listener (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.html

### 3.1 Background

[1] In previous tutorials we created a tf2 broadcaster to publish the pose of a turtle to tf2.

> [1] 〔译〕

[2] In this tutorial we'll create a tf2 listener to start using tf2.

> [2] 〔译〕

### 3.2 Prerequisites

[3] This tutorial assumes you have completed the tf2 static broadcaster tutorial (Python) and tf2 broadcaster tutorial (Python). In the previous tutorial, we created a `learning_tf2_py` package, which is where we will continue working from.

> [3] 〔译〕

### 3.3 Tasks

#### 3.3.1 Write the listener node

[4] Let's first create the source files. Go to the `learning_tf2_py` package we created in the previous tutorial. Inside the `src/learning_tf2_py/learning_tf2_py` directory download the example listener code by entering the following command:

> [4] 〔译〕

```console
$ wget https://raw.githubusercontent.com/ros/geometry_tutorials/{DISTRO}/turtle_tf2_py/turtle_tf2_py/turtle_tf2_listener.py
```

> 〔C1 说明〕

[5] Now open the file called `turtle_tf2_listener.py` using your preferred text editor.

> [5] 〔译〕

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

> 〔C2 说明〕

#### 3.3.2 Examine the code

[6] To understand how the service behind spawning turtle works, please refer to the "writing a simple service and client (Python)" tutorial.

> [6] 〔译〕

[7] Now, let's take a look at the code that is relevant to get access to frame transformations. The `tf2_ros` package provides an implementation of a `TransformListener` to help make the task of receiving transforms easier.

> [7] 〔译〕

```python
from tf2_ros.transform_listener import TransformListener
```

> 〔C3 说明〕

[8] Here, we create a `TransformListener` object. Once the listener is created, it starts receiving tf2 transformations over the wire, and buffers them for up to 10 seconds.

> [8] 〔译〕

```python
self.tf_listener = TransformListener(self.tf_buffer, self)
```

> 〔C4 说明〕

[9] Finally, we query the listener for a specific transformation. We call `lookup_transform` method with following arguments:

> [9] 〔译〕

[10] * Target frame

> [10] 〔译〕

[11] * Source frame

> [11] 〔译〕

[12] * The time at which we want to transform

> [12] 〔译〕

[13] Providing `rclpy.time.Time()` will just get us the latest available transform. All this is wrapped in a try-except block to handle possible exceptions.

> [13] 〔译〕

```python
t = self.tf_buffer.lookup_transform(
    to_frame_rel,
    from_frame_rel,
    rclpy.time.Time())
```

> 〔C5 说明〕

#### 3.3.3 Add an entry point

[14] To allow the `ros2 run` command to run your node, you must add the entry point to `setup.py` (located in the `src/learning_tf2_py` directory). Add the following line between the `'console_scripts':` brackets:

> [14] 〔译〕

```python
'turtle_tf2_listener = learning_tf2_py.turtle_tf2_listener:main',
```

> 〔C6 说明〕

#### 3.3.4 Update the launch file

[15] Open the launch file called `turtle_tf2_demo_launch` with extension `.py`, `.xml`, or `.yaml` in the `src/learning_tf2_py/launch` directory with your text editor, add two new nodes to the launch description, add a launch argument, and add the imports. The resulting file should look like:

> [15] 〔译〕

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

> 〔C7 说明〕

[16] This will declare a `target_frame` launch argument, start a broadcaster for second turtle that we will spawn and listener that will subscribe to those transformations.

> [16] 〔译〕

### 3.4 Build

[17] Run `rosdep` in the root of your workspace to check for missing dependencies.

> [17] 〔译〕

```console
$ rosdep install -i --from-path src --rosdistro {DISTRO} -y
```

> 〔C8 说明〕

[18] Still in the root of your workspace, build your package:

> [18] 〔译〕

```console
$ colcon build --packages-select learning_tf2_py
```

> 〔C9 说明〕

[19] Open a new terminal, navigate to the root of your workspace, and source the setup files:

> [19] 〔译〕

```console
$ . install/setup.bash
```

> 〔C10 说明〕

### 3.5 Run

[20] Now you're ready to start your full turtle demo:

> [20] 〔译〕

```console
$ ros2 launch learning_tf2_py turtle_tf2_demo_launch.py
```

> 〔C11 说明〕

[21] You should see the turtle sim with two turtles. In the second terminal window type the following command:

> [21] 〔译〕

```console
$ ros2 run turtlesim turtle_teleop_key
```

> 〔C12 说明〕

[22] To see if things work, simply drive around the first turtle using the arrow keys (make sure your terminal window is active, not your simulator window), and you'll see the second turtle following the first one!

> [22] 〔译〕

### 3.6 Summary

[23] In this tutorial you learned how to use tf2 to get access to frame transformations. You also have finished writing your own turtlesim demo that you first tried in "Introduction to tf2" tutorial.

> [23] 〔译〕


