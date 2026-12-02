# ROS-03 官方教程双语对照（ROS 2 Jazzy）

两篇官方教程按块对照：英文原文 → 中文译文 → 代码说明。`[n]` 是块号，**每篇从 1 重新开始**，与同目录 `ROS-03_英文骨架.md` 一一对应。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块的一句话解释，不是原文。
- `> **表译：**` 后紧跟对应英文表格的逐格直译（保持行列结构不变；代码中大写的枚举值或标识符保留英文）。
- 章节标题保留英文，方便回原文网站定位。

## 1. Quality of Service settings

> 原文：https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html


### 1.1 Overview

[1] ROS 2 offers a rich variety of Quality of Service (QoS) policies that allow you to tune communication between nodes. With the right set of Quality of Service policies, ROS 2 can be as reliable as TCP or as best-effort as UDP, with many, many possible states in between. Unlike ROS 1, which primarily only supported TCP, ROS 2 benefits from the flexibility of the underlying DDS transport in environments with lossy wireless networks where a "best effort" policy would be more suitable, or in real-time computing systems where the right Quality of Service profile is needed to meet deadlines.

> [1] ROS 2 提供了丰富多样的服务质量（QoS）策略，使你能够调节节点之间的通信。通过恰当的服务质量策略组合，ROS 2 既可以像 TCP 一样可靠，也可以像 UDP 一样尽力而为，并且在这两者之间还有许许多多可能的状态。与主要只支持 TCP 的 ROS 1 不同，ROS 2 受益于底层 DDS 传输的灵活性，适用于存在丢包的无线网络环境（其中“尽力而为”策略会更合适），或需要恰当的服务质量配置档来满足截止时间的实时计算系统。

[2] A set of QoS "policies" combine to form a QoS "profile". Given the complexity of choosing the correct QoS policies for a given scenario, ROS 2 provides a set of predefined QoS profiles for common use cases (e.g. sensor data). At the same time, developers are given the flexibility to control specific policies of the QoS profiles.

> [2] 一组 QoS“策略”组合起来构成一个 QoS“配置档”。鉴于为特定场景选择正确 QoS 策略的复杂性，ROS 2 为常见用例（例如传感器数据）提供了一组预定义的 QoS 配置档。与此同时，开发者也获得了控制 QoS 配置档中具体策略的灵活性。

[3] QoS profiles can be specified for publishers, subscriptions, service servers and clients. A QoS profile can be applied independently to each instance of the aforementioned entities, but if different profiles are used, it is possible that they will be incompatible, preventing the delivery of messages.

> [3] 可以为发布者、订阅者、服务服务端和服务客户端指定 QoS 配置档。QoS 配置档可以独立应用于上述实体的每个实例，但如果使用了不同的配置档，它们可能会不兼容，从而阻碍消息的传递。


### 1.2 QoS policies

[4] The base QoS profile currently includes settings for the following policies:

> [4] 基础 QoS 配置档当前包含以下策略的设置：

[5] * History

> [5] * 历史

[6]   * *Keep last*: only store up to N samples, configurable via the queue depth option.

> [6]   * *保留最近（Keep last）*：仅存储最多 N 个样本，可通过队列深度选项进行配置。

[7]   * *Keep all*: store all samples, subject to the configured resource limits of the underlying middleware.

> [7]   * *全部保留（Keep all）*：存储所有样本，受底层中间件所配置的资源限制约束。

[8] * Depth

> [8] * 深度

[9]   * *Queue size*: only honored if the "history" policy was set to "keep last".

> [9]   * *队列大小*：仅当“历史”策略被设为“保留最近（keep last）”时才会生效。

[10] * Reliability

> [10] * 可靠性

[11]   * *Best effort*: attempt to deliver samples, but may lose them if the network is not robust.

> [11]   * *尽力而为*：尝试传递样本，但如果网络不够稳健，可能会丢失样本。

[12]   * *Reliable*: guarantee that samples are delivered, may retry multiple times.

> [12]   * *可靠*：保证样本被传递，可能会多次重试。

[13] * Durability

> [13] * 持久性

[14]   * *Transient local*: the publisher becomes responsible for persisting samples for "late-joining" subscriptions.

> [14]   * *瞬态本地*：发布者负责为“迟加入”的订阅者持久化保存样本。

[15]   * *Volatile*: no attempt is made to persist samples.

> [15]   * *易失*：不尝试持久化保存样本。

[16] * Deadline

> [16] * 截止时间

[17]   * *Duration*: the expected maximum amount of time between subsequent messages being published to a topic

> [17]   * *时长*：向一个话题发布前后两条消息之间预期的最大时间间隔

[18] * Lifespan

> [18] * 生存期

[19]   * *Duration*: the maximum amount of time between the publishing and the reception of a message without the message being considered stale or expired (expired messages are silently dropped and are effectively never received).

> [19]   * *时长*：一条消息从发布到被接收之间、而不被视为陈旧或过期的最大时间间隔（过期的消息会被静默丢弃，实际上等同于从未被收到）。

[20] * Liveliness

> [20] * 活跃性

[21]   * *Automatic*: the system will consider all of the node's publishers to be alive for another "lease duration" when any one of its publishers has published a message.

> [21]   * *自动*：当节点的任一发布者发布了一条消息时，系统就会将该节点的所有发布者视为在接下来一个“租约时长”内均保持活跃。

[22]   * *Manual by topic*: the system will consider the publisher to be alive for another "lease duration" if it manually asserts that it is still alive (via a call to the publisher API).

> [22]   * *按话题手动*：如果发布者（通过调用发布者 API）手动声明自己仍然活跃，系统就会认为该发布者在接下来一个“租约时长”内保持活跃。

[23] * Lease Duration

> [23] * 租约时长

[24]   * *Duration*: the maximum period of time a publisher has to indicate that it is alive before the system considers it to have lost liveliness (losing liveliness could be an indication of a failure).

> [24]   * *时长*：发布者在系统认定其失去活跃性之前必须表明自己活跃的最长时间段（失去活跃性可能是发生故障的迹象）。

[25] For each of the policies that is not a duration, there is also the option of "system default", which uses the default of the underlying middleware. For each of the policies that is a duration, there also exists a "default" option that means the duration is unspecified, which the underlying middleware will usually interpret as an infinitely long duration.

> [25] 对于每一项不是时长的策略，还存在“系统默认（system default）”选项，该选项使用底层中间件的默认值。对于每一项作为时长的策略，也存在“默认（default）”选项，表示未指定时长，底层中间件通常会将其解释为无限长的时长。


#### 1.2.1 Comparison to ROS 1

[26] The "history" and "depth" policies in ROS 2 combine to provide functionality akin to the queue size in ROS 1.

> [26] ROS 2 中的“历史”和“深度”策略结合起来，提供了类似于 ROS 1 中队列大小的功能。

[27] The "reliability" policy in ROS 2 is akin to the use of either UDPROS (only in `roscpp`) for "best effort", or TCPROS (ROS 1 default) for "reliable". Note however that even the reliable policy in ROS 2 is implemented using UDP, which allows for multicasting if appropriate.

> [27] ROS 2 中的“可靠性”策略类似于使用 UDPROS（仅在 `roscpp` 中）实现“尽力而为”，或使用 TCPROS（ROS 1 默认）实现“可靠”。不过请注意，ROS 2 中即使是可靠策略也是基于 UDP 实现的，这在合适的情况下允许进行多播。

[28] The "durability" policy "transient local", combined with any depth, provides functionality similar to that of "latching" publishers. The remaining policies in ROS 2 are not akin to anything that is available in ROS 1, meaning that ROS 2 is more featureful than ROS 1 in this respect. It is possible that in the future, even more QoS policies will be available in ROS 2.

> [28] “持久性”策略中的“瞬态本地”与任意深度结合，提供了类似于“锁存（latching）”发布者的功能。ROS 2 中其余的策略在 ROS 1 中没有对应的功能，这意味着 ROS 2 在这方面比 ROS 1 功能更丰富。未来 ROS 2 中可能会提供更多的 QoS 策略。


### 1.3 QoS profiles

[29] Profiles allow developers to focus on their applications without worrying about every QoS setting possible. A QoS profile defines a set of policies that are expected to go well together for a particular use case.

> [29] 配置档使开发者能够专注于自己的应用程序，而不必操心每一项可能的 QoS 设置。一个 QoS 配置档定义了一组预计能够在特定用例中良好配合的策略。

[30] The currently defined QoS profiles are:

> [30] 当前定义的 QoS 配置档有：

[31] * Default QoS settings for publishers and subscriptions

> [31] * 发布者和订阅者的默认 QoS 设置

[32] In order to make the transition from ROS 1 to ROS 2 easier, exercising a similar network behavior is desirable. By default, publishers and subscriptions in ROS 2 have "keep last" for history with a queue size of 10, "reliable" for reliability, "volatile" for durability, and "system default" for liveliness. Deadline, lifespan, and lease durations are also all set to "default".

> [32] 为了使从 ROS 1 到 ROS 2 的过渡更容易，保持类似的网络行为是可取的。默认情况下，ROS 2 中的发布者和订阅者的历史策略为“保留最近（keep last）”，队列大小为 10，可靠性为“可靠”，持久性为“易失”，活跃性为“系统默认”。截止时间、生存期和租约时长也全部设为“默认”。

[33] * Services

> [33] * 服务

[34] In the same vein as publishers and subscriptions, services are reliable. It is especially important for services to use volatile durability, as otherwise service servers that re-start may receive outdated requests. While the client is protected from receiving multiple responses, the server is not protected from side-effects of receiving the outdated requests.

> [34] 与发布者和订阅者类似，服务是可靠的。对于服务来说，使用易失持久性尤为重要，否则重启后的服务服务端可能会收到过时的请求。虽然客户端受到保护不会收到多个响应，但服务端并未受到保护，无法避免收到过时请求带来的副作用。

[35] * Sensor data

> [35] * 传感器数据

[36] For sensor data, in most cases it's more important to receive readings in a timely fashion, rather than ensuring that all of them arrive. That is, developers want the latest samples as soon as they are captured, at the expense of maybe losing some. For that reason the sensor data profile uses best effort reliability and a smaller queue size.

> [36] 对于传感器数据而言，在大多数情况下，及时接收读数比确保所有读数都到达更重要。也就是说，开发者希望在最新样本被采集到时就尽快拿到它们，即便代价是可能会丢失其中一部分。因此，传感器数据配置档使用尽力而为的可靠性和较小的队列大小。

[37] * Parameters

> [37] * 参数

[38] Parameters in ROS 2 are based on services, and as such have a similar profile. The difference is that parameters use a much larger queue depth so that requests do not get lost when, for example, the parameter client is unable to reach the parameter service server.

> [38] ROS 2 中的参数基于服务实现，因此具有类似的配置档。不同之处在于参数使用大得多的队列深度，从而在例如参数客户端无法连接参数服务服务端时，请求也不会丢失。

[39] * System default

> [39] * 系统默认

[40] This uses the RMW implementation's default values for all of the policies. Different RMW implementations may have different defaults.

> [40] 这将对所有策略使用 RMW 实现的默认值。不同的 RMW 实现可能具有不同的默认值。

[41] [Click here](https://github.com/ros2/rmw/blob/jazzy/rmw/include/rmw/qos_profiles.h) for the specific policies in use for the above profiles. The settings in these profiles are subject to further tweaks, based on the feedback from the community.

> [41] [点击此处](https://github.com/ros2/rmw/blob/jazzy/rmw/include/rmw/qos_profiles.h)查看上述配置档所使用的具体策略。基于社区反馈，这些配置档中的设置可能会进一步微调。


### 1.4 QoS compatibilities

[42] **Note:** This section refers to publishers and subscriptions but the content applies to service servers and clients in the same manner.

> [42] **注意：** 本节讨论的是发布者和订阅者，但其内容以同样的方式适用于服务服务端和服务客户端。

[43] QoS profiles may be configured for publishers and subscriptions independently. A connection between a publisher and a subscription is only made if the pair has compatible QoS profiles.

> [43] 可以为发布者和订阅者独立配置 QoS 配置档。只有当一对发布者和订阅者具有兼容的 QoS 配置档时，它们之间才会建立连接。

[44] QoS profile compatibility is determined based on a "Request vs Offered" model. Subscriptions *request* a QoS profile that is the "minimum quality" that it is willing to accept, and publishers *offer* a QoS profile that is the "maximum quality" that it is able to provide. Connections are only made if every policy of the requested QoS profile is not more stringent than that of the offered QoS profile. Multiple subscriptions can be connected to a single publisher simultaneously even if their requested QoS profiles are different. The compatibility between a publisher and a subscription is unaffected by the presence of other publishers and subscriptions.

> [44] QoS 配置档的兼容性基于“请求与提供（Request vs Offered）”模型来确定。订阅者*请求*一个 QoS 配置档，表示它愿意接受的“最低质量”，而发布者*提供*一个 QoS 配置档，表示它能够提供的“最高质量”。只有当所请求的 QoS 配置档中的每一项策略都不比所提供的 QoS 配置档更严格时，才会建立连接。即使多个订阅者所请求的 QoS 配置档各不相同，它们也可以同时连接到同一个发布者。某个发布者与某个订阅者之间的兼容性不受其他发布者和订阅者存在与否的影响。

[45] The following tables show the compatibility of the different policy settings and the result:

> [45] 下表展示了不同策略设置的兼容性及结果：

[46] *Compatibility of reliability QoS policies:*

> [46] *可靠性 QoS 策略的兼容性：*

| Publisher | Subscription | Compatible |
|---|---|---|
| Best effort | Best effort | Yes |
| Best effort | Reliable | No |
| Reliable | Best effort | Yes |
| Reliable | Reliable | Yes |

> **表译：**

| 发布者 | 订阅者 | 是否兼容 |
|---|---|---|
| 尽力而为 | 尽力而为 | 是 |
| 尽力而为 | 可靠 | 否 |
| 可靠 | 尽力而为 | 是 |
| 可靠 | 可靠 | 是 |

[47] *Compatibility of durability QoS policies:*

> [47] *持久性 QoS 策略的兼容性：*

| Publisher | Subscription | Compatible | Result |
|---|---|---|---|
| Volatile | Volatile | Yes | New messages only |
| Volatile | Transient local | No | No communication |
| Transient local | Volatile | Yes | New messages only |
| Transient local | Transient local | Yes | New and old messages |

> **表译：**

| 发布者 | 订阅者 | 是否兼容 | 结果 |
|---|---|---|---|
| 易失 | 易失 | 是 | 仅新消息 |
| 易失 | 瞬态本地 | 否 | 无通信 |
| 瞬态本地 | 易失 | 是 | 仅新消息 |
| 瞬态本地 | 瞬态本地 | 是 | 新消息和旧消息 |

[48] To achieve a "latched" topic that is visible to late subscribers, both the publisher and subscriber must agree to use 'Transient Local'.

> [48] 要实现一个对迟到订阅者可见的“锁存”话题，发布者和订阅者双方都必须一致使用“瞬态本地”。

[49] *Compatibility of deadline QoS policies:*

> [49] *截止时间 QoS 策略的兼容性：*

[50] Assume *x* and *y* are arbitrary valid duration values.

> [50] 假设 *x* 和 *y* 是任意有效的时长值。

| Publisher | Subscription | Compatible |
|---|---|---|
| Default | Default | Yes |
| Default | *x* | No |
| *x* | Default | Yes |
| *x* | *x* | Yes |
| *x* | *y* (where *y* > *x*) | Yes |
| *x* | *y* (where *y* < *x*) | No |

> **表译：**

| 发布者 | 订阅者 | 是否兼容 |
|---|---|---|
| 默认 | 默认 | 是 |
| 默认 | *x* | 否 |
| *x* | 默认 | 是 |
| *x* | *x* | 是 |
| *x* | *y*（其中 *y* > *x*） | 是 |
| *x* | *y*（其中 *y* < *x*） | 否 |

[51] *Compatibility of liveliness QoS policies:*

> [51] *活跃性 QoS 策略的兼容性：*

| Publisher | Subscription | Compatible |
|---|---|---|
| Automatic | Automatic | Yes |
| Automatic | Manual by topic | No |
| Manual by topic | Automatic | Yes |
| Manual by topic | Manual by topic | Yes |

> **表译：**

| 发布者 | 订阅者 | 是否兼容 |
|---|---|---|
| 自动 | 自动 | 是 |
| 自动 | 按话题手动 | 否 |
| 按话题手动 | 自动 | 是 |
| 按话题手动 | 按话题手动 | 是 |

[52] *Compatibility of lease duration QoS policies:*

> [52] *租约时长 QoS 策略的兼容性：*

[53] Assume *x* and *y* are arbitrary valid duration values.

> [53] 假设 *x* 和 *y* 是任意有效的时长值。

| Publisher | Subscription | Compatible |
|---|---|---|
| Default | Default | Yes |
| Default | *x* | No |
| *x* | Default | Yes |
| *x* | *x* | Yes |
| *x* | *y* (where *y* > *x*) | Yes |
| *x* | *y* (where *y* < *x*) | No |

> **表译：**

| 发布者 | 订阅者 | 是否兼容 |
|---|---|---|
| 默认 | 默认 | 是 |
| 默认 | *x* | 否 |
| *x* | 默认 | 是 |
| *x* | *x* | 是 |
| *x* | *y*（其中 *y* > *x*） | 是 |
| *x* | *y*（其中 *y* < *x*） | 否 |

[54] In order for a connection to be made, all of the policies that affect compatibility must be compatible. For example, even if a requested and offered QoS profile pair has compatible reliability QoS policies, but they have incompatible durability QoS policies, a connection will still not be made.

> [54] 为了建立连接，所有影响兼容性的策略都必须兼容。例如，即使一对请求和提供的 QoS 配置档具有兼容的可靠性 QoS 策略，但如果它们的持久性 QoS 策略不兼容，连接仍然不会建立。

[55] When connections are not made, no messages will be passed between the publisher and subscription. There are mechanisms to detect this situation, which will be covered in a later section.

> [55] 当连接未建立时，发布者和订阅者之间不会传递任何消息。存在检测这种情况的机制，将在后面的小节中介绍。


#### 1.4.1 Comparison to ROS 1

[56] Historically in ROS 1, any publisher and subscriber with the same message type on the same topic would be connected. The possibility of incompatible requested and offered QoS profiles is something new to be aware of when using ROS 2.

> [56] 在过去的 ROS 1 中，同一话题上具有相同消息类型的任意发布者和订阅者都会建立连接。所请求和所提供的 QoS 配置档可能不兼容，这是使用 ROS 2 时需要注意的新情况。


### 1.5 QoS events

[57] Some QoS policies have possible events related to them. Developers may provide each publisher and subscription with callback functions that are triggered by these QoS events and handle them in a way they see fit, similar to how messages received on a topic are handled.

> [57] 某些 QoS 策略具有与其相关的可能事件。开发者可以为每个发布者和订阅者提供由这些 QoS 事件触发的回调函数，并以他们认为合适的方式处理它们，类似于处理在话题上收到的消息的方式。

[58] Developers may subscribe to the following QoS events that are associated with a publisher:

> [58] 开发者可以订阅与发布者关联的以下 QoS 事件：

[59] * Offered deadline missed

> [59] * 提供的截止时间未达成（Offered deadline missed）

[60] The publisher has not published a message within the expected duration that was set out by the deadline QoS policy.

> [60] 发布者未能在截止时间 QoS 策略所设定的预期时长内发布消息。

[61] * Liveliness lost

> [61] * 活跃性丢失（Liveliness lost）

[62] The publisher has failed to indicate its liveliness within the lease duration.

> [62] 发布者未能在租约时长内表明其活跃性。

[63] * Offered incompatible QoS

> [63] * 提供了不兼容的 QoS（Offered incompatible QoS）

[64] The publisher has encountered a subscription on the same topic that is requesting a QoS profile that the offered QoS profile cannot satisfy, resulting in no connection between the publisher and that subscription.

> [64] 发布者在同一话题上遇到了一个订阅者，该订阅者请求的 QoS 配置档无法被所提供的 QoS 配置档满足，从而导致发布者与该订阅者之间没有连接。

[65] Developers may subscribe to the following QoS events that are associated with a subscription:

> [65] 开发者可以订阅与订阅者关联的以下 QoS 事件：

[66] * Requested deadline missed

> [66] * 请求的截止时间未达成（Requested deadline missed）

[67] The subscription has not received a message within the expected duration that was set out by the deadline QoS policy.

> [67] 订阅者未能在截止时间 QoS 策略所设定的预期时长内收到消息。

[68] * Liveliness changed

> [68] * 活跃性已改变（Liveliness changed）

[69] The subscription has noticed that one or more publishers on the subscribed topic has failed to indicate their liveliness within the lease duration.

> [69] 订阅者注意到所订阅话题上的一个或多个发布者未能在租约时长内表明其活跃性。

[70] * Requested incompatible QoS

> [70] * 请求了不兼容的 QoS（Requested incompatible QoS）

[71] The subscription has encountered a publisher on the same topic that is offering a QoS profile that does not satisfy the requested QoS profile, resulting in no connection between the subscription and that publisher.

> [71] 订阅者在同一话题上遇到了一个发布者，该发布者提供的 QoS 配置档不满足所请求的 QoS 配置档，从而导致订阅者与该发布者之间没有连接。


### 1.6 Matched events

[72] In addition to QoS events, matched events can be generated when any publisher and subscription establishes or drops the connection between them. Developers may provide each publisher and subscription with callback functions that are triggered by matched events and handle them in a way they see fit, similar to how messages received on a topic are handled.

> [72] 除了 QoS 事件之外，当任意发布者和订阅者之间建立或断开连接时，还会生成匹配事件（matched events）。开发者可以为每个发布者和订阅者提供由匹配事件触发的回调函数，并以他们认为合适的方式处理它们，类似于处理在话题上收到的消息的方式。

[73] Developers can subscribe to this event with a publisher or a subscription.

> [73] 开发者可以使用发布者或订阅者来订阅此事件。

[74] * publisher: this event happens when it finds a subscription which matches the topic and has compatible QoS or a connected subscription is disconnected

> [74] * 发布者：当它找到一个匹配该话题且具有兼容 QoS 的订阅者，或者一个已连接的订阅者断开连接时，会发生此事件

[75] * subscription: this event happens when it finds a publisher which matches the topic and has compatible QoS or a connected publisher is disconnected

> [75] * 订阅者：当它找到一个匹配该话题且具有兼容 QoS 的发布者，或者一个已连接的发布者断开连接时，会发生此事件

[76] There are demos showing how to use the event:

> [76] 有演示程序展示了如何使用该事件：

[77] * rclcpp: [demo code](https://github.com/ros2/demos/blob/jazzy/demo_nodes_cpp/src/events/matched_event_detect.cpp)

> [77] * rclcpp：[示例代码](https://github.com/ros2/demos/blob/jazzy/demo_nodes_cpp/src/events/matched_event_detect.cpp)

[78] * rclpy: [demo code](https://github.com/ros2/demos/blob/jazzy/demo_nodes_py/demo_nodes_py/events/matched_event_detect.py)

> [78] * rclpy：[示例代码](https://github.com/ros2/demos/blob/jazzy/demo_nodes_py/demo_nodes_py/events/matched_event_detect.py)


## 2. Executors

> 原文：https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Executors.html


### 2.1 Overview

[1] Execution management in ROS 2 is handled by Executors. An Executor uses one or more threads of the underlying operating system to invoke the callbacks of subscriptions, timers, service servers, action servers, etc. on incoming messages and events. The explicit Executor class (in executor.hpp in rclcpp, in executors.py in rclpy, or in executor.h in rclc) provides more control over execution management than the spin mechanism in ROS 1, although the basic API is very similar.

> [1] ROS 2 中的执行管理由执行器负责。执行器使用底层操作系统的一个或多个线程，在有传入消息和事件时调用订阅、定时器、服务服务端、动作服务端等的回调。显式的 Executor 类（在 rclcpp 中的 executor.hpp、在 rclpy 中的 executors.py 或在 rclc 中的 executor.h 中）比 ROS 1 中的 spin 机制提供了对执行管理更多的控制，尽管基本 API 非常相似。

[2] In the following, we focus on the C++ Client Library *rclcpp*.

> [2] 在下文，我们重点关注 C++ 客户端库 *rclcpp*。


### 2.2 Basic use

[3] In the simplest case, the main thread is used for processing the incoming messages and events of a Node by calling `rclcpp::spin(..)` as follows:

> [3] 在最简单的情况下，主线程通过如下调用 `rclcpp::spin(..)` 来处理一个节点的传入消息和事件：

```cpp

 int main(int argc, char* argv[])
 {
    // Some initialization.
    rclcpp::init(argc, argv);
    ...

    // Instantiate a node.
    rclcpp::Node::SharedPtr node = ...

    // Run the executor.
    rclcpp::spin(node);

    // Shutdown and exit.
    ...
    return 0;
 }
```

> **说明：** 初始化 ROS 2 并创建节点后，调用 `rclcpp::spin` 在主线程运行执行器。

[4] The call to `spin(node)` basically expands to an instantiation and invocation of the Single-Threaded Executor, which is the simplest Executor:

> [4] 对 `spin(node)` 的调用基本上会展开为单线程执行器的实例化与调用，它是最简单的执行器：

```cpp

 rclcpp::executors::SingleThreadedExecutor executor;
 executor.add_node(node);
 executor.spin();
```

> **说明：** 显式实例化 `SingleThreadedExecutor`，添加节点并调用 `spin()` 开始调度回调。

[5] By invoking `spin()` of the Executor instance, the current thread starts querying the rcl and middleware layers for incoming messages and other events and calls the corresponding callback functions until the node shuts down. In order not to counteract the QoS settings of the middleware, an incoming message is not stored in a queue on the Client Library layer but kept in the middleware until it is taken for processing by a callback function. (This is a crucial difference to ROS 1.) A *wait set* is used to inform the Executor about available messages on the middleware layer, with one binary flag per queue. The *wait set* is also used to detect when timers expire.

> [5] 通过调用执行器实例的 `spin()`，当前线程开始向 rcl 和中间件层查询传入消息和其他事件，并调用相应的回调函数，直到节点关闭。为了不抵消中间件的 QoS 设置，传入消息不会存储在客户端库层的队列中，而是保留在中间件中，直到被回调函数取出处理。（这是与 ROS 1 的一个关键区别。）一个*等待集（wait set）*用于向执行器通知中间件层上的可用消息，每个队列对应一个二值标志。该*等待集*也用于检测定时器何时到期。

[6] The Single-Threaded Executor is also used by the container process for [components](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Composition.html), i.e. in all cases where nodes are created and executed without an explicit main function.

> [6] 组件（components）的容器进程也使用单线程执行器，即在所有没有显式 main 函数而创建并执行节点的情况下均是如此。


### 2.3 Types of Executors

[7] Currently, rclcpp provides three Executor types, derived from a shared parent class:

> [7] 目前，rclcpp 提供了三种派生自同一个共享父类的执行器类型：

> 原文此处是一张 Graphviz 类继承图（`Executor` 为父类，`SingleThreadedExecutor`、`MultiThreadedExecutor`、`StaticSingleThreadedExecutor` 都从它派生）。源如下，不翻译：

```text
digraph Flatland {
    Executor -> SingleThreadedExecutor [dir = back, arrowtail = empty];
    Executor -> MultiThreadedExecutor [dir = back, arrowtail = empty];
    Executor -> StaticSingleThreadedExecutor [dir = back, arrowtail = empty];
    Executor  [shape=polygon,sides=4];
    SingleThreadedExecutor  [shape=polygon,sides=4];
    MultiThreadedExecutor  [shape=polygon,sides=4];
    StaticSingleThreadedExecutor  [shape=polygon,sides=4];
}
```

[11] The *Multi-Threaded Executor* creates a configurable number of threads to allow for processing multiple messages or events in parallel. The *Static Single-Threaded Executor* optimizes the runtime costs for scanning the structure of a node in terms of subscriptions, timers, service servers, action servers, etc. It performs this scan only once when the node is added, while the other two executors regularly scan for such changes. Therefore, the Static Single-Threaded Executor should be used only with nodes that create all subscriptions, timers, etc. during initialization.

> [11] *多线程执行器*创建可配置数量的线程，以允许并行处理多条消息或事件。*静态单线程执行器*优化了在订阅、定时器、服务服务端、动作服务端等方面扫描节点结构的运行时开销。它仅在添加节点时执行一次该扫描，而另两种执行器会定期扫描此类变化。因此，静态单线程执行器只应用于在初始化期间就创建好所有订阅、定时器等的节点。

[12] All three executors can be used with multiple nodes by calling `add_node(..)` for each node.

> [12] 通过为每个节点调用 `add_node(..)`，这三种执行器都可以用于多个节点。

```cpp

 rclcpp::Node::SharedPtr node1 = ...
 rclcpp::Node::SharedPtr node2 = ...
 rclcpp::Node::SharedPtr node3 = ...

 rclcpp::executors::StaticSingleThreadedExecutor executor;
 executor.add_node(node1);
 executor.add_node(node2);
 executor.add_node(node3);
 executor.spin();
```

> **说明：** 将三个节点添加到同一个 `StaticSingleThreadedExecutor` 并调用 `spin()` 统一服务。

[13] In the above example, the one thread of a Static Single-Threaded Executor is used to serve three nodes together. In case of a Multi-Threaded Executor, the actual parallelism depends on the callback groups.

> [13] 在上面的示例中，静态单线程执行器的那一个线程被用来同时服务三个节点。在多线程执行器的情况下，实际的并行度取决于回调组。


### 2.4 Callback groups

[14] ROS 2 allows organizing the callbacks of a node in groups. In rclcpp, such a *callback group* can be created by the `create_callback_group` function of the Node class. In rclpy, the same is done by calling the constructor of the specific callback group type. The callback group must be stored throughout execution of the node (e.g. as a class member), or otherwise the executor won't be able to trigger the callbacks. Then, this callback group can be specified when creating a subscription, timer, etc. - for example by the subscription options:

> [14] ROS 2 允许将节点的回调组织成组。在 rclcpp 中，此类*回调组*可以通过 Node 类的 `create_callback_group` 函数来创建。在 rclpy 中，同样的操作是通过调用特定回调组类型的构造函数来完成的。回调组必须在节点的整个执行期间一直保存（例如作为类成员），否则执行器将无法触发这些回调。然后，在创建订阅、定时器等时可以指定该回调组——例如通过订阅选项：

```cpp
      my_callback_group = create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive);

      rclcpp::SubscriptionOptions options;
      options.callback_group = my_callback_group;

      my_subscription = create_subscription<Int32>("/topic", rclcpp::SensorDataQoS(),
                                                   callback, options);
```

> **说明：** 在 rclcpp 中创建互斥回调组并通过 `SubscriptionOptions` 绑定到 `/topic` 订阅。

```python
my_callback_group = MutuallyExclusiveCallbackGroup()
my_subscription = self.create_subscription(Int32, "/topic", self.callback, qos_profile=1,
                                           callback_group=my_callback_group)
```

> **说明：** 在 rclpy 中实例化 `MutuallyExclusiveCallbackGroup` 并传入 `/topic` 订阅。

[15] All subscriptions, timers, etc. that are created without the indication of a callback group are assigned to the *default callback group*. The default callback group can be queried via `NodeBaseInterface::get_default_callback_group()` in rclcpp and by `Node.default_callback_group` in rclpy.

> [15] 所有在创建时未指定回调组的订阅、定时器等，都会被分配到*默认回调组*。默认回调组在 rclcpp 中可通过 `NodeBaseInterface::get_default_callback_group()` 查询，在 rclpy 中可通过 `Node.default_callback_group` 查询。

[16] There are two types of callback groups, where the type has to be specified at instantiation time:

> [16] 回调组有两种类型，必须在实例化时指定其类型：

[17] * *Mutually exclusive:* Callbacks of this group must not be executed in parallel.

> [17] * *互斥：* 该组内的回调不得并行执行。

[18] * *Reentrant:* Callbacks of this group may be executed in parallel.

> [18] * *可重入：* 该组内的回调可以并行执行。

[19] Callbacks of different callback groups may always be executed in parallel. The Multi-Threaded Executor uses its threads as a pool to process as many callbacks as possible in parallel according to these conditions. For tips on how to use callback groups efficiently, see [Using Callback Groups](https://docs.ros.org/en/jazzy/How-To-Guides/Using-callback-groups.html).

> [19] 不同回调组中的回调始终可以并行执行。多线程执行器将其线程用作线程池，以根据这些条件尽可能多地并行处理回调。有关如何高效使用回调组的技巧，请参阅[使用回调组](https://docs.ros.org/en/jazzy/How-To-Guides/Using-callback-groups.html)。

[20] The Executor base class in rclcpp also has the function `add_callback_group(..)`, which allows distributing callback groups to different Executors. By configuring the underlying threads using the operating system scheduler, specific callbacks can be prioritized over other callbacks. For example, the subscriptions and timers of a control loop can be prioritized over all other subscriptions and standard services of a node. The examples_rclcpp_cbg_executor package provides a demo of this mechanism.

> [20] rclcpp 中的 Executor 基类还具有 `add_callback_group(..)` 函数，它允许将回调组分配给不同的执行器。通过使用操作系统调度器配置底层线程，可以使特定回调优先于其他回调执行。例如，可以让控制回路的订阅和定时器优先于节点的所有其他订阅和标准服务。examples_rclcpp_cbg_executor 包提供了这一机制的演示。


### 2.5 Scheduling semantics

[21] If the processing time of the callbacks is shorter than the period with which messages and events occur, the Executor basically processes them in FIFO order. However, if the processing time of some callbacks is longer, messages and events will be queued on the lower layers of the stack. The wait set mechanism reports only very little information about these queues to the Executor. In detail, it only reports whether there are any messages for a certain topic or not. The Executor uses this information to process the messages (including services and actions) in a round-robin fashion - but not in FIFO order. The following flow diagram visualizes this scheduling semantics.

> [21] 如果回调的处理时间短于消息和事件发生的周期，执行器基本上会按 FIFO 顺序处理它们。但是，如果某些回调的处理时间更长，消息和事件就会在协议栈的较低层排队。等待集机制只向执行器报告关于这些队列的极少信息。具体来说，它只报告某个话题是否存在任何消息。执行器利用这一信息以轮询（round-robin）方式处理消息（包括服务和动作）——而不是按 FIFO 顺序。下面的流程图直观展示了这种调度语义。

[22] This semantics was first described in a paper by Casini et al. at ECRTS 2019. (Note: The paper also explains that timer events are prioritized over all other messages. This prioritization was removed in Eloquent.)

> [22] 这一语义最早由 Casini 等人在 ECRTS 2019 发表的论文中描述。（注：该论文还说明定时器事件优先于所有其他消息。这种优先级在 Eloquent 中已被移除。）


### 2.6 Outlook

[23] While the three Executors of rclcpp work well for most applications, there are some issues that make them not suitable for real-time applications, which require well-defined execution times, determinism, and custom control over the execution order. Here is a summary of some of these issues:

> [23] 尽管 rclcpp 的三种执行器在大多数应用中表现良好，但存在一些问题使其不适用于实时应用，因为实时应用需要明确定义的执行时间、确定性以及对执行顺序的自定义控制。以下是其中一些问题的总结：

[24] 1. Complex and mixed scheduling semantics. Ideally you want well defined scheduling semantics to perform a formal timing analysis.

> [24] 1. 复杂且混合的调度语义。理想情况下，你会希望有明确定义的调度语义以执行形式化的时序分析。

[25] 2. Callbacks may suffer from priority inversion. Higher priority callbacks may be blocked by lower priority callbacks.

> [25] 2. 回调可能会遭遇优先级反转。高优先级回调可能会被低优先级回调阻塞。

[26] 3. No explicit control over the callbacks execution order.

> [26] 3. 对回调执行顺序没有显式控制。

[27] 4. No built-in control over triggering for specific topics.

> [27] 4. 对特定话题的触发没有内置控制。

[28] Additionally, the executor overhead in terms of CPU and memory usage is considerable. The Static Single-Threaded Executor reduces this overhead greatly but it might not be enough for some applications.

> [28] 此外，执行器在 CPU 和内存使用方面的开销相当可观。静态单线程执行器大幅降低了这种开销，但对于某些应用可能仍不够。

[29] These issues have been partially addressed by the following developments:

> [29] 以下进展部分解决了这些问题：

[30] * rclcpp WaitSet: The `WaitSet` class of rclcpp allows waiting directly on subscriptions, timers, service servers, action servers, etc. instead of using an Executor. It can be used to implement deterministic, user-defined processing sequences, possibly processing multiple messages from different subscriptions together. The examples_rclcpp_wait_set package provides several examples for the use of this user-level wait set mechanism.

> [30] * rclcpp WaitSet：rclcpp 的 `WaitSet` 类允许直接等待订阅、定时器、服务服务端、动作服务端等，而无需使用执行器。它可用于实现确定性的、用户自定义的处理序列，还可以同时处理来自不同订阅的多条消息。examples_rclcpp_wait_set 包提供了使用这种用户级等待集机制的几个示例。

[31] * rclc Executor: This Executor from the C Client Library *rclc*, developed for micro-ROS, gives the user fine-grained control over the execution order of callbacks and allows for custom trigger conditions to activate callbacks. Furthermore, it implements ideas of the Logical Execution Time (LET) semantics.

> [31] * rclc Executor：来自 C 客户端库 *rclc* 的这一执行器（为 micro-ROS 开发）为用户提供对回调执行顺序的细粒度控制，并允许使用自定义触发条件来激活回调。此外，它还实现了逻辑执行时间（LET）语义的思想。


### 2.7 Further information

[32] * Michael Pöhnl et al.: "ROS 2 Executor: How to make it efficient, real-time and deterministic?". Workshop at ROS World 2021. Virtual event. 19 October 2021.

> [32] * Michael Pöhnl 等人：“ROS 2 Executor: How to make it efficient, real-time and deterministic?”。ROS World 2021 研讨会。线上活动。2021 年 10 月 19 日。

[33] * Ralph Lange: "Advanced Execution Management with ROS 2". ROS Industrial Conference. Virtual event. 16 December 2020.

> [33] * Ralph Lange：“Advanced Execution Management with ROS 2”。ROS Industrial Conference。线上活动。2020 年 12 月 16 日。

[34] * Daniel Casini, Tobias Blass, Ingo Lütkebohle, and Björn Brandenburg: "Response-Time Analysis of ROS 2 Processing Chains under Reservation-Based Scheduling", Proceedings of 31st ECRTS 2019, Stuttgart, Germany, July 2019.

> [34] * Daniel Casini、Tobias Blass、Ingo Lütkebohle 与 Björn Brandenburg：“Response-Time Analysis of ROS 2 Processing Chains under Reservation-Based Scheduling”，第 31 届 ECRTS 2019 会议论文集，德国斯图加特，2019 年 7 月。
