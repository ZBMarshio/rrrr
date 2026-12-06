# MR W03 第二章选读双语对照（Modern Robotics, 2nd preprint）

> 原文：`/home/m/桌面/rrrr/MR-v2.pdf`（Chapter 2: `2.2` 自由度核心、`2.3.1` 位形空间拓扑、`2.5` 任务空间与工作空间；服务讲义 [KIN-03](KIN-03_关节空间工作空间与限位.md)）
>
> 读法：先读英文原文自己理解，卡住再看紧跟的 `> [n]` 中文译文；`[n]` 为块号（`[1]`–`[35]`），与同目录 [MR_W03_Ch2_英文骨架.md](MR_W03_Ch2_英文骨架.md) 一一对应。
>
> - `> **表译：**` 后紧跟对应英文表格的逐格直译（保持行列结构不变）。

## 2.2 Degrees of Freedom of a Robot

[1] Consider once again the door example of Figure 2.1(a), consisting of a single rigid body connected to a wall by a hinge joint. From the previous section we know that the door has only one degree of freedom, conveniently represented by the hinge joint angle $\theta$. Without the hinge joint, the door would be free to move in three-dimensional space and would have six degrees of freedom. By connecting the door to the wall via the hinge joint, five independent constraints are imposed on the motion of the door, leaving only one independent coordinate ($\theta$). Alternatively, the door can be viewed from above and regarded as a planar body, which has three degrees of freedom. The hinge joint then imposes two independent constraints, again leaving only one independent coordinate ($\theta$). The door's C-space is represented by some range in the interval $[0, 2\pi)$ over which $\theta$ is allowed to vary.

> [1] 再次考虑图 2.1(a) 中门的例子，它由一个通过铰链关节连接到墙上的单个刚体组成。从上一节我们知道，这扇门只有一个自由度，可以方便地用铰链关节角 $\theta$ 来表示。如果没有铰链关节，门就能在三维空间中自由运动，从而具有六个自由度。通过铰链关节将门连接到墙上，对门的运动施加了五个独立约束，只留下一个独立坐标（$\theta$）。或者，也可以从上方观察这扇门，将其视为具有三个自由度的平面物体。此时铰链关节施加两个独立约束，同样只留下一个独立坐标（$\theta$）。门的 C-空间由区间 $[0, 2\pi)$ 内允许 $\theta$ 变化的某个范围表示。

[2] In both cases the joints constrain the motion of the rigid body, thus reducing the overall degrees of freedom. This observation suggests a formula for determining the number of degrees of freedom of a robot, simply by counting the number of rigid bodies and joints. In this section we derive precisely such a formula, called **Grübler's formula**, for determining the number of degrees of freedom of planar and spatial robots.

> [2] 在这两种情况下，关节都约束了刚体的运动，从而减少了总自由度。这一观察提示了一个通过简单计数刚体和关节数量来确定机器人自由度数的公式。在本节中，我们正是要推导这样一个被称为**Grübler 公式**的公式，用于确定平面和空间机器人的自由度数。

### 2.2.1 Robot Joints

> 〔原文此处有图：Figure 2.3 — Typical robot joints（Revolute R, Prismatic P, Helical H, Cylindrical C, Universal U, Spherical S）〕

[3] Figure 2.3 illustrates the basic joints found in typical robots. Every joint connects exactly two links; joints that simultaneously connect three or more links are not allowed. The **revolute joint** (R), also called a hinge joint, allows rotational motion about the joint axis. The **prismatic joint** (P), also called a sliding or linear joint, allows translational (or rectilinear) motion along the direction of the joint axis. The **helical joint** (H), also called a screw joint, allows simultaneous rotation and translation about a screw axis. Revolute, prismatic, and helical joints all have one degree of freedom.

> [3] 图 2.3 展示了典型机器人中常见的基本关节。每个关节恰好连接两个连杆；不允许同时连接三个或更多连杆的关节。**转动关节**（R），也称为铰链关节，允许绕关节轴的旋转运动。**移动关节**（P），也称为滑动或直线关节，允许沿关节轴方向的平移（或直线）运动。**螺旋关节**（H），也称为丝杠关节，允许绕螺旋轴同时进行旋转和平移。转动关节、移动关节和螺旋关节都具有一个自由度。

[4] Joints can also have multiple degrees of freedom. The **cylindrical joint** (C) has two degrees of freedom and allows independent translations and rotations about a single fixed joint axis. The **universal joint** (U) is another two-degree-of-freedom joint that consists of a pair of revolute joints arranged so that their joint axes are orthogonal. The **spherical joint** (S), also called a ball-and-socket joint, has three degrees of freedom and functions much like our shoulder joint.

> [4] 关节也可以具有多个自由度。**圆柱关节**（C）具有两个自由度，允许绕单个固定关节轴进行独立的平移和旋转。**万向节**（U）是另一种两自由度关节，由一对转动关节以关节轴相互正交的方式布置而成。**球面关节**（S），也称为球窝关节，具有三个自由度，其功能与我们的肩关节非常相似。

[5] A joint can be viewed as providing freedoms to allow one rigid body to move relative to another. It can also be viewed as providing constraints on the possible motions of the two rigid bodies it connects. For example, a revolute joint can be viewed as allowing one freedom of motion between two rigid bodies in space, or it can be viewed as providing five constraints on the motion of one rigid body relative to the other. Generalizing, the number of degrees of freedom of a rigid body (three for planar bodies and six for spatial bodies) minus the number of constraints provided by a joint must equal the number of freedoms provided by that joint.

> [5] 关节可以被看作提供自由度，以允许一个刚体相对于另一个刚体运动。它也可以被看作对其所连接的两个刚体的可能运动施加约束。例如，转动关节既可以被看作允许空间中两个刚体之间具有一个运动自由度，也可以被看作对一个刚体相对于另一个刚体的运动施加五个约束。推广而言，一个刚体的自由度数（平面刚体为三，空间刚体为六）减去一个关节提供的约束数，必定等于该关节提供的自由度数。

[6] The freedoms and constraints provided by the various joint types are summarized in Table 2.1.

> [6] 各种关节类型所提供的自由度数与约束数汇总于表 2.1。

TABLE1: Table 2.1 — The number of degrees of freedom $f$ and constraints $c$ provided by common joints.

| Joint type | dof $f$ | Constraints $c$ between two planar rigid bodies | Constraints $c$ between two spatial rigid bodies |
|---|---|---|---|
| Revolute (R) | 1 | 2 | 5 |
| Prismatic (P) | 1 | 2 | 5 |
| Helical (H) | 1 | N/A | 5 |
| Cylindrical (C) | 2 | N/A | 4 |
| Universal (U) | 2 | N/A | 4 |
| Spherical (S) | 3 | N/A | 3 |

> **表译：** 表 2.1 — 常见关节提供的自由度数 $f$ 与约束数 $c$。

| 关节类型 | 自由度 $f$ | 两个平面刚体之间的约束数 $c$ | 两个空间刚体之间的约束数 $c$ |
|---|---|---|---|
| 转动关节 (R) | 1 | 2 | 5 |
| 移动关节 (P) | 1 | 2 | 5 |
| 螺旋关节 (H) | 1 | N/A | 5 |
| 圆柱关节 (C) | 2 | N/A | 4 |
| 万向节 (U) | 2 | N/A | 4 |
| 球面关节 (S) | 3 | N/A | 3 |

### 2.2.2 Grübler's Formula

[7] The number of degrees of freedom of a mechanism with links and joints can be calculated using **Grübler's formula**, which is an expression of Equation (2.3).

> [7] 包含连杆和关节的机构的自由度数可以使用 **Grübler 公式** 来计算，它是式 (2.3) 的一种表达式。

[8] **Proposition 2.2.** *Consider a mechanism consisting of $N$ links, where ground is also regarded as a link. Let $J$ be the number of joints, $m$ be the number of degrees of freedom of a rigid body ($m = 3$ for planar mechanisms and $m = 6$ for spatial mechanisms), $f_i$ be the number of freedoms provided by joint $i$, and $c_i$ be the number of constraints provided by joint $i$, where $f_i + c_i = m$ for all $i$. Then Grübler's formula for the number of degrees of freedom of the robot is*

$$
\mathrm{dof} = \underbrace{m(N - 1)}_{\text{rigid body freedoms}} - \underbrace{\sum_{i=1}^{J} c_i}_{\text{joint constraints}} = m(N - 1) - \sum_{i=1}^{J} (m - f_i) = m(N - 1 - J) + \sum_{i=1}^{J} f_i. \tag{2.4}
$$

> [8] **命题 2.2** *考虑一个由 $N$ 个连杆组成的机构，其中机架（地面）也被视为一个连杆。设 $J$ 为关节数，$m$ 为一个刚体的自由度数（平面机构为 $m = 3$，空间机构为 $m = 6$），$f_i$ 为关节 $i$ 提供的自由度数，$c_i$ 为关节 $i$ 提供的约束数，其中对所有 $i$ 都有 $f_i + c_i = m$。那么关于机器人自由度数的 Grübler 公式为*
>
> $$
> \mathrm{dof} = \underbrace{m(N - 1)}_{\text{rigid body freedoms}} - \underbrace{\sum_{i=1}^{J} c_i}_{\text{joint constraints}} = m(N - 1) - \sum_{i=1}^{J} (m - f_i) = m(N - 1 - J) + \sum_{i=1}^{J} f_i. \tag{2.4}
> $$

[9] *This formula holds in "generic" cases, but it fails under certain configurations of the links and joints, such as when the joint constraints are not independent.*

> [9] *该公式在“一般”情况下成立，但在连杆和关节的某些位形下会失效，例如当关节约束彼此不独立时。*

[10] Below we apply Grübler's formula to several planar and spatial mechanisms. We distinguish between two types of mechanism: **open-chain mechanisms** (also known as **serial mechanisms**) and **closed-chain mechanisms**. A closed-chain mechanism is any mechanism that has a closed loop. A person standing with both feet on the ground is an example of a closed-chain mechanism, since a closed loop can be traced from the ground, through the right leg, through the waist, through the left leg, and back to ground (recall that the ground itself is a link). An open-chain mechanism is any mechanism without a closed loop; an example is your arm when your hand is allowed to move freely in space.

> [10] 下面我们将 Grübler 公式应用于若干平面和空间机构。我们区分两类机构：**开链机构**（也称为**串联机构**）和**闭链机构**。闭链机构是指任何具有闭合回路的机构。双脚站在地面上的人就是闭链机构的一个例子，因为可以从地面出发，经过右腿、经过腰部、经过左腿，再回到地面描出一条闭合回路（回想一下地面本身也是一个连杆）。开链机构是指任何没有闭合回路的机构；一个例子是当你的手被允许在空间中自由移动时你的手臂。

> 〔原文此处有图：Figure 2.5(a) — $k$-link planar serial chain〕

[11] **Example 2.4 (Open-chain planar serial mechanism).** Let us now apply Grübler's formula to a classical planar serial chain. The $k$-link planar serial chain of revolute joints in Figure 2.5(a) (called a $k\text{R}$ robot for its $k$ revolute joints) has $N = k + 1$ links ($k$ links plus ground), and $J = k$ joints, and, since all the joints are revolute, $f_i = 1$ for all $i$. Therefore, $\mathrm{dof} = 3((k + 1) - 1 - k) + k = k$, as expected.

> [11] **例 2.4（开链平面串联机构）** 现在让我们将 Grübler 公式应用于一个经典的平面串联链。图 2.5(a) 中由转动关节组成的 $k$ 连杆平面串联链（因其有 $k$ 个转动关节而被称为 $k\text{R}$ 机器人）有 $N = k + 1$ 个连杆（$k$ 个连杆加上机架），以及 $J = k$ 个关节，并且由于所有关节都是转动关节，对所有 $i$ 都有 $f_i = 1$。因此，$\mathrm{dof} = 3((k + 1) - 1 - k) + k = k$，与预期一致。

> 〔编者注：原文 Examples 2.3、2.4 后半及 2.5–2.8 为四连杆、曲柄滑块、五/六连杆、Delta 及 Stewart–Gough 等闭链机构示例，按 W03 开链机械臂主线略去。〕

## 2.3 Configuration Space: Topology and Representation

### 2.3.1 Configuration Space Topology

[12] Until now we have been focusing on one important aspect of a robot's C-space — its dimension, or the number of degrees of freedom. However, the *shape* of the space is also important.

> [12] 到目前为止，我们一直关注机器人 C-空间的一个重要方面——它的维数，即自由度数。然而，该空间的*形状*也同样重要。

[13] Consider a point moving on the surface of a sphere. The point's C-space is two dimensional, as the configuration can be described by two coordinates, latitude and longitude. As another example, a point moving on a plane also has a two-dimensional C-space, with coordinates $(x, y)$. While both a plane and the surface of a sphere are two dimensional, clearly they do not have the same shape — the plane extends infinitely while the sphere wraps around.

> [13] 考虑一个在球面上运动的质点。该点的 C-空间是二维的，因为其位形可以由两个坐标——纬度和经度——来描述。再举一个例子，在平面上运动的质点也具有二维 C-空间，其坐标为 $(x, y)$。虽然平面和球面都是二维的，但它们显然不具有相同的形状——平面无限延伸，而球面首尾相连闭合。

[14] Unlike the plane, a larger sphere has the same shape as the original sphere, in that it wraps around in the same way. Only its size is different. For that matter, an oval-shaped American football also wraps around similarly to a sphere. The only difference between a football and a sphere is that the football has been stretched in one direction.

> [14] 与平面不同，一个更大的球面与原来的球面具有相同的形状，因为它们以相同的方式闭合卷绕。只有它的大小不同。就此而言，椭圆形的美式橄榄球也以类似于球面的方式闭合。橄榄球和球面之间唯一的区别在于橄榄球在一个方向上被拉伸了。

[15] The idea that the two-dimensional surfaces of a small sphere, a large sphere, and a football all have the same kind of shape, which is different from the shape of a plane, is expressed by the **topology** of the surfaces. We do not attempt a rigorous treatment in this book, but we say that two spaces are **topologically equivalent** if one can be continuously deformed into the other without cutting or gluing. A sphere can be deformed into a football simply by stretching, without cutting or gluing, so those two spaces are topologically equivalent. You cannot turn a sphere into a plane without cutting it, however, so a sphere and a plane are not topologically equivalent.

> [15] 小球面、大球面和橄榄球的二维表面都具有同一种形状、并且不同于平面形状这一思想，是由曲面的**拓扑**来表达的。在本书中我们不试图进行严格处理，但我们说，如果一个空间可以在不切割或粘合的情况下连续形变为另一个空间，那么这两个空间就是**拓扑等价**的。球面只需通过拉伸而不切割或粘合就能形变为橄榄球，因此这两个空间是拓扑等价的。然而，如果不切割球面就无法将其变成平面，因此球面和平面不是拓扑等价的。

> 〔原文此处有图：Figure 2.9 — An open interval $(a, b)$ deformed to an open semicircle and stretched to the real line〕

[16] Topologically distinct one-dimensional spaces include the circle, the line, and a closed interval of the line. The circle is written mathematically as $S$ or $S^1$, a one-dimensional "sphere." The line can be written as $\mathbb{E}$ or $\mathbb{E}^1$, indicating a one-dimensional Euclidean (or "flat") space. Since a point in $\mathbb{E}^1$ is usually represented by a real number (after choosing an origin and a length scale), it is often written as $\mathbb{R}$ or $\mathbb{R}^1$ instead. A closed interval of the line, which contains its endpoints, can be written $[a, b] \subset \mathbb{R}^1$. (An open interval $(a, b)$ does not include the endpoints $a$ and $b$ and is topologically equivalent to a line, since the open interval can be stretched to a line, as shown in Figure 2.9. A closed interval is not topologically equivalent to a line, since a line does not contain endpoints.)

> [16] 拓扑上互不相同的一维空间包括圆周、直线以及直线的闭区间。圆周在数学上写为 $S$ 或 $S^1$，即一维“球面”。直线可以写为 $\mathbb{E}$ 或 $\mathbb{E}^1$，表示一维欧几里得（或“平坦”）空间。由于 $\mathbb{E}^1$ 中的点通常用实数表示（在选定原点和长度尺度之后），它也常改写为 $\mathbb{R}$ 或 $\mathbb{R}^1$。直线的闭区间包含其端点，可写为 $[a, b] \subset \mathbb{R}^1$。（开区间 $(a, b)$ 不包含端点 $a$ 和 $b$，并且与直线拓扑等价，因为开区间可以拉伸成一条直线，如图 2.9 所示。闭区间与直线不是拓扑等价的，因为直线不包含端点。）

[17] In higher dimensions, $\mathbb{R}^n$ is the $n$-dimensional Euclidean space and $S^n$ is the $n$-dimensional surface of a sphere in $(n + 1)$-dimensional space. For example, $S^2$ is the two-dimensional surface of a sphere in three-dimensional space.

> [17] 在更高维中，$\mathbb{R}^n$ 是 $n$ 维欧几里得空间，而 $S^n$ 是 $(n + 1)$ 维空间中的 $n$ 维球面。例如，$S^2$ 是三维空间中的二维球面。

[18] Note that the topology of a space is a fundamental property of the space itself and *is independent of how we choose coordinates to represent points in the space*. For example, to represent a point on a circle, we could refer to the point by the angle $\theta$ from the center of the circle to the point, relative to a chosen zero angle. Or, we could choose a reference frame with its origin at the center of the circle and represent the point by the two coordinates $(x, y)$ subject to the constraint $x^2 + y^2 = 1$. No matter what our choice of coordinates is, the space itself does not change.

> [18] 请注意，空间的拓扑是空间本身的基本性质，且*与我们如何选择坐标来表示空间中的点无关*。例如，为了表示圆周上的一个点，我们可以用从圆心指向该点、相对于选定零角度的角度 $\theta$ 来指代该点。或者，我们也可以选择一个原点位于圆心处的参考坐标系，并用受约束 $x^2 + y^2 = 1$ 的两个坐标 $(x, y)$ 来表示该点。无论我们如何选择坐标，空间本身都不会改变。

[19] Some C-spaces can be expressed as the **Cartesian product** of two or more spaces of lower dimension; that is, points in such a C-space can be represented as the union of the representations of points in the lower-dimensional spaces. For example:

> [19] 某些 C-空间可以表示为两个或更多低维空间的**笛卡尔积**；也就是说，此类 C-空间中的点可以表示为低维空间中点的表示的组合。例如：

[20] - The C-space of a rigid body in the plane can be written as $\mathbb{R}^2 \times S^1$, since the configuration can be represented as the concatenation of the coordinates $(x, y)$ representing $\mathbb{R}^2$ and an angle $\theta$ representing $S^1$.

> [20] - 平面中刚体的 C-空间可以写为 $\mathbb{R}^2 \times S^1$，因为其位形可以表示为表示 $\mathbb{R}^2$ 的坐标 $(x, y)$ 与表示 $S^1$ 的角度 $\theta$ 的拼接。

[21] - The C-space of a PR robot arm can be written $\mathbb{R}^1 \times S^1$. (We will occasionally ignore joint limits, i.e., bounds on the travel of the joints, when expressing the topology of the C-space; with joint limits, the C-space is the Cartesian product of two closed intervals of the line.)

> [21] - PR 机械臂的 C-空间可以写为 $\mathbb{R}^1 \times S^1$。（在表达 C-空间的拓扑时，我们有时会忽略关节限位，即关节行程的界限；若考虑关节限位，C-空间则是两条直线闭区间的笛卡尔积。）

[22] - The C-space of a 2R robot arm can be written $S^1 \times S^1 = T^2$, where $T^n$ is the $n$-dimensional surface of a torus in an $(n + 1)$-dimensional space. (See Table 2.2.) Note that $S^1 \times S^1 \times \cdots \times S^1$ ($n$ copies of $S^1$) is equal to $T^n$, not $S^n$; for example, a sphere $S^2$ is not topologically equivalent to a torus $T^2$.

> [22] - 2R 机械臂的 C-空间可以写为 $S^1 \times S^1 = T^2$，其中 $T^n$ 是 $(n + 1)$ 维空间中环面的 $n$ 维表面。（参见表 2.2。）请注意，$S^1 \times S^1 \times \cdots \times S^1$（$n$ 个 $S^1$ 的乘积）等于 $T^n$，而不是 $S^n$；例如，球面 $S^2$ 与环面 $T^2$ 不是拓扑等价的。

[23] - The C-space of a planar rigid body (e.g., the chassis of a mobile robot) with a 2R robot arm can be written as $\mathbb{R}^2 \times S^1 \times T^2 = \mathbb{R}^2 \times T^3$.

> [23] - 带有 2R 机械臂的平面刚体（例如移动机器人的底盘）的 C-空间可以写为 $\mathbb{R}^2 \times S^1 \times T^2 = \mathbb{R}^2 \times T^3$。

[24] - As we saw in Section 2.1 when we counted the degrees of freedom of a rigid body in three dimensions, the configuration of a rigid body can be described by a point in $\mathbb{R}^3$, plus a point on a two-dimensional sphere $S^2$, plus a point on a one-dimensional circle $S^1$, giving a total C-space of $\mathbb{R}^3 \times S^2 \times S^1$.

> [24] - 正如我们在第 2.1 节统计三维空间中刚体的自由度数时所看到的，刚体的位形可以由 $\mathbb{R}^3$ 中的一个点、加上二维球面 $S^2$ 上的一个点、再加上一维圆周 $S^1$ 上的一个点来描述，从而得到总 C-空间为 $\mathbb{R}^3 \times S^2 \times S^1$。

## 2.5 Task Space and Workspace

[25] We now introduce two more concepts relating to the configuration of a robot: the task space and the workspace. Both relate to the configuration of the end-effector of a robot, not to the configuration of the entire robot.

> [25] 我们现在再引入两个与机器人位形相关的概念：任务空间和工作空间。两者都与机器人末端执行器的位形有关，而不是与整个机器人的位形有关。

[26] The **task space** is a space in which the robot's task can be naturally expressed. For example, if the robot's task is to plot with a pen on a piece of paper, the task space would be $\mathbb{R}^2$. If the task is to manipulate a rigid body, a natural representation of the task space is the C-space of a rigid body, representing the position and orientation of a frame attached to the robot's end-effector. This is the default representation of task space. The decision of how to define the task space is driven by the task, independently of the robot.

> [26] **任务空间**是能够自然表达机器人任务的空间。例如，如果机器人的任务是用笔在一张纸上绘图，那么任务空间就是 $\mathbb{R}^2$。如果任务是操纵一个刚体，任务空间的一个自然表示就是刚体的 C-空间，表示固连在机器人末端执行器上的坐标系的位置和朝向。这是任务空间的默认表示。如何定义任务空间的决定由任务本身驱动，独立于机器人。

[27] The **workspace** is a specification of the configurations that the end-effector of the robot can reach. The definition of the workspace is primarily driven by the robot's structure, independently of the task.

> [27] **工作空间**是对机器人末端执行器能够到达的位形的描述。工作空间的定义主要由机器人的结构驱动，独立于任务。

> 〔原文此处有图：Figure 2.12 — Examples of workspaces for various robots: (a) a planar 2R open chain; (b) a planar 3R open chain; (c) a spherical 2R open chain; (d) a 3R orienting mechanism〕

[28] Both the task space and the workspace involve a choice by the user; in particular, the user may decide that some freedoms of the end-effector (e.g., its orientation) do not need to be represented.

> [28] 任务空间和工作空间都涉及用户的选择；特别是，用户可以决定末端执行器的某些自由度（例如其朝向）不需要被表示。

[29] The task space and the workspace are distinct from the robot's C-space. A point in the task space or the workspace may be achievable by more than one robot configuration, meaning that the point is not a full specification of the robot's configuration. For example, for an open-chain robot with seven joints, the six-dof position and orientation of its end-effector does not fully specify the robot's configuration.

> [29] 任务空间和工作空间有别于机器人的 C-空间。任务空间或工作空间中的一个点可能可以通过不止一种机器人位形到达，这意味着该点并不是机器人位形的完整描述。例如，对于具有七个关节的开链机器人，其末端执行器的六自由度位置和朝向并不能完全确定机器人的位形。

[30] Some points in the task space may not be reachable at all by the robot, such as some points on a chalkboard. By definition, however, all points in the workspace are reachable by at least one configuration of the robot.

> [30] 任务空间中的某些点可能根本无法被机器人到达，例如黑板上的某些点。然而根据定义，工作空间中的所有点都至少可以被机器人的一个位形到达。

[31] Two mechanisms with different C-spaces may have the same workspace. For example, considering the end-effector to be the Cartesian tip of the robot (e.g., the location of a plotting pen) and ignoring orientations, the planar 2R open chain with links of equal length three (Figure 2.12(a)) and the planar 3R open chain with links of equal length two (Figure 2.12(b)) have the same workspace despite having different C-spaces.

> [31] 两个具有不同 C-空间的机构可能具有相同的工作空间。例如，若将末端执行器视为机器人的笛卡尔末端点（例如绘图笔的位置）并忽略朝向，各连杆等长且长度为 3 的平面 2R 开链（图 2.12(a)）与各连杆等长且长度为 2 的平面 3R 开链（图 2.12(b)）尽管 C-空间不同，却具有相同的工作空间。

[32] Two mechanisms with the same C-space may also have different workspaces. For example, taking the end-effector to be the Cartesian tip of the robot and ignoring orientations, the 2R open chain of Figure 2.12(a) has a planar disk as its workspace, while the 2R open chain of Figure 2.12(c) has the surface of a sphere as its workspace.

> [32] 两个具有相同 C-空间的机构也可能具有不同的工作空间。例如，将末端执行器取为机器人的笛卡尔末端点并忽略朝向，图 2.12(a) 的 2R 开链的工作空间是一个平面圆盘，而图 2.12(c) 的 2R 开链的工作空间是一个球面。

[33] Attaching a coordinate frame to the tip of the tool of the 3R open-chain "wrist" mechanism of Figure 2.12(d), we see that the frame can achieve any orientation by rotating the joints but the Cartesian position of the tip is always fixed. This can be seen by noting that the three joint axes always intersect at the tip. For this mechanism, we would probably define the workspace to be the three-dof space of orientations of the frame, $S^2 \times S^1$, which is different from the C-space $T^3$. The task space depends on the task; if the job is to point a laser pointer, then rotations about the axis of the laser beam are immaterial and the task space would be $S^2$, the set of directions in which the laser can point.

> [33] 在图 2.12(d) 所示 3R 开链“手腕”机构的工具末端固连一个坐标系，我们看到该坐标系可以通过转动各关节到达任意朝向，但末端的笛卡尔位置始终是固定的。这一点可以通过注意到三条关节轴始终相交于末端而看出来。对于这个机构，我们很可能会将工作空间定义为该坐标系朝向的三自由度空间 $S^2 \times S^1$，这不同于其 C-空间 $T^3$。任务空间取决于具体任务；如果工作是指向激光笔，那么绕激光束轴线的旋转是无关紧要的，于是任务空间将是 $S^2$，即激光可以指向的方向集合。

[34] **Example 2.9.** The SCARA robot of Figure 2.13 is an RRRP open chain that is widely used for tabletop pick-and-place tasks. The end-effector configuration is completely described by the four parameters $(x, y, z, \phi)$, where $(x, y, z)$ denotes the Cartesian position of the end-effector center point and $\phi$ denotes the orientation of the end-effector in the $x\text{–}y$-plane. Its task space would typically be defined as $\mathbb{R}^3 \times S^1$, and its workspace would typically be defined as the reachable points in $(x, y, z)$ Cartesian space, since all orientations $\phi \in S^1$ can be achieved at all reachable points.

> [34] **例 2.9** 图 2.13 中的 SCARA 机器人是一种 RRRP 开链，广泛用于桌面拾取与放置任务。末端执行器位形完全由四个参数 $(x, y, z, \phi)$ 描述，其中 $(x, y, z)$ 表示末端执行器中心点的笛卡尔位置，$\phi$ 表示末端执行器在 $x\text{–}y$ 平面内的朝向。其任务空间通常定义为 $\mathbb{R}^3 \times S^1$，而其工作空间通常定义为 $(x, y, z)$ 笛卡尔空间中的可达点集，因为在所有可达点处都可以实现所有朝向 $\phi \in S^1$。

> 〔原文此处有图：Figure 2.13 — SCARA robot〕

[35] **Example 2.10.** A standard 6R industrial manipulator can be adapted to spray-painting applications as shown in Figure 2.14. The paint spray nozzle attached to the tip can be regarded as the end-effector. What is important to the task is the Cartesian position of the spray nozzle, together with the direction in which the spray nozzle is pointing; rotations about the nozzle axis (which points in the direction in which paint is being sprayed) do not matter. The nozzle configuration can therefore be described by five coordinates: $(x, y, z)$ for the Cartesian position of the nozzle and spherical coordinates $(\theta, \phi)$ to describe the direction in which the nozzle is pointing. The task space can be written as $\mathbb{R}^3 \times S^2$. The workspace could be the reachable points in $\mathbb{R}^3 \times S^2$, or, to simplify visualization, the user could define the workspace to be the subset of $\mathbb{R}^3$ corresponding to the reachable Cartesian positions of the nozzle.

> [35] **例 2.10** 标准的 6R 工业机械臂可以改装用于喷漆应用，如图 2.14 所示。固连在末端的喷漆喷嘴可以被视为末端执行器。对任务重要的是喷嘴的笛卡尔位置，以及喷嘴所指向的方向；绕喷嘴轴线（指向喷漆的方向）的旋转无关紧要。因此，喷嘴位形可以用五个坐标来描述：$(x, y, z)$ 表示喷嘴的笛卡尔位置，球坐标 $(\theta, \phi)$ 描述喷嘴所指向的方向。任务空间可以写为 $\mathbb{R}^3 \times S^2$。工作空间可以是 $\mathbb{R}^3 \times S^2$ 中的可达点，或者为了简化可视化，用户可以将工作空间定义为对应于喷嘴可达笛卡尔位置的 $\mathbb{R}^3$ 子集。

> 〔原文此处有图：Figure 2.14 — A spray-painting robot〕
