# ROS-07 官方教程双语对照（ROS 2 Jazzy）

本篇官方教程按块对照：英文原文 → 中文译文 → 代码说明。`[n]` 是块号，与同目录 `ROS-07_英文骨架.md` 一一对应（共 63 个原文块 + 25 段代码）。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块或输出示例的一句话解释，不是原文。
- `> 〔原文此处有图：……〕` 是编者注，标明原文网页此处插有截图。
- 章节标题保留英文，方便回原文网站定位。

> 提示：教程示例的 `ros2 bag info` 用的是默认存储 `mcap`；讲义里的 `-s sqlite3` 只是本机写法，两种都能录，读的时候别把两者当成冲突。

> 本次怎么读（讲义 W02 只需要这一条主线）：`1.3` 话题录放（record → info → 关掉原发布者 → play）先读透；`1.4` 服务录放是 Jazzy 才有的补充能力，第二次读或按需读；`1.6`、`1.7` 是教程衔接与延伸链接，可最后扫一眼。

## 1. Recording and playing back data

> 原文：https://github.com/ros2/ros2_documentation/blob/jazzy/source/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.rst

[1] **Goal:** Record data published on a topic and a service so you can replay and examine it any time.

> [1] **目标：** 录制在话题和服务上发布的数据，以便你随时回放和检查它。

[2] **Tutorial level:** Beginner

> [2] **教程难度：** 初级

[3] **Time:** 15 minutes

> [3] **耗时：** 15 分钟

### 1.1 Background

[4] `ros2 bag` is a command line tool for recording data published on topics and services in your ROS 2 system. It accumulates the data passed on any number of topics and services, then saves it in a database. You can then replay the data to reproduce the results of your tests and experiments.

> [4] `ros2 bag` 是一个用于在你的 ROS 2 系统中录制发布在话题和服务上的数据的命令行工具。它会累积任意数量话题和服务上传递的数据，然后将其保存到数据库中。接着你可以回放这些数据，以复现你的测试和实验结果。

[5] Recording topics and services is also a great way to share your work and allow others to recreate it.

> [5] 录制话题和服务也是分享你的工作并让他人重现它的好方法。

### 1.2 Prerequisites

[6] You should have `ros2 bag` installed as a part of your regular ROS 2 setup.

> [6] 作为常规 ROS 2 安装的一部分，你应该已经安装了 `ros2 bag`。

[7] If you need to install ROS 2, see the Installation instructions.

> [7] 如果你需要安装 ROS 2，请参阅安装说明。

[8] This tutorial talks about concepts covered in previous tutorials, like nodes, topics and services. It also uses the turtlesim package and Service Introspection Demo.

> [8] 本教程讨论先前教程中涵盖的概念，如节点、话题和服务。它还使用 turtlesim 包和服务内省演示（Service Introspection Demo）。

[9] As always, don't forget to source ROS 2 in every new terminal you open.

> [9] 一如既往，别忘了在你打开的每个新终端中加载 ROS 2 环境。

### 1.3 Managing Topic Data

#### 1.3.1 Setup

[10] You'll be recording your keyboard input in the `turtlesim` system to save and replay later on, so begin by starting up the `/turtlesim` and `/teleop_turtle` nodes.

> [10] 你将在 `turtlesim` 系统中录制你的键盘输入以便保存并在稍后回放，因此先启动 `/turtlesim` 和 `/teleop_turtle` 节点。

[11] Open a new terminal and run:

> [11] 打开一个新终端并运行：

```bash
$ ros2 run turtlesim turtlesim_node
```

> **说明：** 启动 `turtlesim` 仿真器节点，作为后续录制与回放的接收端。

[12] Open another terminal and run:

> [12] 打开另一个终端并运行：

```bash
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动键盘遥控节点 `turtle_teleop_key`，产生待录制的控制指令流。

[13] Let's also make a new directory to store our saved recordings, just as good practice:

> [13] 作为一个良好习惯，我们也新建一个目录来存放已保存的录制文件：

```bash
$ mkdir bag_files
$ cd bag_files
```

> **说明：** 创建并进入 `bag_files` 目录，用于集中存放录制生成的数据包目录。

#### 1.3.2 Choose a topic

[14] `ros2 bag` can record data from messages published to topics. To see the list of your system's topics, open a new terminal and run the command:

> [14] `ros2 bag` 可以录制从发布到话题的消息中获得的数据。要查看系统的当前话题列表，请打开一个新终端并运行以下命令：

```bash
$ ros2 topic list
  /parameter_events
  /rosout
  /turtle1/cmd_vel
  /turtle1/color_sensor
  /turtle1/pose
```

> **说明：** 列出当前系统活跃话题，确认 `/turtle1/cmd_vel` 和 `/turtle1/pose` 在列。

[15] In the topics tutorial, you learned that the `/turtle_teleop` node publishes commands on the `/turtle1/cmd_vel` topic to make the turtle move in turtlesim.

> [15] 在话题教程中，你学到了 `/turtle_teleop` 节点会在 `/turtle1/cmd_vel` 话题上发布指令，使 turtlesim 中的海龟移动。

[16] To see the data that `/turtle1/cmd_vel` is publishing, run the command:

> [16] 要查看 `/turtle1/cmd_vel` 正在发布的数据，请运行命令：

```bash
$ ros2 topic echo /turtle1/cmd_vel
```

> **说明：** 实时监听并打印 `/turtle1/cmd_vel` 上发布的控制消息内容。

[17] Nothing will show up at first because no data is being published by the teleop. Return to the terminal where you ran the teleop and select it so it's active. Use the arrow keys to move the turtle around, and you will see data being published on the terminal running `ros2 topic echo`.

> [17] 一开始不会显示任何内容，因为遥控节点没有在发布数据。回到运行遥控节点的终端并选中它使其处于活动状态。使用方向键移动海龟，你就会在运行 `ros2 topic echo` 的终端上看到正在发布的数据。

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

> **说明：** 展示按方向键后 `/turtle1/cmd_vel` 发布的线速度与角速度 `Twist` 消息字段。

#### 1.3.3 Record topics

##### 1.3.3.1 Record a single topic

[18] To record the data published to a topic use the command syntax:

> [18] 要录制发布到某个话题的数据，请使用如下命令语法：

```bash
$ ros2 bag record <topic_name>
```

> **说明：** 展示录制单个指定话题数据的 `ros2 bag record` 基本命令语法。

[19] Before running this command on your chosen topic, open a new terminal and move into the `bag_files` directory you created earlier, because the rosbag file will save in the directory where you run it.

> [19] 在对你所选的话题运行此命令之前，请打开一个新终端并进入你先前创建的 `bag_files` 目录，因为 rosbag 数据包文件会保存在你运行该命令的目录中。

[20] Run the command:

> [20] 运行命令：

```bash
$ ros2 bag record /turtle1/cmd_vel
    [INFO] [rosbag2_storage]: Opened database 'rosbag2_2019_10_11-05_18_45'.
    [INFO] [rosbag2_transport]: Listening for topics...
    [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/cmd_vel'
    [INFO] [rosbag2_transport]: All requested topics are subscribed. Stopping discovery...
```

> **说明：** 打开按时间戳命名的数据库并订阅 `/turtle1/cmd_vel`，开始录制该话题消息。

[21] Now `ros2 bag` is recording the data published on the `/turtle1/cmd_vel` topic. Return to the teleop terminal and move the turtle around again. The movements don't matter, but try to make a recognizable pattern to see when you replay the data later.

> [21] 现在 `ros2 bag` 正在录制 `/turtle1/cmd_vel` 话题上发布的数据。回到遥控终端并再次移动海龟。具体怎么移动不要紧，但尽量走出一个可辨认的轨迹，以便稍后回放数据时观察。

> 〔原文此处有图：images/record.png〕

[22] Press `Ctrl+C` to stop recording.

> [22] 按 `Ctrl+C` 停止录制。

[23] The data will be accumulated in a new bag directory with a name in the pattern of `rosbag2_year_month_day-hour_minute_second`. This directory will contain a `metadata.yaml` along with the bag file in the recorded format.

> [23] 数据将被累积保存在一个新的数据包目录中，目录名格式为 `rosbag2_year_month_day-hour_minute_second`。该目录将包含一个 `metadata.yaml` 文件以及按录制格式保存的数据包文件。

##### 1.3.3.2 Record multiple topics

[24] You can also record multiple topics, as well as change the name of the file `ros2 bag` saves to.

> [24] 你还可以录制多个话题，以及更改 `ros2 bag` 保存的文件名。

[25] Run the following command:

> [25] 运行以下命令：

```bash
$ ros2 bag record -o subset /turtle1/cmd_vel /turtle1/pose
  [INFO] [rosbag2_storage]: Opened database 'subset'.
  [INFO] [rosbag2_transport]: Listening for topics...
  [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/cmd_vel'
  [INFO] [rosbag2_transport]: Subscribed to topic '/turtle1/pose'
  [INFO] [rosbag2_transport]: All requested topics are subscribed. Stopping discovery...
```

> **说明：** 指定输出名 `subset`，同时订阅并录制 `/turtle1/cmd_vel` 和 `/turtle1/pose`。

[26] The `-o` option allows you to choose a unique name for your bag file. The following string, in this case `subset`, is the file name.

> [26] `-o` 选项允许你为你的数据包文件选择一个唯一名称。紧随其后的字符串（在本例中是 `subset`）即为文件名。

[27] To record more than one topic at a time, simply list each topic separated by a space. In this case, the command output above confirms that both topics are being recorded.

> [27] 要一次录制多个话题，只需用空格分隔列出每个话题即可。在这个例子中，上面的命令输出确认两个话题都正在被录制。

[28] You can move the turtle around and press `Ctrl+C` when you're finished.

> [28] 你可以移动海龟，完成后按 `Ctrl+C`。

[29] Note: There is another option you can add to the command, `-a`, which records all the topics on your system.

> [29] 注意：命令中还有另一个可以添加的选项 `-a`，它会录制系统上的所有话题。

#### 1.3.4 Inspect topic data

[30] You can see details about your recording by running:

> [30] 你可以通过运行以下命令查看关于你的录制的详细信息：

```bash
$ ros2 bag info <bag_file_name>
```

> **说明：** 展示查询数据包元数据与统计摘要的 `ros2 bag info` 命令格式。

[31] Running this command on the `subset` bag file will return a list of information on the file:

> [31] 对 `subset` 数据包文件运行此命令将返回关于该文件的一份信息列表：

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

> **说明：** 在 `info` 输出中查看 `Storage id`、起止时间、`Duration`、`Messages` 及 `Topic information`。

#### 1.3.5 Play topic data

[32] Before replaying the bag file, enter `Ctrl+C` in the terminal where the teleop is running. Then make sure your turtlesim window is visible so you can see the bag file in action.

> [32] 在回放数据包文件之前，请在运行遥控节点的终端中输入 `Ctrl+C`。然后确保你的 turtlesim 窗口可见，以便你可以看到数据包文件的运行效果。

[33] Enter the command:

> [33] 输入命令：

```bash
$ ros2 bag play subset
    [INFO] [rosbag2_storage]: Opened database 'subset'.
```

> **说明：** 回放 `subset` 数据包，按记录时间间隔重新发布其中录制的话题消息。

[34] Your turtle will follow the same path you entered while recording (though not 100% exactly; turtlesim is sensitive to small changes in the system's timing).

> [34] 你的海龟将沿着你在录制时输入的相同路径移动（虽然不是 100% 精确；turtlesim 对系统定时的微小变化很敏感）。

> 〔原文此处有图：images/playback.png〕

[35] Because the `subset` file recorded the `/turtle1/pose` topic, the `ros2 bag play` command won't quit for as long as you had turtlesim running, even if you weren't moving.

> [35] 因为 `subset` 文件录制了 `/turtle1/pose` 话题，所以只要录制期间 turtlesim 一直在运行，即使你当时没有移动，`ros2 bag play` 命令在相应时长内也不会退出。

[36] This is because as long as the `/turtlesim` node is active, it publishes data on the `/turtle1/pose` topic at regular intervals. You may have noticed in the `ros2 bag info` example result above that the `/turtle1/cmd_vel` topic's `Count` information was only 9; that's how many times we pressed the arrow keys while recording.

> [36] 这是因为只要 `/turtlesim` 节点处于活动状态，它就会以固定间隔在 `/turtle1/pose` 话题上发布数据。你可能已经在上面 `ros2 bag info` 的示例结果中注意到，`/turtle1/cmd_vel` 话题的 `Count` 信息只有 9；这就是我们在录制期间按下方向键的次数。

[37] Notice that `/turtle1/pose` has a `Count` value of over 3000; while we were recording, data was published on that topic 3000 times.

> [37] 请注意 `/turtle1/pose` 的 `Count` 值超过 3000；在录制期间，该话题上共发布了 3000 次数据。

[38] To get an idea of how often position data is published, you can run the command:

> [38] 要了解位置数据发布的频率有多高，你可以运行命令：

```bash
$ ros2 topic hz /turtle1/pose
```

> **说明：** 测量 `/turtle1/pose` 话题的消息发布速率，解释其消息计数偏高的原因。

### 1.4 Managing Service Data

#### 1.4.1 Setup

[39] You'll be recording service data between `introspection_client` and `introspection_service`, then display and replay that same data later on. To record service data between service client and server, `Service Introspection` must be enabled on the node.

> [39] 你将录制 `introspection_client` 和 `introspection_service` 之间的服务数据，然后在稍后显示并回放同一份数据。为了录制服务客户端与服务端之间的服务数据，必须在节点上启用 `Service Introspection`。

[40] Let's start `introspection_client` and `introspection_service` nodes and enable `Service Introspection`. You can see more details for Service Introspection Demo.

> [40] 让我们启动 `introspection_client` 和 `introspection_service` 节点并启用 `Service Introspection`。你可以查看服务内省演示（Service Introspection Demo）了解更多详情。

[41] Open a new terminal and run `introspection_service`, enabling `Service Introspection`:

> [41] 打开一个新终端并运行 `introspection_service`，同时启用 `Service Introspection`：

```bash
$ ros2 run demo_nodes_cpp introspection_service --ros-args -p service_configure_introspection:=contents
```

> **说明：** 启动示例服务端节点并通过参数启用完整内容级别的服务内省。

[42] Open another terminal and run `introspection_client`, enabling `Service Introspection`:

> [42] 打开另一个终端并运行 `introspection_client`，同时启用 `Service Introspection`：

```bash
$ ros2 run demo_nodes_cpp introspection_client --ros-args -p client_configure_introspection:=contents
```

> **说明：** 启动示例客户端节点并通过参数启用完整内容级别的服务内省。

#### 1.4.2 Check service availability

[43] `ros2 bag` can only record data from available services. To see the list of your system's services, open a new terminal and run the command:

> [43] `ros2 bag` 只能录制来自可用服务的数据。要查看系统的服务列表，请打开一个新终端并运行命令：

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

> **说明：** 列出系统当前可用服务，确认目标服务 `/add_two_ints` 已就绪。

[44] To check if `Service Introspection` is enabled on the client and service, run the command:

> [44] 要检查客户端和服务端上是否已启用 `Service Introspection`，请运行命令：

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

> **说明：** 实时打印 `/add_two_ints` 的服务内省事件与请求内容，验证内省功能已开启。

[45] You should see the service communication.

> [45] 你应该能看到该服务的通信内容。

#### 1.4.3 Record services

[46] To record service data, the following options are supported. Service data can be recorded with topics at the same time.

> [46] 要录制服务数据，支持以下选项。服务数据可以与话题同时录制。

[47] To record specific services:

> [47] 要录制指定的服务：

```bash
$ ros2 bag record --service <service_names>
```

> **说明：** 展示使用 `--service` 按名称录制特定服务数据的命令语法。

[48] To record all services:

> [48] 要录制所有服务：

```bash
$ ros2 bag record --all-services
```

> **说明：** 展示使用 `--all-services` 录制当前全部服务的命令语法。

[49] Run the command:

> [49] 运行命令：

```bash
$ ros2 bag record --service /add_two_ints
  [INFO] [1713995957.643573503] [rosbag2_recorder]: Press SPACE for pausing/resuming
  [INFO] [1713995957.662067587] [rosbag2_recorder]: Event publisher thread: Starting
  [INFO] [1713995957.662067614] [rosbag2_recorder]: Listening for topics...
  [INFO] [1713995957.666048323] [rosbag2_recorder]: Subscribed to topic '/add_two_ints/_service_event'
  [INFO] [1713995957.666092458] [rosbag2_recorder]: Recording...
```

> **说明：** 订阅 `/add_two_ints/_service_event` 内部事件话题，开始录制服务通信数据。

[50] Now `ros2 bag` is recording the service data published on the `/add_two_ints` service. To stop the recording, enter `Ctrl+C` in the terminal.

> [50] 现在 `ros2 bag` 正在录制 `/add_two_ints` 服务上发布的服务数据。要停止录制，请在终端中输入 `Ctrl+C`。

[51] The data will be accumulated in a new bag directory with a name in the pattern of `rosbag2_year_month_day-hour_minute_second`. This directory will contain a `metadata.yaml` along with the bag file in the recorded format.

> [51] 数据将被累积保存在一个新的数据包目录中，目录名格式为 `rosbag2_year_month_day-hour_minute_second`。该目录将包含一个 `metadata.yaml` 文件以及按录制格式保存的数据包文件。

#### 1.4.4 Inspect service data

[52] You can see details about your recording by running:

> [52] 你可以通过运行以下命令查看关于你的录制的详细信息：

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

> **说明：** 查看服务数据包信息，重点看 `Service` 数量及 `Service information` 的事件数与类型。

#### 1.4.5 Play service data

[53] Before replaying the bag file, enter `Ctrl+C` in the terminal where `introspection_client` is running. When `introspection_client` stops running, `introspection_service` also stops printing the result because there are no incoming requests.

> [53] 在回放数据包文件之前，请在运行 `introspection_client` 的终端中输入 `Ctrl+C`。当 `introspection_client` 停止运行时，由于没有传入请求，`introspection_service` 也会停止打印结果。

[54] Replaying the service data from the bag file will start sending the requests to `introspection_service`.

> [54] 从数据包文件回放服务数据将开始向 `introspection_service` 发送请求。

[55] Enter the command:

> [55] 输入命令：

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

> **说明：** 使用 `--publish-service-requests` 回放数据包，按 1 倍速率重发录制的服务请求。

[56] Your `introspection_service` terminal will once again start printing the following service messages:

> [56] 你的 `introspection_service` 终端将再次开始打印以下服务消息：

```bash
  [INFO] [1713997478.090466075] [introspection_service]: Incoming request
  a: 2 b: 3
```

> **说明：** 验证服务端 `introspection_service` 重新收到并处理了回放发来的请求参数。

[57] This is because `ros2 bag play` sends the service request data from the bag file to the `/add_two_ints` service.

> [57] 这是因为 `ros2 bag play` 将数据包文件中的服务请求数据发送到了 `/add_two_ints` 服务。

[58] We can also introspect service communication as `ros2 bag play` is playing it back to verify the `introspection_service`.

> [58] 我们还可以在 `ros2 bag play` 回放时对服务通信进行内省，以验证 `introspection_service`。

[59] Run this command before `ros2 bag play` to see the `introspection_service`:

> [59] 在运行 `ros2 bag play` 之前运行此命令以观察 `introspection_service`：

```bash
$ ros2 service echo --flow-style /add_two_ints
```

> **说明：** 提前监听 `/add_two_ints` 服务内省流，准备观察回放期间的请求与响应事件。

[60] You can see the service request from the bag file and the service response from `introspection_service`.

> [60] 你可以看到来自数据包文件的服务请求以及来自 `introspection_service` 的服务响应。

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

> **说明：** 确认回放触发了 `REQUEST_RECEIVED` 与服务端返回的 `RESPONSE_SENT`（`sum: 5`）。

### 1.5 Summary

[61] You can record data passed on topics and services in your ROS 2 system using the `ros2 bag` command. Whether you're sharing your work with others or introspecting your own experiments, it's a great tool to know about.

> [61] 你可以使用 `ros2 bag` 命令录制 ROS 2 系统中话题和服务上传递的数据。无论你是与他人分享工作，还是内省自己的实验，这都是一个值得了解的实用工具。

### 1.6 Next steps

[62] You've completed the "Beginner: CLI Tools" tutorials! The next step is tackling the "Beginner: Client Libraries" tutorials, starting with Creating a workspace.

> [62] 你已经完成了“Beginner: CLI Tools（初级：命令行工具）”系列教程！下一步是攻克“Beginner: Client Libraries（初级：客户端库）”系列教程，从“Creating a workspace（创建工作空间）”开始。

### 1.7 Related content

[63] A more thorough explanation of `ros2 bag` can be found in the README here (https://github.com/ros2/rosbag2). For more information on service recording and playback can be found in the design document here (https://github.com/ros2/rosbag2/blob/jazzy/docs/design/rosbag2_record_replay_service.md). For more information on QoS compatibility and `ros2 bag`, see Overriding QoS policies for recording and playback.

> [63] 关于 `ros2 bag` 更详尽的说明可以在这里的 README（https://github.com/ros2/rosbag2）中找到。关于服务录制和回放的更多信息可以在这里的设计文档（https://github.com/ros2/rosbag2/blob/jazzy/docs/design/rosbag2_record_replay_service.md）中找到。关于服务质量（QoS）兼容性与 `ros2 bag` 的更多信息，请参阅“Overriding QoS policies for recording and playback”（覆盖用于录制和回放的 QoS 策略）。
