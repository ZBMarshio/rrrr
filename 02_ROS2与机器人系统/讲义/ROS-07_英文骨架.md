# ROS-07 英文骨架：Recording and playing back data（ROS 2 Jazzy）

> 原文：https://github.com/ros2/ros2_documentation/blob/jazzy/source/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.rst
>
> 用法：原文块以 `[n]` 开头，代码块按出现顺序记为 C1、C2……。翻译时只要按 `[n] 中文` 一行一条、`C1: 一句话说明` 一行一条交回，英文和代码不用重抄。**不要把译文写进英文块的行间，也不要改动 `[n]` 编号**——上次排版事故就是这么来的。

> 提示：教程示例的 `ros2 bag info` 用的是默认存储 `mcap`；讲义里的 `-s sqlite3` 只是本机写法，两种都能录，读的时候别把两者当成冲突。

> 本次怎么读（讲义 W02 只需要这一条主线）：`1.3` 话题录放（record → info → 关掉原发布者 → play）先读透；`1.4` 服务录放是 Jazzy 才有的补充能力，第二次读或按需读；`1.6`、`1.7` 是教程衔接与延伸链接，可最后扫一眼。

## 1. Recording and playing back data

[1] **Goal:** Record data published on a topic and a service so you can replay and examine it any time.

[2] **Tutorial level:** Beginner

[3] **Time:** 15 minutes

### 1.1 Background

[4] `ros2 bag` is a command line tool for recording data published on topics and services in your ROS 2 system. It accumulates the data passed on any number of topics and services, then saves it in a database. You can then replay the data to reproduce the results of your tests and experiments.

[5] Recording topics and services is also a great way to share your work and allow others to recreate it.

### 1.2 Prerequisites

[6] You should have `ros2 bag` installed as a part of your regular ROS 2 setup.

[7] If you need to install ROS 2, see the Installation instructions.

[8] This tutorial talks about concepts covered in previous tutorials, like nodes, topics and services. It also uses the turtlesim package and Service Introspection Demo.

[9] As always, don't forget to source ROS 2 in every new terminal you open.

### 1.3 Managing Topic Data

#### 1.3.1 Setup

[10] You'll be recording your keyboard input in the `turtlesim` system to save and replay later on, so begin by starting up the `/turtlesim` and `/teleop_turtle` nodes.

[11] Open a new terminal and run:

```bash
$ ros2 run turtlesim turtlesim_node
```

[12] Open another terminal and run:

```bash
$ ros2 run turtlesim turtle_teleop_key
```

[13] Let's also make a new directory to store our saved recordings, just as good practice:

```bash
$ mkdir bag_files
$ cd bag_files
```

#### 1.3.2 Choose a topic

[14] `ros2 bag` can record data from messages published to topics. To see the list of your system's topics, open a new terminal and run the command:

```bash
$ ros2 topic list
  /parameter_events
  /rosout
  /turtle1/cmd_vel
  /turtle1/color_sensor
  /turtle1/pose
```

[15] In the topics tutorial, you learned that the `/turtle_teleop` node publishes commands on the `/turtle1/cmd_vel` topic to make the turtle move in turtlesim.

[16] To see the data that `/turtle1/cmd_vel` is publishing, run the command:

```bash
$ ros2 topic echo /turtle1/cmd_vel
```

[17] Nothing will show up at first because no data is being published by the teleop. Return to the terminal where you ran the teleop and select it so it's active. Use the arrow keys to move the turtle around, and you will see data being published on the terminal running `ros2 topic echo`.

```bash
  linear:
    x: 2.0
    y: 0.0
    z: 0.0
  angular:
    x: 0.0
    y: 0.0
    z: 0.0
    ---
```

#### 1.3.3 Record topics

##### 1.3.3.1 Record a single topic

[18] To record the data published to a topic use the command syntax:

```bash
$ ros2 bag record <topic_name>
```

[19] Before running this command on your chosen topic, open a new terminal and move into the `bag_files` directory you created earlier, because the rosbag file will save in the directory where you run it.

[20] Run the command:

```bash
$ ros2 bag record /turtle1/cmd_vel
    [INFO] [rosbag2_storage]: Opened database 'rosbag2_2019_10_11-05_18_45'.
    [INFO] [rosbag2_transport]: Listening for topics...
    [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/cmd_vel'
    [INFO] [rosbag2_transport]: All requested topics are subscribed. Stopping discovery...
```

[21] Now `ros2 bag` is recording the data published on the `/turtle1/cmd_vel` topic. Return to the teleop terminal and move the turtle around again. The movements don't matter, but try to make a recognizable pattern to see when you replay the data later.

> 〔原文此处有图：images/record.png〕

[22] Press `Ctrl+C` to stop recording.

[23] The data will be accumulated in a new bag directory with a name in the pattern of `rosbag2_year_month_day-hour_minute_second`. This directory will contain a `metadata.yaml` along with the bag file in the recorded format.

##### 1.3.3.2 Record multiple topics

[24] You can also record multiple topics, as well as change the name of the file `ros2 bag` saves to.

[25] Run the following command:

```bash
$ ros2 bag record -o subset /turtle1/cmd_vel /turtle1/pose
  [INFO] [rosbag2_storage]: Opened database 'subset'.
  [INFO] [rosbag2_transport]: Listening for topics...
  [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/cmd_vel'
  [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/pose'
  [INFO] [rosbag2_transport]: All requested topics are subscribed. Stopping discovery...
```

[26] The `-o` option allows you to choose a unique name for your bag file. The following string, in this case `subset`, is the file name.

[27] To record more than one topic at a time, simply list each topic separated by a space. In this case, the command output above confirms that both topics are being recorded.

[28] You can move the turtle around and press `Ctrl+C` when you're finished.

[29] Note: There is another option you can add to the command, `-a`, which records all the topics on your system.

#### 1.3.4 Inspect topic data

[30] You can see details about your recording by running:

```bash
$ ros2 bag info <bag_file_name>
```

[31] Running this command on the `subset` bag file will return a list of information on the file:

```bash
$ ros2 bag info subset
    Files:             subset.mcap
    Bag size:          228.5 KiB
    Storage id:        mcap
    Duration:          48.47s
    Start:             Oct 11 2019 06:09:09.12 (1570799349.12)
    End                Oct 11 2019 06:09:57.60 (1570799397.60)
    Messages:          3013
    Topic information: Topic: /turtle1/cmd_vel | Type: geometry_msgs/msg/Twist | Count: 9 | Serialization Format: cdr
                       Topic: /turtle1/pose | Type: turtlesim/msg/Pose | Count: 3004 | Serialization Format: cdr
```

#### 1.3.5 Play topic data

[32] Before replaying the bag file, enter `Ctrl+C` in the terminal where the teleop is running. Then make sure your turtlesim window is visible so you can see the bag file in action.

[33] Enter the command:

```bash
$ ros2 bag play subset
    [INFO] [rosbag2_storage]: Opened database 'subset'.
```

[34] Your turtle will follow the same path you entered while recording (though not 100% exactly; turtlesim is sensitive to small changes in the system's timing).

> 〔原文此处有图：images/playback.png〕

[35] Because the `subset` file recorded the `/turtle1/pose` topic, the `ros2 bag play` command won't quit for as long as you had turtlesim running, even if you weren't moving.

[36] This is because as long as the `/turtlesim` node is active, it publishes data on the `/turtle1/pose` topic at regular intervals. You may have noticed in the `ros2 bag info` example result above that the `/turtle1/cmd_vel` topic's `Count` information was only 9; that's how many times we pressed the arrow keys while recording.

[37] Notice that `/turtle1/pose` has a `Count` value of over 3000; while we were recording, data was published on that topic 3000 times.

[38] To get an idea of how often position data is published, you can run the command:

```bash
$ ros2 topic hz /turtle1/pose
```

### 1.4 Managing Service Data

#### 1.4.1 Setup

[39] You'll be recording service data between `introspection_client` and `introspection_service`, then display and replay that same data later on. To record service data between service client and server, `Service Introspection` must be enabled on the node.

[40] Let's start `introspection_client` and `introspection_service` nodes and enable `Service Introspection`. You can see more details for Service Introspection Demo.

[41] Open a new terminal and run `introspection_service`, enabling `Service Introspection`:

```bash
$ ros2 run demo_nodes_cpp introspection_service --ros-args -p service_configure_introspection:=contents
```

[42] Open another terminal and run `introspection_client`, enabling `Service Introspection`:

```bash
$ ros2 run demo_nodes_cpp introspection_client --ros-args -p client_configure_introspection:=contents
```

#### 1.4.2 Check service availability

[43] `ros2 bag` can only record data from available services. To see the list of your system's services, open a new terminal and run the command:

```bash
$ ros2 service list
  /add_two_ints
  /introspection_client/describe_parameters
  /introspection_client/get_parameter_types
  /introspection_client/get_parameters
  /introspection_client/get_type_description
  /introspection_client/list_parameters
  /introspection_client/set_parameters
  /introspection_client/set_parameters_atomically
  /introspection_service/describe_parameters
  /introspection_service/get_parameter_types
  /introspection_service/get_parameters
  /introspection_service/get_type_description
  /introspection_service/list_parameters
  /introspection_service/set_parameters
  /introspection_service/set_parameters_atomically
```

[44] To check if `Service Introspection` is enabled on the client and service, run the command:

```bash
$ ros2 service echo --flow-style /add_two_ints
  info:
    event_type: REQUEST_SENT
    stamp:
      sec: 1713995389
      nanosec: 386809259
    client_gid: [1, 15, 96, 219, 162, 1, 108, 201, 0, 0, 0, 0, 0, 0, 21, 3]
    sequence_number: 133
  request: [{a: 2, b: 3}]
  response: []
  ---
```

[45] You should see the service communication.

#### 1.4.3 Record services

[46] To record service data, the following options are supported. Service data can be recorded with topics at the same time.

[47] To record specific services:

```bash
$ ros2 bag record --service <service_names>
```

[48] To record all services:

```bash
$ ros2 bag record --all-services
```

[49] Run the command:

```bash
$ ros2 bag record --service /add_two_ints
  [INFO] [1713995957.643573503] [rosbag2_recorder]: Press SPACE for pausing/resuming
  [INFO] [1713995957.662067587] [rosbag2_recorder]: Event publisher thread: Starting
  [INFO] [1713995957.662067614] [rosbag2_recorder]: Listening for topics...
  [INFO] [1713995957.666048323] [rosbag2_recorder]: Subscribed to topic '/add_two_ints/_service_event'
  [INFO] [1713995957.666092458] [rosbag2_recorder]: Recording...
```

[50] Now `ros2 bag` is recording the service data published on the `/add_two_ints` service. To stop the recording, enter `Ctrl+C` in the terminal.

[51] The data will be accumulated in a new bag directory with a name in the pattern of `rosbag2_year_month_day-hour_minute_second`. This directory will contain a `metadata.yaml` along with the bag file in the recorded format.

#### 1.4.4 Inspect service data

[52] You can see details about your recording by running:

```bash
$ ros2 bag info <bag_file_name>
  Files:             rosbag2_2024_04_24-14_59_17_0.mcap
  Bag size:          15.1 KiB
  Storage id:        mcap
  ROS Distro:        rolling
  Duration:          9.211s
  Start:             Apr 24 2024 14:59:17.676 (1713995957.676)
  End:               Apr 24 2024 14:59:26.888 (1713995966.888)
  Messages:          0
  Topic information:
  Service:           1
  Service information: Service: /add_two_ints | Type: example_interfaces/srv/AddTwoInts | Event Count: 78 | Serialization Format: cdr
```

#### 1.4.5 Play service data

[53] Before replaying the bag file, enter `Ctrl+C` in the terminal where `introspection_client` is running. When `introspection_client` stops running, `introspection_service` also stops printing the result because there are no incoming requests.

[54] Replaying the service data from the bag file will start sending the requests to `introspection_service`.

[55] Enter the command:

```bash
$ ros2 bag play --publish-service-requests <bag_file_name>
  [INFO] [1713997477.870856190] [rosbag2_player]: Set rate to 1
  [INFO] [1713997477.877417477] [rosbag2_player]: Adding keyboard callbacks.
  [INFO] [1713997477.877442404] [rosbag2_player]: Press SPACE for Pause/Resume
  [INFO] [1713997477.877447855] [rosbag2_player]: Press CURSOR_RIGHT for Play Next Message
  [INFO] [1713997477.877452655] [rosbag2_player]: Press CURSOR_UP for Increase Rate 10%
  [INFO] [1713997477.877456954] [rosbag2_player]: Press CURSOR_DOWN for Decrease Rate 10%
  [INFO] [1713997477.877573647] [rosbag2_player]: Playback until timestamp: -1
```

[56] Your `introspection_service` terminal will once again start printing the following service messages:

```bash
  [INFO] [1713997478.090466075] [introspection_service]: Incoming request
  a: 2 b: 3
```

[57] This is because `ros2 bag play` sends the service request data from the bag file to the `/add_two_ints` service.

[58] We can also introspect service communication as `ros2 bag play` is playing it back to verify the `introspection_service`.

[59] Run this command before `ros2 bag play` to see the `introspection_service`:

```bash
$ ros2 service echo --flow-style /add_two_ints
```

[60] You can see the service request from the bag file and the service response from `introspection_service`.

```bash
  info:
    event_type: REQUEST_RECEIVED
    stamp:
      sec: 1713998176
      nanosec: 372700698
    client_gid: [1, 15, 96, 219, 80, 2, 158, 123, 0, 0, 0, 0, 0, 0, 20, 4]
    sequence_number: 1
  request: [{a: 2, b: 3}]
  response: []
  ---
  info:
    event_type: RESPONSE_SENT
    stamp:
      sec: 1713998176
      nanosec: 373016882
    client_gid: [1, 15, 96, 219, 80, 2, 158, 123, 0, 0, 0, 0, 0, 0, 20, 4]
    sequence_number: 1
  request: []
  response: [{sum: 5}]
```

### 1.5 Summary

[61] You can record data passed on topics and services in your ROS 2 system using the `ros2 bag` command. Whether you're sharing your work with others or introspecting your own experiments, it's a great tool to know about.

### 1.6 Next steps

[62] You've completed the "Beginner: CLI Tools" tutorials! The next step is tackling the "Beginner: Client Libraries" tutorials, starting with Creating a workspace.

### 1.7 Related content

[63] A more thorough explanation of `ros2 bag` can be found in the README here (https://github.com/ros2/rosbag2). For more information on service recording and playback can be found in the design document here (https://github.com/ros2/rosbag2/blob/jazzy/docs/design/rosbag2_record_replay_service.md). For more information on QoS compatibility and `ros2 bag`, see Overriding QoS policies for recording and playback.
