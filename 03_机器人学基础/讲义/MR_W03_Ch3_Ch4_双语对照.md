# MR W03 第三、四章选读双语对照（Modern Robotics, 2nd preprint）

> 原文：`/home/m/桌面/rrrr/MR-v2.pdf`（`3.2.1` 旋转矩阵、`3.3.1` 齐次变换矩阵、`Chapter 4` 正运动学导言；服务讲义 [KIN-01](KIN-01_坐标与变换方向.md)、[KIN-02](KIN-02_旋转位姿与四元数.md)、[KIN-04](KIN-04_正运动学FK.md)）
>
> 读法：先读英文原文自己理解，卡住再看紧跟的 `> [n]` 中文译文；`[n]` 为块号（`[1]`–`[69]`），与同目录 [MR_W03_Ch3_Ch4_英文骨架.md](MR_W03_Ch3_Ch4_英文骨架.md) 一一对应。
>
> 提醒：教材中下标写为 $T_{sb}$、$R_{ab}$ 等，对应本仓库讲义里的 `T_A_B`（从右往左消下标）；阅读时先对上这一点即可。

## 3.2.1 Rotation Matrices

> 〔原文此处有图：Figure 3.6 — Mathematical description of position and orientation（固定坐标系 $\{\hat{\mathrm{x}}_s, \hat{\mathrm{y}}_s, \hat{\mathrm{z}}_s\}$ 与物体坐标系 $\{\hat{\mathrm{x}}_b, \hat{\mathrm{y}}_b, \hat{\mathrm{z}}_b\}$ 及向量 $p$）〕

[1] We argued earlier that, of the nine entries in the rotation matrix $R$, only three can be chosen independently. We begin by expressing a set of six explicit constraints on the entries of $R$. Recall that the three columns of $R$ correspond to the body-frame unit axes $\{\hat{\mathrm{x}}_b, \hat{\mathrm{y}}_b, \hat{\mathrm{z}}_b\}$. The following conditions must therefore be satisfied.

> [1] 我们前面论证过，在旋转矩阵 $R$ 的九个元素中，只有三个可以独立选取。我们首先写出对 $R$ 中元素的六个显式约束。回想一下，$R$ 的三列对应于本体坐标系的单位轴 $\{\hat{\mathrm{x}}_b, \hat{\mathrm{y}}_b, \hat{\mathrm{z}}_b\}$。因此必须满足以下条件。

[2] (a) The unit norm condition: $\hat{\mathrm{x}}_b$, $\hat{\mathrm{y}}_b$, and $\hat{\mathrm{z}}_b$ are all unit vectors, i.e.,

$$
\begin{aligned}
r_{11}^2 + r_{21}^2 + r_{31}^2 &= 1, \\
r_{12}^2 + r_{22}^2 + r_{32}^2 &= 1, \\
r_{13}^2 + r_{23}^2 + r_{33}^2 &= 1.
\end{aligned} \tag{3.17}
$$

> [2] (a) 单位范数条件：$\hat{\mathrm{x}}_b$、$\hat{\mathrm{y}}_b$ 和 $\hat{\mathrm{z}}_b$ 都是单位向量，即
>
> $$
> \begin{aligned}
> r_{11}^2 + r_{21}^2 + r_{31}^2 &= 1, \\
> r_{12}^2 + r_{22}^2 + r_{32}^2 &= 1, \\
> r_{13}^2 + r_{23}^2 + r_{33}^2 &= 1.
> \end{aligned} \tag{3.17}
> $$

[3] (b) The orthogonality condition: $\hat{\mathrm{x}}_b \cdot \hat{\mathrm{y}}_b = \hat{\mathrm{x}}_b \cdot \hat{\mathrm{z}}_b = \hat{\mathrm{y}}_b \cdot \hat{\mathrm{z}}_b = 0$ (here $\cdot$ denotes the inner product), or

$$
\begin{aligned}
r_{11}r_{12} + r_{21}r_{22} + r_{31}r_{32} &= 0, \\
r_{12}r_{13} + r_{22}r_{23} + r_{32}r_{33} &= 0, \\
r_{11}r_{13} + r_{21}r_{23} + r_{31}r_{33} &= 0.
\end{aligned} \tag{3.18}
$$

> [3] (b) 正交性条件：$\hat{\mathrm{x}}_b \cdot \hat{\mathrm{y}}_b = \hat{\mathrm{x}}_b \cdot \hat{\mathrm{z}}_b = \hat{\mathrm{y}}_b \cdot \hat{\mathrm{z}}_b = 0$（此处 $\cdot$ 表示内积），或者
>
> $$
> \begin{aligned}
> r_{11}r_{12} + r_{21}r_{22} + r_{31}r_{32} &= 0, \\
> r_{12}r_{13} + r_{22}r_{23} + r_{32}r_{33} &= 0, \\
> r_{11}r_{13} + r_{21}r_{23} + r_{31}r_{33} &= 0.
> \end{aligned} \tag{3.18}
> $$

[4] These six constraints can be expressed more compactly as a single set of constraints on the matrix $R$,

$$
R^{\mathrm{T}} R = I, \tag{3.19}
$$

where $R^{\mathrm{T}}$ denotes the transpose of $R$ and $I$ denotes the identity matrix.

> [4] 这六个约束可以更紧凑地表示为对矩阵 $R$ 的单个约束集合，
>
> $$
> R^{\mathrm{T}} R = I, \tag{3.19}
> $$
>
> 其中 $R^{\mathrm{T}}$ 表示 $R$ 的转置，$I$ 表示单位矩阵。

[5] There is still the matter of accounting for the fact that the frame is right-handed (i.e., $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = \hat{\mathrm{z}}_b$, where $\times$ denotes the cross product) rather than left-handed (i.e., $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = -\hat{\mathrm{z}}_b$); our six equality constraints above do not distinguish between right- and left-handed frames. We recall the following formula for evaluating the determinant of a $3 \times 3$ matrix $M$: denoting the three columns of $M$ by $a$, $b$, and $c$, respectively, its determinant is given by

$$
\det M = a^{\mathrm{T}}(b \times c) = c^{\mathrm{T}}(a \times b) = b^{\mathrm{T}}(c \times a). \tag{3.20}
$$

> [5] 还有一个需要说明的问题是该坐标系是右手的（即 $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = \hat{\mathrm{z}}_b$，其中 $\times$ 表示叉积），而不是左手的（即 $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = -\hat{\mathrm{z}}_b$）；我们上面的六个等式约束并不区分右手坐标系和左手坐标系。我们回想以下计算 $3 \times 3$ 矩阵 $M$ 行列式的公式：将 $M$ 的三列分别记为 $a$、$b$ 和 $c$，其行列式由下式给出
>
> $$
> \det M = a^{\mathrm{T}}(b \times c) = c^{\mathrm{T}}(a \times b) = b^{\mathrm{T}}(c \times a). \tag{3.20}
> $$

[6] Substituting the columns for $R$ into this formula then leads to the constraint

$$
\det R = 1. \tag{3.21}
$$

> [6] 将 $R$ 的各列代入该公式，从而导出约束
>
> $$
> \det R = 1. \tag{3.21}
> $$

[7] Note that, had the frame been left-handed, we would have $\det R = -1$. In summary, the six equality constraints represented by Equation (3.19) imply that $\det R = \pm 1$; imposing the additional constraint $\det R = 1$ means that only right-handed frames are allowed. The constraint $\det R = 1$ does not change the number of independent continuous variables needed to parametrize $R$.

> [7] 请注意，如果坐标系是左手的，我们就会得到 $\det R = -1$。总之，由式 (3.19) 表示的六个等式约束意味着 $\det R = \pm 1$；施加额外约束 $\det R = 1$ 意味着只允许右手坐标系。约束 $\det R = 1$ 不会改变参数化 $R$ 所需的独立连续变量的个数。

[8] The set of $3 \times 3$ rotation matrices forms the **special orthogonal group** $SO(3)$, which we now formally define.

> [8] $3 \times 3$ 旋转矩阵的集合构成了**特殊正交群** $SO(3)$，我们现在对其给出正式定义。

[9] **Definition 3.1.** The **special orthogonal group** $SO(3)$, also known as the group of rotation matrices, is the set of all $3 \times 3$ real matrices $R$ that satisfy (i) $R^{\mathrm{T}}R = I$ and (ii) $\det R = 1$.

> [9] **定义 3.1** **特殊正交群** $SO(3)$，也称为旋转矩阵群，是所有满足 (i) $R^{\mathrm{T}}R = I$ 和 (ii) $\det R = 1$ 的 $3 \times 3$ 实矩阵 $R$ 的集合。

[10] The set of $2 \times 2$ rotation matrices is a subgroup of $SO(3)$ and is denoted $SO(2)$.

> [10] $2 \times 2$ 旋转矩阵的集合是 $SO(3)$ 的一个子群，记为 $SO(2)$。

[11] **Definition 3.2.** The **special orthogonal group** $SO(2)$ is the set of all $2 \times 2$ real matrices $R$ that satisfy (i) $R^{\mathrm{T}}R = I$ and (ii) $\det R = 1$.

> [11] **定义 3.2** **特殊正交群** $SO(2)$ 是所有满足 (i) $R^{\mathrm{T}}R = I$ 和 (ii) $\det R = 1$ 的 $2 \times 2$ 实矩阵 $R$ 的集合。

[12] From the definition it follows that every $R \in SO(2)$ can be written

$$
R = \begin{bmatrix} r_{11} & r_{12} \\ r_{21} & r_{22} \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix},
$$

where $\theta \in [0, 2\pi)$. The elements of $SO(2)$ represent planar orientations and the elements of $SO(3)$ represent spatial orientations.

> [12] 由定义可得，每个 $R \in SO(2)$ 都可以写成
>
> $$
> R = \begin{bmatrix} r_{11} & r_{12} \\ r_{21} & r_{22} \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix},
> $$
>
> 其中 $\theta \in [0, 2\pi)$。$SO(2)$ 的元素表示平面朝向，而 $SO(3)$ 的元素表示空间朝向。

### 3.2.1.1 Properties of Rotation Matrices

[13] The sets of rotation matrices $SO(2)$ and $SO(3)$ are called groups because they satisfy the properties required of a mathematical group. Specifically, a group consists of a set of elements and an operation on two elements (matrix multiplication for $SO(n)$) such that, for all $A, B$ in the group, the following properties are satisfied:
- **closure:** $AB$ is also in the group.
- **associativity:** $(AB)C = A(BC)$.
- **identity element existence:** There exists an element $I$ in the group (the identity matrix for $SO(n)$) such that $AI = IA = A$.
- **inverse element existence:** There exists an element $A^{-1}$ in the group such that $AA^{-1} = A^{-1}A = I$.

> [13] 旋转矩阵集合 $SO(2)$ 和 $SO(3)$ 被称为群，因为它们满足数学群所需的性质。具体来说，一个群由一个元素集合和作用于两个元素上的运算（对于 $SO(n)$ 为矩阵乘法）组成，使得对于群中的所有 $A, B$，满足以下性质：- **封闭性（closure）：** $AB$ 也在该群中。- **结合律（associativity）：** $(AB)C = A(BC)$。- **单位元存在性（identity element existence）：** 群中存在一个元素 $I$（对于 $SO(n)$ 为单位矩阵），使得 $AI = IA = A$。- **逆元存在性（inverse element existence）：** 群中存在一个元素 $A^{-1}$，使得 $AA^{-1} = A^{-1}A = I$。

[14] Proofs of these properties are given below, using the fact that the identity matrix $I$ is a trivial example of a rotation matrix.

> [14] 下面给出这些性质的证明，利用了单位矩阵 $I$ 是旋转矩阵的一个平凡例子这一事实。

[15] **Proposition 3.3.** *The inverse of a rotation matrix $R \in SO(3)$ is also a rotation matrix, and it is equal to the transpose of $R$, i.e., $R^{-1} = R^{\mathrm{T}}$.*
*Proof.* The condition $R^{\mathrm{T}}R = I$ implies that $R^{-1} = R^{\mathrm{T}}$ and $RR^{\mathrm{T}} = I$. Since $\det R^{\mathrm{T}} = \det R = 1$, $R^{\mathrm{T}}$ is also a rotation matrix.

> [15] **命题 3.3** *旋转矩阵 $R \in SO(3)$ 的逆也是一个旋转矩阵，且它等于 $R$ 的转置，即 $R^{-1} = R^{\mathrm{T}}$。* *证明* 条件 $R^{\mathrm{T}}R = I$ 意味着 $R^{-1} = R^{\mathrm{T}}$ 且 $RR^{\mathrm{T}} = I$。由于 $\det R^{\mathrm{T}} = \det R = 1$，因此 $R^{\mathrm{T}}$ 也是一个旋转矩阵。

[16] **Proposition 3.4.** *The product of two rotation matrices is a rotation matrix.*
*Proof.* Given $R_1, R_2 \in SO(3)$, their product $R_1 R_2$ satisfies $(R_1 R_2)^{\mathrm{T}}(R_1 R_2) = R_2^{\mathrm{T}} R_1^{\mathrm{T}} R_1 R_2 = R_2^{\mathrm{T}} R_2 = I$. Further, $\det R_1 R_2 = \det R_1 \cdot \det R_2 = 1$. Thus $R_1 R_2$ satisfies the conditions for a rotation matrix.

> [16] **命题 3.4** *两个旋转矩阵的乘积是一个旋转矩阵。* *证明* 给定 $R_1, R_2 \in SO(3)$，它们的乘积 $R_1 R_2$ 满足 $(R_1 R_2)^{\mathrm{T}}(R_1 R_2) = R_2^{\mathrm{T}} R_1^{\mathrm{T}} R_1 R_2 = R_2^{\mathrm{T}} R_2 = I$。此外，$\det R_1 R_2 = \det R_1 \cdot \det R_2 = 1$。因此 $R_1 R_2$ 满足旋转矩阵的条件。

[17] **Proposition 3.5.** *Multiplication of rotation matrices is associative, $(R_1 R_2) R_3 = R_1 (R_2 R_3)$, but generally not commutative, $R_1 R_2 \neq R_2 R_1$. For the special case of rotation matrices in $SO(2)$, rotations commute.*
*Proof.* Associativity and noncommutativity follows from the properties of matrix multiplication in linear algebra. Commutativity for planar rotations follows from a direct calculation.

> [17] **命题 3.5** *旋转矩阵的乘法满足结合律，$(R_1 R_2) R_3 = R_1 (R_2 R_3)$，但通常不满足交换律，$R_1 R_2 \neq R_2 R_1$。对于 $SO(2)$ 中旋转矩阵的特例，旋转是可交换的。* *证明* 结合律和非交换性源于线性代数中矩阵乘法的性质。平面旋转的交换性可通过直接计算得出。

[18] Another important property is that the action of a rotation matrix on a vector (e.g., rotating the vector) does not change the length of the vector.

> [18] 另一个重要性质是旋转矩阵对向量的作用（例如旋转该向量）不会改变向量的长度。

[19] **Proposition 3.6.** *For any vector $x \in \mathbb{R}^3$ and $R \in SO(3)$, the vector $y = Rx$ has the same length as $x$.*
*Proof.* This follows from $\|y\|^2 = y^{\mathrm{T}} y = (Rx)^{\mathrm{T}} Rx = x^{\mathrm{T}} R^{\mathrm{T}} R x = x^{\mathrm{T}} x = \|x\|^2$.

> [19] **命题 3.6** *对于任意向量 $x \in \mathbb{R}^3$ 和 $R \in SO(3)$，向量 $y = Rx$ 与 $x$ 具有相同的长度。* *证明* 这由 $\|y\|^2 = y^{\mathrm{T}} y = (Rx)^{\mathrm{T}} Rx = x^{\mathrm{T}} R^{\mathrm{T}} R x = x^{\mathrm{T}} x = \|x\|^2$ 得出。

### 3.2.1.2 Uses of Rotation Matrices

[20] Analogously to the discussion after Equations (3.10) and (3.11) in Section 3.1, there are three major uses for a rotation matrix $R$:
(a) to represent an orientation;
(b) to change the reference frame in which a vector or a frame is represented;
(c) to rotate a vector or a frame.

> [20] 与第 3.1 节中式 (3.10) 和式 (3.11) 之后的讨论类似，旋转矩阵 $R$ 有三种主要用途：(a) 表示一个朝向；(b) 改变表示向量或坐标系的参考坐标系；(c) 旋转一个向量或坐标系。

[21] In the first use, $R$ is thought of as representing a frame; in the second and third uses, $R$ is thought of as an operator that acts on a vector or frame (changing its reference frame or rotating it).

> [21] 在第一种用途中，$R$ 被看作表示一个坐标系；在第二种和第三种用途中，$R$ 被看作一个作用于向量或坐标系的算子（改变其参考坐标系或旋转它）。

[22] To illustrate these uses, refer to Figure 3.7, which shows three different coordinate frames — $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$ — representing the same space. These frames are chosen to have the same origin, since we are only representing orientations, but, to make the axes clear, the figure shows the same space drawn three times.

> [22] 为了说明这些用途，请参考图 3.7，其中展示了三个不同的坐标系——$\{\mathrm{a}\}$、$\{\mathrm{b}\}$ 和 $\{\mathrm{c}\}$——表示同一个空间。这些坐标系被选为具有相同的原点，因为我们只表示朝向，但为了使坐标轴清晰，图中将同一个空间画了三次。

> 〔原文此处有图：Figure 3.7 — The same space and the same point $\mathrm{p}$ represented in three different frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, $\{\mathrm{c}\}$ with different orientations〕

[23] A point $\mathrm{p}$ in the space is also shown. Not shown is a fixed space frame $\{\mathrm{s}\}$, which is aligned with $\{\mathrm{a}\}$. The orientations of the three frames relative to $\{\mathrm{s}\}$ can be written

$$
R_a = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_b = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_c = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix},
$$

and the location of the point $\mathrm{p}$ in these frames can be written

$$
p_a = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}, \quad p_b = \begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}, \quad p_c = \begin{bmatrix} 0 \\ -1 \\ -1 \end{bmatrix}.
$$

Note that $\{\mathrm{b}\}$ is obtained by rotating $\{\mathrm{a}\}$ about $\hat{\mathrm{z}}_a$ by $90^\circ$, and $\{\mathrm{c}\}$ is obtained by rotating $\{\mathrm{b}\}$ about $\hat{\mathrm{y}}_b$ by $-90^\circ$.

> [23] 图中还展示了一个空间中的点 $\mathrm{p}$。图中未画出一个固定坐标系 $\{\mathrm{s}\}$，它与 $\{\mathrm{a}\}$ 对齐。这三个坐标系相对于 $\{\mathrm{s}\}$ 的朝向可以写成
>
> $$
> R_a = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_b = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_c = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix},
> $$
>
> 而点 $\mathrm{p}$ 在这些坐标系中的位置可以写成
>
> $$
> p_a = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}, \quad p_b = \begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}, \quad p_c = \begin{bmatrix} 0 \\ -1 \\ -1 \end{bmatrix}.
> $$
>
> 请注意，$\{\mathrm{b}\}$ 是通过将 $\{\mathrm{a}\}$ 绕 $\hat{\mathrm{z}}_a$ 旋转 $90^\circ$ 得到的，而 $\{\mathrm{c}\}$ 是通过将 $\{\mathrm{b}\}$ 绕 $\hat{\mathrm{y}}_b$ 旋转 $-90^\circ$ 得到的。

[24] **Representing an orientation** When we write $R_c$, we are implicitly referring to the orientation of frame $\{\mathrm{c}\}$ relative to the fixed frame $\{\mathrm{s}\}$. We can be more explicit about this by writing it as $R_{sc}$: we are representing the frame $\{\mathrm{c}\}$ of the second subscript relative to the frame $\{\mathrm{s}\}$ of the first subscript. This notation allows us to express one frame relative to another that is not $\{\mathrm{s}\}$; for example, $R_{bc}$ is the orientation of $\{\mathrm{c}\}$ relative to $\{\mathrm{b}\}$.

> [24] **表示朝向** 当我们写 $R_c$ 时，我们隐含地指代坐标系 $\{\mathrm{c}\}$ 相对于固定坐标系 $\{\mathrm{s}\}$ 的朝向。我们可以更明确地将其写作 $R_{sc}$：我们表示第二个下标的坐标系 $\{\mathrm{c}\}$ 相对于第一个下标的坐标系 $\{\mathrm{s}\}$。这种记号使我们能够表示一个坐标系相对于另一个非 $\{\mathrm{s}\}$ 的坐标系；例如，$R_{bc}$ 是 $\{\mathrm{c}\}$ 相对于 $\{\mathrm{b}\}$ 的朝向。

[25] If there is no possibility of confusion regarding the frames involved, we may simply write $R$.

> [25] 如果对于所涉及的坐标系不存在混淆的可能，我们可以简写为 $R$。

[26] Inspecting Figure 3.7, we see that

$$
R_{ac} = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{ca} = \begin{bmatrix} 0 & 0 & 1 \\ -1 & 0 & 0 \\ 0 & -1 & 0 \end{bmatrix}.
$$

> [26] 观察图 3.7，我们可以看到
>
> $$
> R_{ac} = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{ca} = \begin{bmatrix} 0 & 0 & 1 \\ -1 & 0 & 0 \\ 0 & -1 & 0 \end{bmatrix}.
> $$

[27] A simple calculation shows that $R_{ac} R_{ca} = I$; that is, $R_{ac} = R_{ca}^{-1}$ or, equivalently, from Proposition 3.3, $R_{ac} = R_{ca}^{\mathrm{T}}$. In fact, for any two frames $\{\mathrm{d}\}$ and $\{\mathrm{e}\}$,

$$
R_{de} = R_{ed}^{-1} = R_{ed}^{\mathrm{T}}.
$$

You can verify this fact using any two frames in Figure 3.7.

> [27] 简单计算即可表明 $R_{ac} R_{ca} = I$；也就是说，$R_{ac} = R_{ca}^{-1}$，或者等价地由命题 3.3 得 $R_{ac} = R_{ca}^{\mathrm{T}}$。事实上，对于任意两个坐标系 $\{\mathrm{d}\}$ 和 $\{\mathrm{e}\}$ 均有
>
> $$
> R_{de} = R_{ed}^{-1} = R_{ed}^{\mathrm{T}}.
> $$
>
> 你可以利用图 3.7 中的任意两个坐标系来验证这一事实。

[28] **Changing the reference frame** The rotation matrix $R_{ab}$ represents the orientation of $\{\mathrm{b}\}$ in $\{\mathrm{a}\}$, and $R_{bc}$ represents the orientation of $\{\mathrm{c}\}$ in $\{\mathrm{b}\}$. A straightforward calculation shows that the orientation of $\{\mathrm{c}\}$ in $\{\mathrm{a}\}$ can be computed as

$$
R_{ac} = R_{ab} R_{bc}. \tag{3.22}
$$

> [28] **改变参考坐标系** 旋转矩阵 $R_{ab}$ 表示 $\{\mathrm{b}\}$ 在 $\{\mathrm{a}\}$ 中的朝向，而 $R_{bc}$ 表示 $\{\mathrm{c}\}$ 在 $\{\mathrm{b}\}$ 中的朝向。直接计算表明，$\{\mathrm{c}\}$ 在 $\{\mathrm{a}\}$ 中的朝向可以计算为
>
> $$
> R_{ac} = R_{ab} R_{bc}. \tag{3.22}
> $$

[29] In the previous equation, $R_{bc}$ can be viewed as a representation of the orientation of $\{\mathrm{c}\}$, while $R_{ab}$ can be viewed as a mathematical operator that changes the reference frame from $\{\mathrm{b}\}$ to $\{\mathrm{a}\}$, i.e.,

$$
R_{ac} = R_{ab} R_{bc} = \text{change\_reference\_frame\_from\_}\{\mathrm{b}\}\text{\_to\_}\{\mathrm{a}\}(R_{bc}).
$$

> [29] 在前一个等式中，$R_{bc}$ 可以被看作 $\{\mathrm{c}\}$ 朝向的一种表示，而 $R_{ab}$ 可以被看作将参考坐标系从 $\{\mathrm{b}\}$ 改变到 $\{\mathrm{a}\}$ 的数学算子，即
>
> $$
> R_{ac} = R_{ab} R_{bc} = \text{change\_reference\_frame\_from\_}\{\mathrm{b}\}\text{\_to\_}\{\mathrm{a}\}(R_{bc}).
> $$

[30] A subscript cancellation rule helps us to remember this property. When multiplying two rotation matrices, if the second subscript of the first matrix matches the first subscript of the second matrix, the two subscripts "cancel" and a change of reference frame is achieved:

$$
R_{ab} R_{bc} = R_{a\cancel{b}} R_{\cancel{b}c} = R_{ac}.
$$

> [30] 下标消去规则有助于我们记住这一性质。当两个旋转矩阵相乘时，如果第一个矩阵的第二个下标与第二个矩阵的第一个下标匹配，这两个下标就会“消去”，并实现参考坐标系的改变：
>
> $$
> R_{ab} R_{bc} = R_{a\cancel{b}} R_{\cancel{b}c} = R_{ac}.
> $$

[31] A rotation matrix is just a collection of three unit vectors, so the reference frame of a vector can also be changed by a rotation matrix using a modified version of the subscript cancellation rule:

$$
R_{ab} p_b = R_{a\cancel{b}} p_{\cancel{b}} = p_a.
$$

You can verify these properties using the frames and points in Figure 3.7.

> [31] 旋转矩阵只是三个单位向量的集合，因此也可以利用下标消去规则的变形，通过旋转矩阵来改变向量的参考坐标系：
>
> $$
> R_{ab} p_b = R_{a\cancel{b}} p_{\cancel{b}} = p_a.
> $$
>
> 你可以利用图 3.7 中的坐标系和点来验证这些性质。

[32] **Rotating a vector or a frame** The final use of a rotation matrix is to rotate a vector or a frame. Figure 3.8 shows a frame $\{\mathrm{c}\}$ initially aligned with $\{\mathrm{s}\}$ with axes $\{\hat{\mathrm{x}}, \hat{\mathrm{y}}, \hat{\mathrm{z}}\}$. If we rotate the frame $\{\mathrm{c}\}$ about a unit axis $\hat{\omega}$ by an amount $\theta$, the new frame, $\{\mathrm{c}'\}$ (light gray), has coordinate axes $\{\hat{\mathrm{x}}', \hat{\mathrm{y}}', \hat{\mathrm{z}}'\}$. The rotation matrix $R = R_{sc'}$ represents the orientation of $\{\mathrm{c}'\}$ relative to $\{\mathrm{s}\}$, but instead we can think of it as representing the rotation operation that takes $\{\mathrm{s}\}$ to $\{\mathrm{c}'\}$. Emphasizing our view of $R$ as a rotation operator, instead of as an orientation, we can write

$$
R = \mathrm{Rot}(\hat{\omega}, \theta),
$$

meaning the operation that rotates the orientation represented by the identity matrix to the orientation represented by $R$.

> [32] **旋转向量或坐标系** 旋转矩阵的最后一种用途是旋转一个向量或坐标系。图 3.8 展示了一个初始时与 $\{\mathrm{s}\}$ 对齐的坐标系 $\{\mathrm{c}\}$，其坐标轴为 $\{\hat{\mathrm{x}}, \hat{\mathrm{y}}, \hat{\mathrm{z}}\}$。如果我们将坐标系 $\{\mathrm{c}\}$ 绕单位轴 $\hat{\omega}$ 旋转角度 $\theta$，新坐标系 $\{\mathrm{c}'\}$（浅灰色）具有坐标轴 $\{\hat{\mathrm{x}}', \hat{\mathrm{y}}', \hat{\mathrm{z}}'\}$。旋转矩阵 $R = R_{sc'}$ 表示 $\{\mathrm{c}'\}$ 相对于 $\{\mathrm{s}\}$ 的朝向，但我们可以转而将其看作表示将 $\{\mathrm{s}\}$ 带到 $\{\mathrm{c}'\}$ 的旋转操作。为了强调我们将 $R$ 视为旋转算子而不是朝向，我们可以写成
>
> $$
> R = \mathrm{Rot}(\hat{\omega}, \theta),
> $$
>
> 意为将由单位矩阵表示的朝向旋转到由 $R$ 表示的朝向的操作。

> 〔原文此处有图：Figure 3.8 — A coordinate frame with axes $\{\hat{\mathrm{x}}, \hat{\mathrm{y}}, \hat{\mathrm{z}}\}$ rotated by $\theta$ about a unit axis $\hat{\omega}$〕

[33] Examples of rotation operations about coordinate frame axes are

$$
\mathrm{Rot}(\hat{\mathrm{x}}, \theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{y}}, \theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{z}}, \theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

> [33] 绕坐标系坐标轴旋转操作的示例为
>
> $$
> \mathrm{Rot}(\hat{\mathrm{x}}, \theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{y}}, \theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{z}}, \theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
> $$

[34] More generally, as we will see in Section 3.2.3.3, for $\hat{\omega} = (\hat{\omega}_1, \hat{\omega}_2, \hat{\omega}_3)$,

$$
\mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} \mathrm{c}_\theta + \hat{\omega}_1^2(1 - \mathrm{c}_\theta) & \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) - \hat{\omega}_3\mathrm{s}_\theta & \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_2\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) + \hat{\omega}_3\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_2^2(1 - \mathrm{c}_\theta) & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_1\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_2\mathrm{s}_\theta & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_1\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_3^2(1 - \mathrm{c}_\theta) \end{bmatrix},
$$

where $\mathrm{s}_\theta = \sin\theta$ and $\mathrm{c}_\theta = \cos\theta$. Any $R \in SO(3)$ can be obtained by rotating from the identity matrix by some $\theta$ about some $\hat{\omega}$. Note also that $\mathrm{Rot}(\hat{\omega}, \theta) = \mathrm{Rot}(-\hat{\omega}, -\theta)$.

> [34] 更一般地，正如我们将在第 3.2.3.3 节中看到的，对于 $\hat{\omega} = (\hat{\omega}_1, \hat{\omega}_2, \hat{\omega}_3)$，
>
> $$
> \mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} \mathrm{c}_\theta + \hat{\omega}_1^2(1 - \mathrm{c}_\theta) & \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) - \hat{\omega}_3\mathrm{s}_\theta & \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_2\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) + \hat{\omega}_3\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_2^2(1 - \mathrm{c}_\theta) & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_1\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_2\mathrm{s}_\theta & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_1\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_3^2(1 - \mathrm{c}_\theta) \end{bmatrix},
> $$
>
> 其中 $\mathrm{s}_\theta = \sin\theta$ 且 $\mathrm{c}_\theta = \cos\theta$。任意 $R \in SO(3)$ 都可以通过从单位矩阵绕某个 $\hat{\omega}$ 旋转某个 $\theta$ 来得到。另外请注意，$\mathrm{Rot}(\hat{\omega}, \theta) = \mathrm{Rot}(-\hat{\omega}, -\theta)$。

[35] Now, say that $R_{sb}$ represents some $\{\mathrm{b}\}$ relative to $\{\mathrm{s}\}$ and that we want to rotate $\{\mathrm{b}\}$ by $\theta$ about a unit axis $\hat{\omega}$, i.e., by a rotation $R = \mathrm{Rot}(\hat{\omega}, \theta)$. To be clear about what we mean, we have to specify whether the axis of rotation $\hat{\omega}$ is expressed in $\{\mathrm{s}\}$ coordinates or $\{\mathrm{b}\}$ coordinates. Depending on our choice, the same numerical $\hat{\omega}$ (and therefore the same numerical $R$) corresponds to different rotation axes in the underlying space, unless the $\{\mathrm{s}\}$ and $\{\mathrm{b}\}$ frames are aligned. Letting $\{\mathrm{b}'\}$ be the new frame after a rotation by $\theta$ about $\hat{\omega}_s = \hat{\omega}$ (the rotation axis $\hat{\omega}$ is considered to be in the fixed frame, $\{\mathrm{s}\}$), and letting $\{\mathrm{b}''\}$ be the new frame after a rotation by $\theta$ about $\hat{\omega}_b = \hat{\omega}$ (the rotation axis $\hat{\omega}$ is considered to be in the body frame $\{\mathrm{b}\}$), representations of these new frames can be calculated as

$$
\begin{align*}
R_{sb'} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{s}\}\text{\_frame}(R_{sb}) = R R_{sb} \tag{3.23} \\
R_{sb''} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{b}\}\text{\_frame}(R_{sb}) = R_{sb} R. \tag{3.24}
\end{align*}
$$

> [35] 现在，假设 $R_{sb}$ 表示某个相对于 $\{\mathrm{s}\}$ 的 $\{\mathrm{b}\}$，并且我们想要将 $\{\mathrm{b}\}$ 绕单位轴 $\hat{\omega}$ 旋转 $\theta$，即通过旋转 $R = \mathrm{Rot}(\hat{\omega}, \theta)$。为了明确我们的意思，我们必须指明旋转轴 $\hat{\omega}$ 是在 $\{\mathrm{s}\}$ 坐标中还是在 $\{\mathrm{b}\}$ 坐标中表达的。根据我们的选择，相同的数值 $\hat{\omega}$（以及因此相同的数值 $R$）在底层空间中对应着不同的旋转轴，除非 $\{\mathrm{s}\}$ 和 $\{\mathrm{b}\}$ 坐标系对齐。令 $\{\mathrm{b}'\}$ 为绕 $\hat{\omega}_s = \hat{\omega}$（旋转轴 $\hat{\omega}$ 被视为处于固定坐标系 $\{\mathrm{s}\}$ 中）旋转 $\theta$ 后的新坐标系，并令 $\{\mathrm{b}''\}$ 为绕 $\hat{\omega}_b = \hat{\omega}$（旋转轴 $\hat{\omega}$ 被视为处于本体坐标系 $\{\mathrm{b}\}$ 中）旋转 $\theta$ 后的新坐标系，这些新坐标系的表示可以计算为
>
> $$
> \begin{align*}
> R_{sb'} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{s}\}\text{\_frame}(R_{sb}) = R R_{sb} \tag{3.23} \\
> R_{sb''} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{b}\}\text{\_frame}(R_{sb}) = R_{sb} R. \tag{3.24}
> \end{align*}
> $$

[36] In other words, premultiplying by $R = \mathrm{Rot}(\hat{\omega}, \theta)$ yields a rotation about an axis $\hat{\omega}$ considered to be in the fixed frame, and postmultiplying by $R$ yields a rotation about $\hat{\omega}$ considered as being in the body frame.

> [36] 换句话说，左乘（前乘）$R = \mathrm{Rot}(\hat{\omega}, \theta)$ 产生绕视为处于固定坐标系中的轴 $\hat{\omega}$ 的旋转，而右乘（后乘）$R$ 产生绕视为处于本体坐标系中的 $\hat{\omega}$ 的旋转。

[37] Rotation by $R$ in the $\{\mathrm{s}\}$ frame and in the $\{\mathrm{b}\}$ frame is illustrated in Figure 3.9.

> [37] 图 3.9 展示了在 $\{\mathrm{s}\}$ 坐标系中和在 $\{\mathrm{b}\}$ 坐标系中进行的 $R$ 旋转。

> 〔原文此处有图：Figure 3.9 — $RR_{sb}$ (fixed frame rotation about $\hat{\mathrm{z}}_s$) vs $R_{sb}R$ (body frame rotation about $\hat{\mathrm{z}}_b$)〕

[38] To rotate a vector $v$, note that there is only one frame involved, the frame in which $v$ is represented, and therefore $\hat{\omega}$ must be interpreted as being in this frame. The rotated vector $v'$, in that same frame, is

$$
v' = R v.
$$

> [38] 要旋转一个向量 $v$，请注意只涉及一个坐标系，即表示 $v$ 的坐标系，因此 $\hat{\omega}$ 必须被解释为处于该坐标系中。在同一坐标系中，旋转后的向量 $v'$ 为
>
> $$
> v' = R v.
> $$

## 3.3.1 Homogeneous Transformation Matrices

[39] We now consider representations for the combined orientation and position of a rigid body. A natural choice would be to use a rotation matrix $R \in SO(3)$ to represent the orientation of the body frame $\{\mathrm{b}\}$ in the fixed frame $\{\mathrm{s}\}$ and a vector $p \in \mathbb{R}^3$ to represent the origin of $\{\mathrm{b}\}$ in $\{\mathrm{s}\}$. Rather than identifying $R$ and $p$ separately, we package them into a single matrix as follows.

> [39] 我们现在考虑刚体组合朝向和位置的表示。一个自然的选择是使用旋转矩阵 $R \in SO(3)$ 来表示本体坐标系 $\{\mathrm{b}\}$ 在固定坐标系 $\{\mathrm{s}\}$ 中的朝向，并使用向量 $p \in \mathbb{R}^3$ 来表示 $\{\mathrm{b}\}$ 的原点在 $\{\mathrm{s}\}$ 中的位置。与其分别标明 $R$ 和 $p$，我们将它们打包进如下单个矩阵中。

[40] **Definition 3.13.** The **special Euclidean group** $SE(3)$, also known as the group of **rigid-body motions** or **homogeneous transformation matrices** in $\mathbb{R}^3$, is the set of all $4 \times 4$ real matrices $T$ of the form

$$
T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} r_{11} & r_{12} & r_{13} & p_1 \\ r_{21} & r_{22} & r_{23} & p_2 \\ r_{31} & r_{32} & r_{33} & p_3 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \tag{3.62}
$$

where $R \in SO(3)$ and $p \in \mathbb{R}^3$ is a column vector.

> [40] **定义 3.13** **特殊欧氏群** $SE(3)$，也称为 $\mathbb{R}^3$ 中的**刚体运动**群或**齐次变换矩阵**群，是所有如下形式的 $4 \times 4$ 实矩阵 $T$ 的集合
>
> $$
> T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} r_{11} & r_{12} & r_{13} & p_1 \\ r_{21} & r_{22} & r_{23} & p_2 \\ r_{31} & r_{32} & r_{33} & p_3 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \tag{3.62}
> $$
>
> 其中 $R \in SO(3)$，且 $p \in \mathbb{R}^3$ 是一个列向量。

[41] An element $T \in SE(3)$ will sometimes be denoted $(R, p)$. In this section we will establish some basic properties of $SE(3)$ and explain why we package $R$ and $p$ into this matrix form.

> [41] 元素 $T \in SE(3)$ 有时会记为 $(R, p)$。在本节中，我们将建立 $SE(3)$ 的一些基本性质，并解释为什么我们要将 $R$ 和 $p$ 打包成这种矩阵形式。

[42] Many robotic mechanisms we have encountered thus far are planar. With planar rigid-body motions in mind, we make the following definition:

> [42] 到目前为止我们遇到的许多机器人机构都是平面的。考虑到平面刚体运动，我们作出如下定义：

[43] **Definition 3.14.** The **special Euclidean group** $SE(2)$ is the set of all $3 \times 3$ real matrices $T$ of the form

$$
T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}, \tag{3.63}
$$

where $R \in SO(2)$, $p \in \mathbb{R}^2$, and $0$ denotes a row vector of two zeros.

> [43] **定义 3.14** **特殊欧氏群** $SE(2)$ 是所有如下形式的 $3 \times 3$ 实矩阵 $T$ 的集合
>
> $$
> T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}, \tag{3.63}
> $$
>
> 其中 $R \in SO(2)$，$p \in \mathbb{R}^2$，而 $0$ 表示一个由两个零组成的行向量。

[44] A matrix $T \in SE(2)$ is always of the form

$$
T = \begin{bmatrix} r_{11} & r_{12} & p_1 \\ r_{21} & r_{22} & p_2 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta & p_1 \\ \sin\theta & \cos\theta & p_2 \\ 0 & 0 & 1 \end{bmatrix},
$$

where $\theta \in [0, 2\pi)$.

> [44] 矩阵 $T \in SE(2)$ 总是具有如下形式
>
> $$
> T = \begin{bmatrix} r_{11} & r_{12} & p_1 \\ r_{21} & r_{22} & p_2 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta & p_1 \\ \sin\theta & \cos\theta & p_2 \\ 0 & 0 & 1 \end{bmatrix},
> $$
>
> 其中 $\theta \in [0, 2\pi)$。

### 3.3.1.1 Properties of Transformation Matrices

[45] We now list some basic properties of transformation matrices, which can be proven by calculation. First, the identity $I$ is a trivial example of a transformation matrix. The first three properties confirm that $SE(3)$ is a group.

> [45] 我们现在列出变换矩阵的一些基本性质，这些性质可以通过计算加以证明。首先，单位矩阵 $I$ 是变换矩阵的一个平凡例子。前三个性质确认了 $SE(3)$ 是一个群。

[46] **Proposition 3.15.** *The inverse of a transformation matrix $T \in SE(3)$ is also a transformation matrix, and it has the following form:*

$$
T^{-1} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} R^{\mathrm{T}} & -R^{\mathrm{T}}p \\ 0 & 1 \end{bmatrix}. \tag{3.64}
$$

> [46] **命题 3.15** *变换矩阵 $T \in SE(3)$ 的逆也是一个变换矩阵，且具有如下形式：*
>
> $$
> T^{-1} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} R^{\mathrm{T}} & -R^{\mathrm{T}}p \\ 0 & 1 \end{bmatrix}. \tag{3.64}
> $$

[47] **Proposition 3.16.** *The product of two transformation matrices is also a transformation matrix.*

> [47] **命题 3.16** *两个变换矩阵的乘积也是一个变换矩阵。*

[48] **Proposition 3.17.** *The multiplication of transformation matrices is associative, so that $(T_1 T_2) T_3 = T_1 (T_2 T_3)$, but generally not commutative: $T_1 T_2 \neq T_2 T_1$.*

> [48] **命题 3.17** *变换矩阵的乘法满足结合律，即 $(T_1 T_2) T_3 = T_1 (T_2 T_3)$，但通常不满足交换律：$T_1 T_2 \neq T_2 T_1$。*

[49] Before stating the next proposition, we note that, just as in Section 3.1, it is often useful to calculate the quantity $Rx + p$, where $x \in \mathbb{R}^3$ and $(R, p)$ represents $T$. If we append a '1' to $x$, making it a four-dimensional vector, this computation can be performed as a single matrix multiplication:

$$
T \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} Rx + p \\ 1 \end{bmatrix}. \tag{3.65}
$$

> [49] 在陈述下一个命题之前，我们注意到，正如在第 3.1 节中那样，计算量 $Rx + p$ 往往很有用，其中 $x \in \mathbb{R}^3$ 且 $(R, p)$ 表示 $T$。如果我们在 $x$ 后附加一个“1”，使其成为一个四维向量，该计算就可以作为一次矩阵乘法来执行：
>
> $$
> T \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} Rx + p \\ 1 \end{bmatrix}. \tag{3.65}
> $$

[50] The vector $[x^{\mathrm{T}}\ 1]^{\mathrm{T}}$ is the representation of $x$ in **homogeneous coordinates**, and accordingly $T \in SE(3)$ is called a **homogeneous transformation**. When, by an abuse of notation, we write $Tx$, we mean $Rx + p$.

> [50] 向量 $[x^{\mathrm{T}}\ 1]^{\mathrm{T}}$ 是 $x$ 在**齐次坐标**中的表示，相应地 $T \in SE(3)$ 被称为**齐次变换**。当我们滥用记号而写出 $Tx$ 时，我们的意思是 $Rx + p$。

[51] **Proposition 3.18.** *Given $T = (R, p) \in SE(3)$ and $x, y \in \mathbb{R}^3$, the following hold:*
*(a) $\|Tx - Ty\| = \|x - y\|$, where $\|\cdot\|$ denotes the standard Euclidean norm in $\mathbb{R}^3$, i.e., $\|x\| = \sqrt{x^{\mathrm{T}}x}$.*
*(b) $\langle Tx - Tz, Ty - Tz \rangle = \langle x - z, y - z \rangle$ for all $z \in \mathbb{R}^3$, where $\langle \cdot, \cdot \rangle$ denotes the standard Euclidean inner product in $\mathbb{R}^3$, $\langle x, y \rangle = x^{\mathrm{T}}y$.*

> [51] **命题 3.18** *给定 $T = (R, p) \in SE(3)$ 和 $x, y \in \mathbb{R}^3$，以下结论成立：* *(a) $\|Tx - Ty\| = \|x - y\|$，其中 $\|\cdot\|$ 表示 $\mathbb{R}^3$ 中的标准欧氏范数，即 $\|x\| = \sqrt{x^{\mathrm{T}}x}$。* *(b) 对所有 $z \in \mathbb{R}^3$ 都有 $\langle Tx - Tz, Ty - Tz \rangle = \langle x - z, y - z \rangle$，其中 $\langle \cdot, \cdot \rangle$ 表示 $\mathbb{R}^3$ 中的标准欧氏内积，$\langle x, y \rangle = x^{\mathrm{T}}y$。*

[52] In Proposition 3.18, $T$ is regarded as a transformation on points in $\mathbb{R}^3$; $T$ transforms a point $x$ to $Tx$. Property (a) then asserts that $T$ preserves distances, while property (b) asserts that $T$ preserves angles. Specifically, if $x, y, z \in \mathbb{R}^3$ represent the three vertices of a triangle then the triangle formed by the transformed vertices $\{Tx, Ty, Tz\}$ has the same set of lengths and angles as those of the triangle $\{x, y, z\}$ (the two triangles are said to be *isometric*). One can easily imagine taking $\{x, y, z\}$ to be the points on a rigid body, in which case $\{Tx, Ty, Tz\}$ represents a displaced version of the rigid body. It is in this sense that $SE(3)$ can be identified with rigid-body motions.

> [52] 在命题 3.18 中，$T$ 被视为对 $\mathbb{R}^3$ 中点的变换；$T$ 将点 $x$ 变换为 $Tx$。于是性质 (a) 断言 $T$ 保持距离不变，而性质 (b) 断言 $T$ 保持角度不变。具体而言，如果 $x, y, z \in \mathbb{R}^3$ 表示一个三角形的三个顶点，那么由变换后的顶点 $\{Tx, Ty, Tz\}$ 构成的三角形与三角形 $\{x, y, z\}$ 具有相同的边长和角度集合（这两个三角形被称为是*等距的*）。人们很容易想到将 $\{x, y, z\}$ 取为刚体上的点，在这种情况下，$\{Tx, Ty, Tz\}$ 表示刚体经位移后的形态。正是在这个意义上，$SE(3)$ 可以与刚体运动等同起来。

### 3.3.1.2 Uses of Transformation Matrices

[53] As was the case for rotation matrices, there are three major uses for a transformation matrix $T$:
(a) to represent the configuration (position and orientation) of a rigid body;
(b) to change the reference frame in which a vector or frame is represented;
(c) to displace a vector or frame.

> [53] 与旋转矩阵的情况一样，变换矩阵 $T$ 有三种主要用途：(a) 表示刚体的位形（位置和朝向）；(b) 改变表示向量或坐标系的参考坐标系；(c) 使向量或坐标系产生位移。

[54] In the first use, $T$ is thought of as representing the configuration of a frame; in the second and third uses, $T$ is thought of as an operator that acts to change the reference frame or to move a vector or a frame.

> [54] 在第一种用途中，$T$ 被看作表示一个坐标系的位形；在第二种和第三种用途中，$T$ 被看作一个起作用以改变参考坐标系或移动向量或坐标系的算子。

[55] To illustrate these uses, we refer to the three reference frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, and the point $\mathrm{v}$, in Figure 3.14. The frames were chosen in such a way that the alignment of their axes is clear, allowing the visual confirmation of calculations.

> [55] 为了说明这些用途，我们参考图 3.14 中的三个参考坐标系 $\{\mathrm{a}\}$、$\{\mathrm{b}\}$ 和 $\{\mathrm{c}\}$ 以及点 $\mathrm{v}$。这些坐标系是以坐标轴的对齐方式清晰可见的方式选取的，从而能够对计算结果进行直观确认。

> 〔原文此处有图：Figure 3.14 — Three reference frames in space $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, $\{\mathrm{c}\}$, and a point $\mathrm{v}$ represented in $\{\mathrm{b}\}$ as $v_b = (0, 0, 1.5)$〕

[56] **Representing a configuration.** The fixed frame $\{\mathrm{s}\}$ is coincident with $\{\mathrm{a}\}$ and the frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, represented by $T_{sa} = (R_{sa}, p_{sa})$, $T_{sb} = (R_{sb}, p_{sb})$, and $T_{sc} = (R_{sc}, p_{sc})$, respectively, can be expressed relative to $\{\mathrm{s}\}$ by the rotations

$$
R_{sa} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_{sb} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & -1 & 0 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{sc} = \begin{bmatrix} -1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}.
$$

The location of the origin of each frame relative to $\{\mathrm{s}\}$ can be written

$$
p_{sa} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \quad p_{sb} = \begin{bmatrix} 0 \\ -2 \\ 0 \end{bmatrix}, \quad p_{sc} = \begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix}.
$$

> [56] **表示位形。** 固定坐标系 $\{\mathrm{s}\}$ 与 $\{\mathrm{a}\}$ 重合，分别由 $T_{sa} = (R_{sa}, p_{sa})$、$T_{sb} = (R_{sb}, p_{sb})$ 和 $T_{sc} = (R_{sc}, p_{sc})$ 表示的坐标系 $\{\mathrm{a}\}$、$\{\mathrm{b}\}$ 和 $\{\mathrm{c}\}$ 可以通过以下旋转相对于 $\{\mathrm{s}\}$ 表达
>
> $$
> R_{sa} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_{sb} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & -1 & 0 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{sc} = \begin{bmatrix} -1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}.
> $$
>
> 每个坐标系的原点相对于 $\{\mathrm{s}\}$ 的位置可以写成
>
> $$
> p_{sa} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \quad p_{sb} = \begin{bmatrix} 0 \\ -2 \\ 0 \end{bmatrix}, \quad p_{sc} = \begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix}.
> $$

[57] Since $\{\mathrm{a}\}$ is collocated with $\{\mathrm{s}\}$, the transformation matrix $T_{sa}$ constructed from $(R_{sa}, p_{sa})$ is the identity matrix. Any frame can be expressed relative to any other frame, not just to $\{\mathrm{s}\}$; for example, $T_{bc} = (R_{bc}, p_{bc})$ represents $\{\mathrm{c}\}$ relative to $\{\mathrm{b}\}$:

$$
R_{bc} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & -1 \\ -1 & 0 & 0 \end{bmatrix}, \quad p_{bc} = \begin{bmatrix} 0 \\ -3 \\ -1 \end{bmatrix}.
$$

> [57] 由于 $\{\mathrm{a}\}$ 与 $\{\mathrm{s}\}$ 位于同一处，由 $(R_{sa}, p_{sa})$ 构造的变换矩阵 $T_{sa}$ 是单位矩阵。任何坐标系都可以相对于任何其他坐标系来表达，而不仅仅是相对于 $\{\mathrm{s}\}$；例如，$T_{bc} = (R_{bc}, p_{bc})$ 表示 $\{\mathrm{c}\}$ 相对于 $\{\mathrm{b}\}$：
>
> $$
> R_{bc} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & -1 \\ -1 & 0 & 0 \end{bmatrix}, \quad p_{bc} = \begin{bmatrix} 0 \\ -3 \\ -1 \end{bmatrix}.
> $$

[58] It can also be shown, using Proposition 3.15, that

$$
T_{de} = T_{ed}^{-1}
$$

for any two frames $\{\mathrm{d}\}$ and $\{\mathrm{e}\}$.

> [58] 还可以利用命题 3.15 证明，对于任意两个坐标系 $\{\mathrm{d}\}$ 和 $\{\mathrm{e}\}$ 均有
>
> $$
> T_{de} = T_{ed}^{-1}
> $$
>
> 。

[59] **Changing the reference frame of a vector or a frame.** By a subscript cancellation rule analogous to that for rotations, for any three reference frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, and any vector $\mathrm{v}$ expressed in $\{\mathrm{b}\}$ as $v_b$,

$$
\begin{aligned}
T_{ab} T_{bc} &= T_{a\cancel{b}} T_{\cancel{b}c} = T_{ac} \\
T_{ab} v_b &= T_{a\cancel{b}} v_{\cancel{b}} = v_a,
\end{aligned}
$$

where $v_a$ is the vector $\mathrm{v}$ expressed in $\{\mathrm{a}\}$.

> [59] **改变向量或坐标系的参考坐标系。** 通过类似于旋转的下标消去规则，对于任意三个参考坐标系 $\{\mathrm{a}\}$、$\{\mathrm{b}\}$ 和 $\{\mathrm{c}\}$ 以及在 $\{\mathrm{b}\}$ 中表示为 $v_b$ 的任意向量 $\mathrm{v}$，
>
> $$
> \begin{aligned}
> T_{ab} T_{bc} &= T_{a\cancel{b}} T_{\cancel{b}c} = T_{ac} \\
> T_{ab} v_b &= T_{a\cancel{b}} v_{\cancel{b}} = v_a,
> \end{aligned}
> $$
>
> 其中 $v_a$ 是在 $\{\mathrm{a}\}$ 中表达的向量 $\mathrm{v}$。

[60] **Displacing (rotating and translating) a vector or a frame.** A transformation matrix $T$, viewed as the pair $(R, p) = (\mathrm{Rot}(\hat{\omega}, \theta), p)$, can act on a frame $T_{sb}$ by rotating it by $\theta$ about an axis $\hat{\omega}$ and translating it by $p$. By a minor abuse of notation, we can extend the $3 \times 3$ rotation operator $R = \mathrm{Rot}(\hat{\omega}, \theta)$ to a $4 \times 4$ transformation matrix that rotates without translating,

$$
\mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} R & 0 \\ 0 & 1 \end{bmatrix},
$$

and we can similarly define a translation operator that translates without rotating,

$$
\mathrm{Trans}(p) = \begin{bmatrix} 1 & 0 & 0 & p_x \\ 0 & 1 & 0 & p_y \\ 0 & 0 & 1 & p_z \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

(To parallel the rotation operator more directly, we could write $\mathrm{Trans}(\hat{p}, \|p\|)$, a translation along the unit direction $\hat{p}$ by a distance $\|p\|$, but we will use the simpler notation with $p = \hat{p}\|p\|$.)

> [60] **使向量或坐标系产生位移（旋转和平移）。** 变换矩阵 $T$ 被看作对偶 $(R, p) = (\mathrm{Rot}(\hat{\omega}, \theta), p)$，可以作用于坐标系 $T_{sb}$，将其绕轴 $\hat{\omega}$ 旋转 $\theta$ 并平移 $p$。略微滥用记号，我们可以将 $3 \times 3$ 旋转算子 $R = \mathrm{Rot}(\hat{\omega}, \theta)$ 扩展为一个只旋转不平移的 $4 \times 4$ 变换矩阵，
>
> $$
> \mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} R & 0 \\ 0 & 1 \end{bmatrix},
> $$
>
> 并且我们可以类似地定义一个只平移不旋转的平移算子，
>
> $$
> \mathrm{Trans}(p) = \begin{bmatrix} 1 & 0 & 0 & p_x \\ 0 & 1 & 0 & p_y \\ 0 & 0 & 1 & p_z \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> $$
>
> （为了更直接地与旋转算子相对应，我们可以写成 $\mathrm{Trans}(\hat{p}, \|p\|)$，即沿单位方向 $\hat{p}$ 平移距离 $\|p\|$，但我们将使用带 $p = \hat{p}\|p\|$ 的更简记号。）

[61] Whether we pre-multiply or post-multiply $T_{sb}$ by $T = (R, p)$ determines whether the $\hat{\omega}$-axis and $p$ are interpreted as in the fixed frame $\{\mathrm{s}\}$ or in the body frame $\{\mathrm{b}\}$:

$$
\begin{align*}
T_{sb'} &= T T_{sb} = \mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta)\,T_{sb} \qquad (\text{fixed frame}) \\
&= \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R R_{sb} & R p_{sb} + p \\ 0 & 1 \end{bmatrix} \tag{3.66} \\[4pt]
T_{sb''} &= T_{sb} T = T_{sb}\,\mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta) \qquad (\text{body frame}) \\
&= \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{sb} R & R_{sb} p + p_{sb} \\ 0 & 1 \end{bmatrix}. \tag{3.67}
\end{align*}
$$

> [61] 是用 $T = (R, p)$ 左乘（前乘）还是右乘（后乘）$T_{sb}$，决定了 $\hat{\omega}$ 轴和 $p$ 是被解释为在固定坐标系 $\{\mathrm{s}\}$ 中还是在本体坐标系 $\{\mathrm{b}\}$ 中：
>
> $$
> \begin{align*}
> T_{sb'} &= T T_{sb} = \mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta)\,T_{sb} \qquad (\text{fixed frame}) \\
> &= \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R R_{sb} & R p_{sb} + p \\ 0 & 1 \end{bmatrix} \tag{3.66} \\[4pt]
> T_{sb''} &= T_{sb} T = T_{sb}\,\mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta) \qquad (\text{body frame}) \\
> &= \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{sb} R & R_{sb} p + p_{sb} \\ 0 & 1 \end{bmatrix}. \tag{3.67}
> \end{align*}
> $$

[62] The fixed-frame transformation (corresponding to pre-multiplication by $T$) can be interpreted as first rotating the $\{\mathrm{b}\}$ frame by $\theta$ about an axis $\hat{\omega}$ in the $\{\mathrm{s}\}$ frame (this rotation will cause the origin of $\{\mathrm{b}\}$ to move if it is not coincident with the origin of $\{\mathrm{s}\}$), then translating it by $p$ in the $\{\mathrm{s}\}$ frame to get a frame $\{\mathrm{b}'\}$. The body-frame transformation (corresponding to post-multiplication by $T$) can be interpreted as first translating $\{\mathrm{b}\}$ by $p$ considered to be in the $\{\mathrm{b}\}$ frame, then rotating about $\hat{\omega}$ in this new body frame (this does not move the origin of the frame) to get $\{\mathrm{b}''\}$.

> [62] 固定坐标系变换（对应于左乘 $T$）可以解释为：首先将 $\{\mathrm{b}\}$ 坐标系绕 $\{\mathrm{s}\}$ 坐标系中的轴 $\hat{\omega}$ 旋转 $\theta$（如果它不与 $\{\mathrm{s}\}$ 的原点重合，此旋转会导致 $\{\mathrm{b}\}$ 的原点移动），然后在 $\{\mathrm{s}\}$ 坐标系中将其平移 $p$，得到坐标系 $\{\mathrm{b}'\}$。本体坐标系变换（对应于右乘 $T$）可以解释为：首先将 $\{\mathrm{b}\}$ 平移被视为在 $\{\mathrm{b}\}$ 坐标系中的 $p$，然后在这个新的本体坐标系中绕 $\hat{\omega}$ 旋转（这不会移动坐标系的原点），得到 $\{\mathrm{b}''\}$。

> 〔原文此处有图：Figure 3.15 — Fixed-frame ($T T_{sb}$) and body-frame ($T_{sb} T$) transformations〕

[63] Fixed-frame and body-frame transformations are illustrated in Figure 3.15 for a transformation $T$ with $\hat{\omega} = (0, 0, 1)$, $\theta = 90^\circ$, and $p = (0, 2, 0)$, yielding

$$
T = (\mathrm{Rot}(\hat{\omega}, \theta), p) = \begin{bmatrix} 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

Beginning with the frame $\{\mathrm{b}\}$ represented by

$$
T_{sb} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & -1 & 0 & -2 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix},
$$

the new frame $\{\mathrm{b}'\}$ achieved by a fixed-frame transformation $T T_{sb}$ and the new frame $\{\mathrm{b}''\}$ achieved by a body-frame transformation $T_{sb} T$ are given by

$$
T T_{sb} = T_{sb'} = \begin{bmatrix} 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 2 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \quad T_{sb} T = T_{sb''} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ -1 & 0 & 0 & -4 \\ 0 & -1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

> [63] 图 3.15 展示了针对 $\hat{\omega} = (0, 0, 1)$、$\theta = 90^\circ$ 且 $p = (0, 2, 0)$ 的变换 $T$ 的固定坐标系变换和本体坐标系变换，由此得到
>
> $$
> T = (\mathrm{Rot}(\hat{\omega}, \theta), p) = \begin{bmatrix} 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> $$
>
> 从由下式表示的坐标系 $\{\mathrm{b}\}$ 开始
>
> $$
> T_{sb} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & -1 & 0 & -2 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix},
> $$
>
> 通过固定坐标系变换 $T T_{sb}$ 得到的新坐标系 $\{\mathrm{b}'\}$ 和通过本体坐标系变换 $T_{sb} T$ 得到的新坐标系 $\{\mathrm{b}''\}$ 由下式给出
>
> $$
> T T_{sb} = T_{sb'} = \begin{bmatrix} 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 2 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \quad T_{sb} T = T_{sb''} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ -1 & 0 & 0 & -4 \\ 0 & -1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> $$

> 〔原文此处有图：Figure 3.16 — Assignment of reference frames（车载机械臂 $\{\mathrm{b}\}$/$\{\mathrm{c}\}$、天花板相机 $\{\mathrm{d}\}$、固定系 $\{\mathrm{a}\}$、目标物体 $\{\mathrm{e}\}$）〕

[64] **Example 3.19.** Figure 3.16 shows a robot arm mounted on a wheeled mobile platform moving in a room, and a camera fixed to the ceiling. Frames $\{\mathrm{b}\}$ and $\{\mathrm{c}\}$ are respectively attached to the wheeled platform and the end-effector of the robot arm, and frame $\{\mathrm{d}\}$ is attached to the camera. A fixed frame $\{\mathrm{a}\}$ has been established, and the robot must pick up an object with body frame $\{\mathrm{e}\}$. Suppose that the transformations $T_{db}$ and $T_{de}$ can be calculated from measurements obtained with the camera. The transformation $T_{bc}$ can be calculated using the arm's joint-angle measurements. The transformation $T_{ad}$ is assumed to be known in advance. Suppose these calculated and known transformations are given as follows:

$$
\begin{aligned}
T_{db} &= \begin{bmatrix} 0 & 0 & -1 & 250 \\ 0 & -1 & 0 & -150 \\ -1 & 0 & 0 & 200 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
T_{de} &= \begin{bmatrix} 0 & 0 & -1 & 300 \\ 0 & -1 & 0 & 100 \\ -1 & 0 & 0 & 120 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
T_{ad} &= \begin{bmatrix} 0 & 0 & -1 & 400 \\ 0 & -1 & 0 & 50 \\ -1 & 0 & 0 & 300 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
T_{bc} &= \begin{bmatrix} 0 & -1/\sqrt{2} & -1/\sqrt{2} & 30 \\ 0 & 1/\sqrt{2} & -1/\sqrt{2} & -40 \\ 1 & 0 & 0 & 25 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
\end{aligned}
$$

In order to calculate how to move the robot arm so as to pick up the object, the configuration of the object relative to the robot hand, $T_{ce}$, must be determined. We know that

$$
T_{ab} T_{bc} T_{ce} = T_{ad} T_{de},
$$

where the only quantity besides $T_{ce}$ not given to us directly is $T_{ab}$. However, since $T_{ab} = T_{ad} T_{db}$, we can determine $T_{ce}$ as follows:

$$
T_{ce} = (T_{ad} T_{db} T_{bc})^{-1} T_{ad} T_{de}.
$$

From the given transformations we obtain

$$
\begin{aligned}
T_{ad} T_{de} &= \begin{bmatrix} 1 & 0 & 0 & 280 \\ 0 & 1 & 0 & -50 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
T_{ad} T_{db} T_{bc} &= \begin{bmatrix} 0 & -1/\sqrt{2} & -1/\sqrt{2} & 230 \\ 0 & 1/\sqrt{2} & -1/\sqrt{2} & 160 \\ 1 & 0 & 0 & 75 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
(T_{ad} T_{db} T_{bc})^{-1} &= \begin{bmatrix} 0 & 0 & 1 & -75 \\ -1/\sqrt{2} & 1/\sqrt{2} & 0 & 70/\sqrt{2} \\ -1/\sqrt{2} & -1/\sqrt{2} & 0 & 390/\sqrt{2} \\ 0 & 0 & 0 & 1 \end{bmatrix},
\end{aligned}
$$

from which $T_{ce}$ is evaluated to be

$$
T_{ce} = \begin{bmatrix} 0 & 0 & 1 & -75 \\ -1/\sqrt{2} & 1/\sqrt{2} & 0 & -260/\sqrt{2} \\ -1/\sqrt{2} & -1/\sqrt{2} & 0 & 160/\sqrt{2} \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

> [64] **例 3.19** 图 3.16 展示了一个安装在房间内移动的轮式移动平台上的机械臂，以及一个固定在天花板上的相机。坐标系 $\{\mathrm{b}\}$ 和 $\{\mathrm{c}\}$ 分别固连在轮式平台和机械臂的末端执行器上，坐标系 $\{\mathrm{d}\}$ 固连在相机上。已经建立了一个固定坐标系 $\{\mathrm{a}\}$，机器人必须拾取一个带有本体坐标系 $\{\mathrm{e}\}$ 的物体。假设变换 $T_{db}$ 和 $T_{de}$ 可以由相机获得的测量值计算得到。变换 $T_{bc}$ 可以利用机械臂的关节角度测量值计算得到。变换 $T_{ad}$ 假定为预先已知。假设这些计算得到的和已知的变换给出如下：
>
> $$
> \begin{aligned}
> T_{db} &= \begin{bmatrix} 0 & 0 & -1 & 250 \\ 0 & -1 & 0 & -150 \\ -1 & 0 & 0 & 200 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
> T_{de} &= \begin{bmatrix} 0 & 0 & -1 & 300 \\ 0 & -1 & 0 & 100 \\ -1 & 0 & 0 & 120 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
> T_{ad} &= \begin{bmatrix} 0 & 0 & -1 & 400 \\ 0 & -1 & 0 & 50 \\ -1 & 0 & 0 & 300 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
> T_{bc} &= \begin{bmatrix} 0 & -1/\sqrt{2} & -1/\sqrt{2} & 30 \\ 0 & 1/\sqrt{2} & -1/\sqrt{2} & -40 \\ 1 & 0 & 0 & 25 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> \end{aligned}
> $$
>
> 为了计算如何移动机械臂以拾取该物体，必须确定物体相对于机器人手部的位形 $T_{ce}$。我们知道
>
> $$
> T_{ab} T_{bc} T_{ce} = T_{ad} T_{de},
> $$
>
> 其中除了 $T_{ce}$ 之外唯一没有直接给出给我们的量是 $T_{ab}$。然而，由于 $T_{ab} = T_{ad} T_{db}$，我们可以按如下方式确定 $T_{ce}$：
>
> $$
> T_{ce} = (T_{ad} T_{db} T_{bc})^{-1} T_{ad} T_{de}.
> $$
>
> 由给定的变换我们得到
>
> $$
> \begin{aligned}
> T_{ad} T_{de} &= \begin{bmatrix} 1 & 0 & 0 & 280 \\ 0 & 1 & 0 & -50 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
> T_{ad} T_{db} T_{bc} &= \begin{bmatrix} 0 & -1/\sqrt{2} & -1/\sqrt{2} & 230 \\ 0 & 1/\sqrt{2} & -1/\sqrt{2} & 160 \\ 1 & 0 & 0 & 75 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
> (T_{ad} T_{db} T_{bc})^{-1} &= \begin{bmatrix} 0 & 0 & 1 & -75 \\ -1/\sqrt{2} & 1/\sqrt{2} & 0 & 70/\sqrt{2} \\ -1/\sqrt{2} & -1/\sqrt{2} & 0 & 390/\sqrt{2} \\ 0 & 0 & 0 & 1 \end{bmatrix},
> \end{aligned}
> $$
>
> 由此求得 $T_{ce}$ 为
>
> $$
> T_{ce} = \begin{bmatrix} 0 & 0 & 1 & -75 \\ -1/\sqrt{2} & 1/\sqrt{2} & 0 & -260/\sqrt{2} \\ -1/\sqrt{2} & -1/\sqrt{2} & 0 & 160/\sqrt{2} \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> $$

## Chapter 4 Forward Kinematics (Intro)

[65] The **forward kinematics** of a robot refers to the calculation of the position and orientation of its end-effector frame from its joint coordinates $\theta$. Figure 4.1 illustrates the forward kinematics problem for a 3R planar open chain. The link lengths are $L_1$, $L_2$, and $L_3$. Choose a fixed frame $\{0\}$ with origin located at the base joint as shown, and assume an end-effector frame $\{4\}$ has been attached to the tip of the third link. The Cartesian position $(x, y)$ and orientation $\phi$ of the end-effector frame as functions of the joint angles $(\theta_1, \theta_2, \theta_3)$ are then given by

$$
\begin{align*}
x &= L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2) + L_3 \cos(\theta_1 + \theta_2 + \theta_3), \tag{4.1} \\
y &= L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2) + L_3 \sin(\theta_1 + \theta_2 + \theta_3), \tag{4.2} \\
\phi &= \theta_1 + \theta_2 + \theta_3. \tag{4.3}
\end{align*}
$$

> [65] 机器人的**正运动学**是指根据其关节坐标 $\theta$ 计算其末端执行器坐标系的位置和朝向。图 4.1 展示了 3R 平面开链的正运动学问题。连杆长度分别为 $L_1$、$L_2$ 和 $L_3$。如图所示选取一个原点位于基座关节处的固定坐标系 $\{0\}$，并假设已在第三个连杆的末端固连了末端执行器坐标系 $\{4\}$。那么，末端执行器坐标系作为关节角 $(\theta_1, \theta_2, \theta_3)$ 函数的笛卡尔位置 $(x, y)$ 和朝向 $\phi$ 由下式给出
>
> $$
> \begin{align*}
> x &= L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2) + L_3 \cos(\theta_1 + \theta_2 + \theta_3), \tag{4.1} \\
> y &= L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2) + L_3 \sin(\theta_1 + \theta_2 + \theta_3), \tag{4.2} \\
> \phi &= \theta_1 + \theta_2 + \theta_3. \tag{4.3}
> \end{align*}
> $$

[66] If one is only interested in the $(x, y)$ position of the end-effector, the robot's task space is then taken to be the $x\text{–}y$-plane, and the forward kinematics would consist of Equations (4.1) and (4.2) only. If the end-effector's position and orientation both matter, the forward kinematics would consist of the three equations (4.1)–(4.3).

> [66] 如果只关心末端执行器的 $(x, y)$ 位置，则机器人的任务空间取为 $x\text{–}y$ 平面，正运动学就仅由式 (4.1) 和式 (4.2) 组成。如果末端执行器的位置和朝向都重要，正运动学就由三个方程 (4.1)–(4.3) 组成。

[67] While the above analysis can be done using only basic trigonometry, it is not difficult to imagine that for more general spatial chains the analysis can become considerably more complicated. A more systematic method of deriving the forward kinematics might involve attaching reference frames to each link; in Figure 4.1 the three link reference frames are respectively labeled $\{1\}$, $\{2\}$, and $\{3\}$. The forward kinematics can then be written as a product of four homogeneous transformation matrices:

$$
T_{04} = T_{01} T_{12} T_{23} T_{34}, \tag{4.4}
$$

> [67] 虽然上述分析仅使用基本三角学就可以完成，但不难想象，对于更一般的空间运动链，分析可能会变得复杂得多。一种推导正运动学的更系统的方法可以涉及将参考坐标系固连到每个连杆上；在图 4.1 中，三个连杆参考坐标系分别标记为 $\{1\}$、$\{2\}$ 和 $\{3\}$。于是正运动学可以写成四个齐次变换矩阵的乘积：
>
> $$
> T_{04} = T_{01} T_{12} T_{23} T_{34}, \tag{4.4}
> $$

> 〔原文此处有图：Figure 4.1 — Forward kinematics of a 3R planar open chain（每个连杆坐标系标出 $\hat{\mathrm{x}}$ 和 $\hat{\mathrm{y}}$ 轴，$\hat{\mathrm{z}}$ 轴平行指向纸外）〕

[68] where

$$
\begin{aligned}
T_{01} &= \begin{bmatrix} \cos\theta_1 & -\sin\theta_1 & 0 & 0 \\ \sin\theta_1 & \cos\theta_1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
T_{12} &= \begin{bmatrix} \cos\theta_2 & -\sin\theta_2 & 0 & L_1 \\ \sin\theta_2 & \cos\theta_2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
T_{23} &= \begin{bmatrix} \cos\theta_3 & -\sin\theta_3 & 0 & L_2 \\ \sin\theta_3 & \cos\theta_3 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
T_{34} &= \begin{bmatrix} 1 & 0 & 0 & L_3 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
\end{aligned} \tag{4.5}
$$

Observe that $T_{34}$ is constant and that each remaining $T_{i-1,i}$ depends only on the joint variable $\theta_i$.

> [68] 其中
>
> $$
> \begin{aligned}
> T_{01} &= \begin{bmatrix} \cos\theta_1 & -\sin\theta_1 & 0 & 0 \\ \sin\theta_1 & \cos\theta_1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
> T_{12} &= \begin{bmatrix} \cos\theta_2 & -\sin\theta_2 & 0 & L_1 \\ \sin\theta_2 & \cos\theta_2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \\
> T_{23} &= \begin{bmatrix} \cos\theta_3 & -\sin\theta_3 & 0 & L_2 \\ \sin\theta_3 & \cos\theta_3 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, &
> T_{34} &= \begin{bmatrix} 1 & 0 & 0 & L_3 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
> \end{aligned} \tag{4.5}
> $$
>
> 注意到 $T_{34}$ 是常量，而其余每一个 $T_{i-1,i}$ 都只依赖于关节变量 $\theta_i$。

> 〔编者注：原文 p.136–138 中间的 Eq. (4.6)–(4.11) 为旋量与指数积（PoE）引入推导，按 W03 范围边界留待 KIN-09，此处跳过，仅保留结尾关于两种表示法对比的小结段。〕

[69] In this chapter we consider the forward kinematics of general open chains. One widely used representation for the forward kinematics of open chains relies on the **Denavit–Hartenberg parameters** (D–H parameters), and this representation uses Equation (4.4). Another representation relies on the **product of exponentials** (PoE) formula, which corresponds to Equation (4.10). The advantage of the D–H representation is that it requires the minimum number of parameters to describe the robot's kinematics: for an $n$-joint robot, it uses $3n$ numbers to describe the robot's structure and $n$ numbers to describe the joint values. The PoE representation is not minimal (it requires $6n$ numbers to describe the $n$ screw axes, in addition to the $n$ joint values), but it has advantages over the D–H representation (e.g., no link frames are necessary) and it is our preferred choice of forward kinematics representation. The D–H representation, and its relationship to the PoE representation, is described in Appendix C.

> [69] 在本章中，我们考虑一般开链的正运动学。一种广泛使用的开链正运动学表示依赖 **Denavit–Hartenberg 参数**（D–H 参数），并且这种表示使用式 (4.4)。另一种表示依赖**指数积**（PoE）公式，它对应于式 (4.10)。D–H 表示的优势在于它只需最少数量的参数即可描述机器人的运动学：对于一个 $n$ 关节机器人，它用 $3n$ 个数来描述机器人的结构，并用 $n$ 个数来描述关节值。PoE 表示不是极小的（除了 $n$ 个关节值之外，它还需要 $6n$ 个数来描述 $n$ 个螺旋轴），但它相比 D–H 表示具有优势（例如不需要连杆坐标系），并且是我们首选的正运动学表示。D–H 表示及其与 PoE 表示的关系在附录 C 中描述。
