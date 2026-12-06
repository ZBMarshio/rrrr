# MR W03 第二章选读英文骨架（Modern Robotics, 2nd preprint）

> 原文：`/home/m/桌面/rrrr/MR-v2.pdf`（Chapter 2: `2.2` 自由度核心、`2.3.1` 位形空间拓扑、`2.5` 任务空间与工作空间；服务讲义 [KIN-03](KIN-03_关节空间工作空间与限位.md)）
>
> 用法：原文块以 `[n]` 开头，表格记为 `TABLE1`。翻译时只需按 `[n] 中文译文` 一行一条、表格按 `TABLE1:` 交回，英文和公式不用重抄。**不要把译文写进英文块的行间，也不要改动 `[n]` 编号与 `$...$` / `$$...$$` LaTeX 公式。**

## 2.2 Degrees of Freedom of a Robot

[1] Consider once again the door example of Figure 2.1(a), consisting of a single rigid body connected to a wall by a hinge joint. From the previous section we know that the door has only one degree of freedom, conveniently represented by the hinge joint angle $\theta$. Without the hinge joint, the door would be free to move in three-dimensional space and would have six degrees of freedom. By connecting the door to the wall via the hinge joint, five independent constraints are imposed on the motion of the door, leaving only one independent coordinate ($\theta$). Alternatively, the door can be viewed from above and regarded as a planar body, which has three degrees of freedom. The hinge joint then imposes two independent constraints, again leaving only one independent coordinate ($\theta$). The door's C-space is represented by some range in the interval $[0, 2\pi)$ over which $\theta$ is allowed to vary.

[2] In both cases the joints constrain the motion of the rigid body, thus reducing the overall degrees of freedom. This observation suggests a formula for determining the number of degrees of freedom of a robot, simply by counting the number of rigid bodies and joints. In this section we derive precisely such a formula, called **Grübler's formula**, for determining the number of degrees of freedom of planar and spatial robots.

### 2.2.1 Robot Joints

> 〔原文此处有图：Figure 2.3 — Typical robot joints（Revolute R, Prismatic P, Helical H, Cylindrical C, Universal U, Spherical S）〕

[3] Figure 2.3 illustrates the basic joints found in typical robots. Every joint connects exactly two links; joints that simultaneously connect three or more links are not allowed. The **revolute joint** (R), also called a hinge joint, allows rotational motion about the joint axis. The **prismatic joint** (P), also called a sliding or linear joint, allows translational (or rectilinear) motion along the direction of the joint axis. The **helical joint** (H), also called a screw joint, allows simultaneous rotation and translation about a screw axis. Revolute, prismatic, and helical joints all have one degree of freedom.

[4] Joints can also have multiple degrees of freedom. The **cylindrical joint** (C) has two degrees of freedom and allows independent translations and rotations about a single fixed joint axis. The **universal joint** (U) is another two-degree-of-freedom joint that consists of a pair of revolute joints arranged so that their joint axes are orthogonal. The **spherical joint** (S), also called a ball-and-socket joint, has three degrees of freedom and functions much like our shoulder joint.

[5] A joint can be viewed as providing freedoms to allow one rigid body to move relative to another. It can also be viewed as providing constraints on the possible motions of the two rigid bodies it connects. For example, a revolute joint can be viewed as allowing one freedom of motion between two rigid bodies in space, or it can be viewed as providing five constraints on the motion of one rigid body relative to the other. Generalizing, the number of degrees of freedom of a rigid body (three for planar bodies and six for spatial bodies) minus the number of constraints provided by a joint must equal the number of freedoms provided by that joint.

[6] The freedoms and constraints provided by the various joint types are summarized in Table 2.1.

TABLE1: Table 2.1 — The number of degrees of freedom $f$ and constraints $c$ provided by common joints.

| Joint type | dof $f$ | Constraints $c$ between two planar rigid bodies | Constraints $c$ between two spatial rigid bodies |
|---|---|---|---|
| Revolute (R) | 1 | 2 | 5 |
| Prismatic (P) | 1 | 2 | 5 |
| Helical (H) | 1 | N/A | 5 |
| Cylindrical (C) | 2 | N/A | 4 |
| Universal (U) | 2 | N/A | 4 |
| Spherical (S) | 3 | N/A | 3 |

### 2.2.2 Grübler's Formula

[7] The number of degrees of freedom of a mechanism with links and joints can be calculated using **Grübler's formula**, which is an expression of Equation (2.3).

[8] **Proposition 2.2.** *Consider a mechanism consisting of $N$ links, where ground is also regarded as a link. Let $J$ be the number of joints, $m$ be the number of degrees of freedom of a rigid body ($m = 3$ for planar mechanisms and $m = 6$ for spatial mechanisms), $f_i$ be the number of freedoms provided by joint $i$, and $c_i$ be the number of constraints provided by joint $i$, where $f_i + c_i = m$ for all $i$. Then Grübler's formula for the number of degrees of freedom of the robot is*

$$
\mathrm{dof} = \underbrace{m(N - 1)}_{\text{rigid body freedoms}} - \underbrace{\sum_{i=1}^{J} c_i}_{\text{joint constraints}} = m(N - 1) - \sum_{i=1}^{J} (m - f_i) = m(N - 1 - J) + \sum_{i=1}^{J} f_i. \tag{2.4}
$$

[9] *This formula holds in "generic" cases, but it fails under certain configurations of the links and joints, such as when the joint constraints are not independent.*

[10] Below we apply Grübler's formula to several planar and spatial mechanisms. We distinguish between two types of mechanism: **open-chain mechanisms** (also known as **serial mechanisms**) and **closed-chain mechanisms**. A closed-chain mechanism is any mechanism that has a closed loop. A person standing with both feet on the ground is an example of a closed-chain mechanism, since a closed loop can be traced from the ground, through the right leg, through the waist, through the left leg, and back to ground (recall that the ground itself is a link). An open-chain mechanism is any mechanism without a closed loop; an example is your arm when your hand is allowed to move freely in space.

> 〔原文此处有图：Figure 2.5(a) — $k$-link planar serial chain〕

[11] **Example 2.4 (Open-chain planar serial mechanism).** Let us now apply Grübler's formula to a classical planar serial chain. The $k$-link planar serial chain of revolute joints in Figure 2.5(a) (called a $k\text{R}$ robot for its $k$ revolute joints) has $N = k + 1$ links ($k$ links plus ground), and $J = k$ joints, and, since all the joints are revolute, $f_i = 1$ for all $i$. Therefore, $\mathrm{dof} = 3((k + 1) - 1 - k) + k = k$, as expected.

> 〔编者注：原文 Examples 2.3、2.4 后半及 2.5–2.8 为四连杆、曲柄滑块、五/六连杆、Delta 及 Stewart–Gough 等闭链机构示例，按 W03 开链机械臂主线略去。〕

## 2.3 Configuration Space: Topology and Representation

### 2.3.1 Configuration Space Topology

[12] Until now we have been focusing on one important aspect of a robot's C-space — its dimension, or the number of degrees of freedom. However, the *shape* of the space is also important.

[13] Consider a point moving on the surface of a sphere. The point's C-space is two dimensional, as the configuration can be described by two coordinates, latitude and longitude. As another example, a point moving on a plane also has a two-dimensional C-space, with coordinates $(x, y)$. While both a plane and the surface of a sphere are two dimensional, clearly they do not have the same shape — the plane extends infinitely while the sphere wraps around.

[14] Unlike the plane, a larger sphere has the same shape as the original sphere, in that it wraps around in the same way. Only its size is different. For that matter, an oval-shaped American football also wraps around similarly to a sphere. The only difference between a football and a sphere is that the football has been stretched in one direction.

[15] The idea that the two-dimensional surfaces of a small sphere, a large sphere, and a football all have the same kind of shape, which is different from the shape of a plane, is expressed by the **topology** of the surfaces. We do not attempt a rigorous treatment in this book, but we say that two spaces are **topologically equivalent** if one can be continuously deformed into the other without cutting or gluing. A sphere can be deformed into a football simply by stretching, without cutting or gluing, so those two spaces are topologically equivalent. You cannot turn a sphere into a plane without cutting it, however, so a sphere and a plane are not topologically equivalent.

> 〔原文此处有图：Figure 2.9 — An open interval $(a, b)$ deformed to an open semicircle and stretched to the real line〕

[16] Topologically distinct one-dimensional spaces include the circle, the line, and a closed interval of the line. The circle is written mathematically as $S$ or $S^1$, a one-dimensional "sphere." The line can be written as $\mathbb{E}$ or $\mathbb{E}^1$, indicating a one-dimensional Euclidean (or "flat") space. Since a point in $\mathbb{E}^1$ is usually represented by a real number (after choosing an origin and a length scale), it is often written as $\mathbb{R}$ or $\mathbb{R}^1$ instead. A closed interval of the line, which contains its endpoints, can be written $[a, b] \subset \mathbb{R}^1$. (An open interval $(a, b)$ does not include the endpoints $a$ and $b$ and is topologically equivalent to a line, since the open interval can be stretched to a line, as shown in Figure 2.9. A closed interval is not topologically equivalent to a line, since a line does not contain endpoints.)

[17] In higher dimensions, $\mathbb{R}^n$ is the $n$-dimensional Euclidean space and $S^n$ is the $n$-dimensional surface of a sphere in $(n + 1)$-dimensional space. For example, $S^2$ is the two-dimensional surface of a sphere in three-dimensional space.

[18] Note that the topology of a space is a fundamental property of the space itself and *is independent of how we choose coordinates to represent points in the space*. For example, to represent a point on a circle, we could refer to the point by the angle $\theta$ from the center of the circle to the point, relative to a chosen zero angle. Or, we could choose a reference frame with its origin at the center of the circle and represent the point by the two coordinates $(x, y)$ subject to the constraint $x^2 + y^2 = 1$. No matter what our choice of coordinates is, the space itself does not change.

[19] Some C-spaces can be expressed as the **Cartesian product** of two or more spaces of lower dimension; that is, points in such a C-space can be represented as the union of the representations of points in the lower-dimensional spaces. For example:

[20] - The C-space of a rigid body in the plane can be written as $\mathbb{R}^2 \times S^1$, since the configuration can be represented as the concatenation of the coordinates $(x, y)$ representing $\mathbb{R}^2$ and an angle $\theta$ representing $S^1$.

[21] - The C-space of a PR robot arm can be written $\mathbb{R}^1 \times S^1$. (We will occasionally ignore joint limits, i.e., bounds on the travel of the joints, when expressing the topology of the C-space; with joint limits, the C-space is the Cartesian product of two closed intervals of the line.)

[22] - The C-space of a 2R robot arm can be written $S^1 \times S^1 = T^2$, where $T^n$ is the $n$-dimensional surface of a torus in an $(n + 1)$-dimensional space. (See Table 2.2.) Note that $S^1 \times S^1 \times \cdots \times S^1$ ($n$ copies of $S^1$) is equal to $T^n$, not $S^n$; for example, a sphere $S^2$ is not topologically equivalent to a torus $T^2$.

[23] - The C-space of a planar rigid body (e.g., the chassis of a mobile robot) with a 2R robot arm can be written as $\mathbb{R}^2 \times S^1 \times T^2 = \mathbb{R}^2 \times T^3$.

[24] - As we saw in Section 2.1 when we counted the degrees of freedom of a rigid body in three dimensions, the configuration of a rigid body can be described by a point in $\mathbb{R}^3$, plus a point on a two-dimensional sphere $S^2$, plus a point on a one-dimensional circle $S^1$, giving a total C-space of $\mathbb{R}^3 \times S^2 \times S^1$.

## 2.5 Task Space and Workspace

[25] We now introduce two more concepts relating to the configuration of a robot: the task space and the workspace. Both relate to the configuration of the end-effector of a robot, not to the configuration of the entire robot.

[26] The **task space** is a space in which the robot's task can be naturally expressed. For example, if the robot's task is to plot with a pen on a piece of paper, the task space would be $\mathbb{R}^2$. If the task is to manipulate a rigid body, a natural representation of the task space is the C-space of a rigid body, representing the position and orientation of a frame attached to the robot's end-effector. This is the default representation of task space. The decision of how to define the task space is driven by the task, independently of the robot.

[27] The **workspace** is a specification of the configurations that the end-effector of the robot can reach. The definition of the workspace is primarily driven by the robot's structure, independently of the task.

> 〔原文此处有图：Figure 2.12 — Examples of workspaces for various robots: (a) a planar 2R open chain; (b) a planar 3R open chain; (c) a spherical 2R open chain; (d) a 3R orienting mechanism〕

[28] Both the task space and the workspace involve a choice by the user; in particular, the user may decide that some freedoms of the end-effector (e.g., its orientation) do not need to be represented.

[29] The task space and the workspace are distinct from the robot's C-space. A point in the task space or the workspace may be achievable by more than one robot configuration, meaning that the point is not a full specification of the robot's configuration. For example, for an open-chain robot with seven joints, the six-dof position and orientation of its end-effector does not fully specify the robot's configuration.

[30] Some points in the task space may not be reachable at all by the robot, such as some points on a chalkboard. By definition, however, all points in the workspace are reachable by at least one configuration of the robot.

[31] Two mechanisms with different C-spaces may have the same workspace. For example, considering the end-effector to be the Cartesian tip of the robot (e.g., the location of a plotting pen) and ignoring orientations, the planar 2R open chain with links of equal length three (Figure 2.12(a)) and the planar 3R open chain with links of equal length two (Figure 2.12(b)) have the same workspace despite having different C-spaces.

[32] Two mechanisms with the same C-space may also have different workspaces. For example, taking the end-effector to be the Cartesian tip of the robot and ignoring orientations, the 2R open chain of Figure 2.12(a) has a planar disk as its workspace, while the 2R open chain of Figure 2.12(c) has the surface of a sphere as its workspace.

[33] Attaching a coordinate frame to the tip of the tool of the 3R open-chain "wrist" mechanism of Figure 2.12(d), we see that the frame can achieve any orientation by rotating the joints but the Cartesian position of the tip is always fixed. This can be seen by noting that the three joint axes always intersect at the tip. For this mechanism, we would probably define the workspace to be the three-dof space of orientations of the frame, $S^2 \times S^1$, which is different from the C-space $T^3$. The task space depends on the task; if the job is to point a laser pointer, then rotations about the axis of the laser beam are immaterial and the task space would be $S^2$, the set of directions in which the laser can point.

[34] **Example 2.9.** The SCARA robot of Figure 2.13 is an RRRP open chain that is widely used for tabletop pick-and-place tasks. The end-effector configuration is completely described by the four parameters $(x, y, z, \phi)$, where $(x, y, z)$ denotes the Cartesian position of the end-effector center point and $\phi$ denotes the orientation of the end-effector in the $x\text{–}y$-plane. Its task space would typically be defined as $\mathbb{R}^3 \times S^1$, and its workspace would typically be defined as the reachable points in $(x, y, z)$ Cartesian space, since all orientations $\phi \in S^1$ can be achieved at all reachable points.

> 〔原文此处有图：Figure 2.13 — SCARA robot〕

[35] **Example 2.10.** A standard 6R industrial manipulator can be adapted to spray-painting applications as shown in Figure 2.14. The paint spray nozzle attached to the tip can be regarded as the end-effector. What is important to the task is the Cartesian position of the spray nozzle, together with the direction in which the spray nozzle is pointing; rotations about the nozzle axis (which points in the direction in which paint is being sprayed) do not matter. The nozzle configuration can therefore be described by five coordinates: $(x, y, z)$ for the Cartesian position of the nozzle and spherical coordinates $(\theta, \phi)$ to describe the direction in which the nozzle is pointing. The task space can be written as $\mathbb{R}^3 \times S^2$. The workspace could be the reachable points in $\mathbb{R}^3 \times S^2$, or, to simplify visualization, the user could define the workspace to be the subset of $\mathbb{R}^3$ corresponding to the reachable Cartesian positions of the nozzle.

> 〔原文此处有图：Figure 2.14 — A spray-painting robot〕
