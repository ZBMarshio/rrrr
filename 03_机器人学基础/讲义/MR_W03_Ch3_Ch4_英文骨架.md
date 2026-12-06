# MR W03 第三、四章选读英文骨架（Modern Robotics, 2nd preprint）

> 原文：`/home/m/桌面/rrrr/MR-v2.pdf`（`3.2.1` 旋转矩阵、`3.3.1` 齐次变换矩阵、`Chapter 4` 正运动学导言；服务讲义 [KIN-01](KIN-01_坐标与变换方向.md)、[KIN-02](KIN-02_旋转位姿与四元数.md)、[KIN-04](KIN-04_正运动学FK.md)）
>
> 用法：原文块以 `[n]` 开头。翻译时只需按 `[n] 中文译文` 一行一条交回，英文原文与公式不用重抄。**不要把译文写进英文块的行间，也不要改动 `[n]` 编号与 `$...$` / `$$...$$` LaTeX 公式。**
>
> 提醒：教材中下标写为 $T_{sb}$、$R_{ab}$ 等，对应本仓库讲义里的 `T_A_B`（从右往左消下标）；阅读时先对上这一点即可。

## 3.2.1 Rotation Matrices

> 〔原文此处有图：Figure 3.6 — Mathematical description of position and orientation（固定坐标系 $\{\hat{\mathrm{x}}_s, \hat{\mathrm{y}}_s, \hat{\mathrm{z}}_s\}$ 与物体坐标系 $\{\hat{\mathrm{x}}_b, \hat{\mathrm{y}}_b, \hat{\mathrm{z}}_b\}$ 及向量 $p$）〕

[1] We argued earlier that, of the nine entries in the rotation matrix $R$, only three can be chosen independently. We begin by expressing a set of six explicit constraints on the entries of $R$. Recall that the three columns of $R$ correspond to the body-frame unit axes $\{\hat{\mathrm{x}}_b, \hat{\mathrm{y}}_b, \hat{\mathrm{z}}_b\}$. The following conditions must therefore be satisfied.

[2] (a) The unit norm condition: $\hat{\mathrm{x}}_b$, $\hat{\mathrm{y}}_b$, and $\hat{\mathrm{z}}_b$ are all unit vectors, i.e.,

$$
\begin{aligned}
r_{11}^2 + r_{21}^2 + r_{31}^2 &= 1, \\
r_{12}^2 + r_{22}^2 + r_{32}^2 &= 1, \\
r_{13}^2 + r_{23}^2 + r_{33}^2 &= 1.
\end{aligned} \tag{3.17}
$$

[3] (b) The orthogonality condition: $\hat{\mathrm{x}}_b \cdot \hat{\mathrm{y}}_b = \hat{\mathrm{x}}_b \cdot \hat{\mathrm{z}}_b = \hat{\mathrm{y}}_b \cdot \hat{\mathrm{z}}_b = 0$ (here $\cdot$ denotes the inner product), or

$$
\begin{aligned}
r_{11}r_{12} + r_{21}r_{22} + r_{31}r_{32} &= 0, \\
r_{12}r_{13} + r_{22}r_{23} + r_{32}r_{33} &= 0, \\
r_{11}r_{13} + r_{21}r_{23} + r_{31}r_{33} &= 0.
\end{aligned} \tag{3.18}
$$

[4] These six constraints can be expressed more compactly as a single set of constraints on the matrix $R$,

$$
R^{\mathrm{T}} R = I, \tag{3.19}
$$

where $R^{\mathrm{T}}$ denotes the transpose of $R$ and $I$ denotes the identity matrix.

[5] There is still the matter of accounting for the fact that the frame is right-handed (i.e., $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = \hat{\mathrm{z}}_b$, where $\times$ denotes the cross product) rather than left-handed (i.e., $\hat{\mathrm{x}}_b \times \hat{\mathrm{y}}_b = -\hat{\mathrm{z}}_b$); our six equality constraints above do not distinguish between right- and left-handed frames. We recall the following formula for evaluating the determinant of a $3 \times 3$ matrix $M$: denoting the three columns of $M$ by $a$, $b$, and $c$, respectively, its determinant is given by

$$
\det M = a^{\mathrm{T}}(b \times c) = c^{\mathrm{T}}(a \times b) = b^{\mathrm{T}}(c \times a). \tag{3.20}
$$

[6] Substituting the columns for $R$ into this formula then leads to the constraint

$$
\det R = 1. \tag{3.21}
$$

[7] Note that, had the frame been left-handed, we would have $\det R = -1$. In summary, the six equality constraints represented by Equation (3.19) imply that $\det R = \pm 1$; imposing the additional constraint $\det R = 1$ means that only right-handed frames are allowed. The constraint $\det R = 1$ does not change the number of independent continuous variables needed to parametrize $R$.

[8] The set of $3 \times 3$ rotation matrices forms the **special orthogonal group** $SO(3)$, which we now formally define.

[9] **Definition 3.1.** The **special orthogonal group** $SO(3)$, also known as the group of rotation matrices, is the set of all $3 \times 3$ real matrices $R$ that satisfy (i) $R^{\mathrm{T}}R = I$ and (ii) $\det R = 1$.

[10] The set of $2 \times 2$ rotation matrices is a subgroup of $SO(3)$ and is denoted $SO(2)$.

[11] **Definition 3.2.** The **special orthogonal group** $SO(2)$ is the set of all $2 \times 2$ real matrices $R$ that satisfy (i) $R^{\mathrm{T}}R = I$ and (ii) $\det R = 1$.

[12] From the definition it follows that every $R \in SO(2)$ can be written

$$
R = \begin{bmatrix} r_{11} & r_{12} \\ r_{21} & r_{22} \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix},
$$

where $\theta \in [0, 2\pi)$. The elements of $SO(2)$ represent planar orientations and the elements of $SO(3)$ represent spatial orientations.

### 3.2.1.1 Properties of Rotation Matrices

[13] The sets of rotation matrices $SO(2)$ and $SO(3)$ are called groups because they satisfy the properties required of a mathematical group. Specifically, a group consists of a set of elements and an operation on two elements (matrix multiplication for $SO(n)$) such that, for all $A, B$ in the group, the following properties are satisfied:
- **closure:** $AB$ is also in the group.
- **associativity:** $(AB)C = A(BC)$.
- **identity element existence:** There exists an element $I$ in the group (the identity matrix for $SO(n)$) such that $AI = IA = A$.
- **inverse element existence:** There exists an element $A^{-1}$ in the group such that $AA^{-1} = A^{-1}A = I$.

[14] Proofs of these properties are given below, using the fact that the identity matrix $I$ is a trivial example of a rotation matrix.

[15] **Proposition 3.3.** *The inverse of a rotation matrix $R \in SO(3)$ is also a rotation matrix, and it is equal to the transpose of $R$, i.e., $R^{-1} = R^{\mathrm{T}}$.*
*Proof.* The condition $R^{\mathrm{T}}R = I$ implies that $R^{-1} = R^{\mathrm{T}}$ and $RR^{\mathrm{T}} = I$. Since $\det R^{\mathrm{T}} = \det R = 1$, $R^{\mathrm{T}}$ is also a rotation matrix.

[16] **Proposition 3.4.** *The product of two rotation matrices is a rotation matrix.*
*Proof.* Given $R_1, R_2 \in SO(3)$, their product $R_1 R_2$ satisfies $(R_1 R_2)^{\mathrm{T}}(R_1 R_2) = R_2^{\mathrm{T}} R_1^{\mathrm{T}} R_1 R_2 = R_2^{\mathrm{T}} R_2 = I$. Further, $\det R_1 R_2 = \det R_1 \cdot \det R_2 = 1$. Thus $R_1 R_2$ satisfies the conditions for a rotation matrix.

[17] **Proposition 3.5.** *Multiplication of rotation matrices is associative, $(R_1 R_2) R_3 = R_1 (R_2 R_3)$, but generally not commutative, $R_1 R_2 \neq R_2 R_1$. For the special case of rotation matrices in $SO(2)$, rotations commute.*
*Proof.* Associativity and noncommutativity follows from the properties of matrix multiplication in linear algebra. Commutativity for planar rotations follows from a direct calculation.

[18] Another important property is that the action of a rotation matrix on a vector (e.g., rotating the vector) does not change the length of the vector.

[19] **Proposition 3.6.** *For any vector $x \in \mathbb{R}^3$ and $R \in SO(3)$, the vector $y = Rx$ has the same length as $x$.*
*Proof.* This follows from $\|y\|^2 = y^{\mathrm{T}} y = (Rx)^{\mathrm{T}} Rx = x^{\mathrm{T}} R^{\mathrm{T}} R x = x^{\mathrm{T}} x = \|x\|^2$.

### 3.2.1.2 Uses of Rotation Matrices

[20] Analogously to the discussion after Equations (3.10) and (3.11) in Section 3.1, there are three major uses for a rotation matrix $R$:
(a) to represent an orientation;
(b) to change the reference frame in which a vector or a frame is represented;
(c) to rotate a vector or a frame.

[21] In the first use, $R$ is thought of as representing a frame; in the second and third uses, $R$ is thought of as an operator that acts on a vector or frame (changing its reference frame or rotating it).

[22] To illustrate these uses, refer to Figure 3.7, which shows three different coordinate frames — $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$ — representing the same space. These frames are chosen to have the same origin, since we are only representing orientations, but, to make the axes clear, the figure shows the same space drawn three times.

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

[24] **Representing an orientation** When we write $R_c$, we are implicitly referring to the orientation of frame $\{\mathrm{c}\}$ relative to the fixed frame $\{\mathrm{s}\}$. We can be more explicit about this by writing it as $R_{sc}$: we are representing the frame $\{\mathrm{c}\}$ of the second subscript relative to the frame $\{\mathrm{s}\}$ of the first subscript. This notation allows us to express one frame relative to another that is not $\{\mathrm{s}\}$; for example, $R_{bc}$ is the orientation of $\{\mathrm{c}\}$ relative to $\{\mathrm{b}\}$.

[25] If there is no possibility of confusion regarding the frames involved, we may simply write $R$.

[26] Inspecting Figure 3.7, we see that

$$
R_{ac} = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{ca} = \begin{bmatrix} 0 & 0 & 1 \\ -1 & 0 & 0 \\ 0 & -1 & 0 \end{bmatrix}.
$$

[27] A simple calculation shows that $R_{ac} R_{ca} = I$; that is, $R_{ac} = R_{ca}^{-1}$ or, equivalently, from Proposition 3.3, $R_{ac} = R_{ca}^{\mathrm{T}}$. In fact, for any two frames $\{\mathrm{d}\}$ and $\{\mathrm{e}\}$,

$$
R_{de} = R_{ed}^{-1} = R_{ed}^{\mathrm{T}}.
$$

You can verify this fact using any two frames in Figure 3.7.

[28] **Changing the reference frame** The rotation matrix $R_{ab}$ represents the orientation of $\{\mathrm{b}\}$ in $\{\mathrm{a}\}$, and $R_{bc}$ represents the orientation of $\{\mathrm{c}\}$ in $\{\mathrm{b}\}$. A straightforward calculation shows that the orientation of $\{\mathrm{c}\}$ in $\{\mathrm{a}\}$ can be computed as

$$
R_{ac} = R_{ab} R_{bc}. \tag{3.22}
$$

[29] In the previous equation, $R_{bc}$ can be viewed as a representation of the orientation of $\{\mathrm{c}\}$, while $R_{ab}$ can be viewed as a mathematical operator that changes the reference frame from $\{\mathrm{b}\}$ to $\{\mathrm{a}\}$, i.e.,

$$
R_{ac} = R_{ab} R_{bc} = \text{change\_reference\_frame\_from\_}\{\mathrm{b}\}\text{\_to\_}\{\mathrm{a}\}(R_{bc}).
$$

[30] A subscript cancellation rule helps us to remember this property. When multiplying two rotation matrices, if the second subscript of the first matrix matches the first subscript of the second matrix, the two subscripts "cancel" and a change of reference frame is achieved:

$$
R_{ab} R_{bc} = R_{a\cancel{b}} R_{\cancel{b}c} = R_{ac}.
$$

[31] A rotation matrix is just a collection of three unit vectors, so the reference frame of a vector can also be changed by a rotation matrix using a modified version of the subscript cancellation rule:

$$
R_{ab} p_b = R_{a\cancel{b}} p_{\cancel{b}} = p_a.
$$

You can verify these properties using the frames and points in Figure 3.7.

[32] **Rotating a vector or a frame** The final use of a rotation matrix is to rotate a vector or a frame. Figure 3.8 shows a frame $\{\mathrm{c}\}$ initially aligned with $\{\mathrm{s}\}$ with axes $\{\hat{\mathrm{x}}, \hat{\mathrm{y}}, \hat{\mathrm{z}}\}$. If we rotate the frame $\{\mathrm{c}\}$ about a unit axis $\hat{\omega}$ by an amount $\theta$, the new frame, $\{\mathrm{c}'\}$ (light gray), has coordinate axes $\{\hat{\mathrm{x}}', \hat{\mathrm{y}}', \hat{\mathrm{z}}'\}$. The rotation matrix $R = R_{sc'}$ represents the orientation of $\{\mathrm{c}'\}$ relative to $\{\mathrm{s}\}$, but instead we can think of it as representing the rotation operation that takes $\{\mathrm{s}\}$ to $\{\mathrm{c}'\}$. Emphasizing our view of $R$ as a rotation operator, instead of as an orientation, we can write

$$
R = \mathrm{Rot}(\hat{\omega}, \theta),
$$

meaning the operation that rotates the orientation represented by the identity matrix to the orientation represented by $R$.

> 〔原文此处有图：Figure 3.8 — A coordinate frame with axes $\{\hat{\mathrm{x}}, \hat{\mathrm{y}}, \hat{\mathrm{z}}\}$ rotated by $\theta$ about a unit axis $\hat{\omega}$〕

[33] Examples of rotation operations about coordinate frame axes are

$$
\mathrm{Rot}(\hat{\mathrm{x}}, \theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{y}}, \theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}, \quad \mathrm{Rot}(\hat{\mathrm{z}}, \theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

[34] More generally, as we will see in Section 3.2.3.3, for $\hat{\omega} = (\hat{\omega}_1, \hat{\omega}_2, \hat{\omega}_3)$,

$$
\mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} \mathrm{c}_\theta + \hat{\omega}_1^2(1 - \mathrm{c}_\theta) & \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) - \hat{\omega}_3\mathrm{s}_\theta & \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_2\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_2(1 - \mathrm{c}_\theta) + \hat{\omega}_3\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_2^2(1 - \mathrm{c}_\theta) & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_1\mathrm{s}_\theta \\ \hat{\omega}_1\hat{\omega}_3(1 - \mathrm{c}_\theta) - \hat{\omega}_2\mathrm{s}_\theta & \hat{\omega}_2\hat{\omega}_3(1 - \mathrm{c}_\theta) + \hat{\omega}_1\mathrm{s}_\theta & \mathrm{c}_\theta + \hat{\omega}_3^2(1 - \mathrm{c}_\theta) \end{bmatrix},
$$

where $\mathrm{s}_\theta = \sin\theta$ and $\mathrm{c}_\theta = \cos\theta$. Any $R \in SO(3)$ can be obtained by rotating from the identity matrix by some $\theta$ about some $\hat{\omega}$. Note also that $\mathrm{Rot}(\hat{\omega}, \theta) = \mathrm{Rot}(-\hat{\omega}, -\theta)$.

[35] Now, say that $R_{sb}$ represents some $\{\mathrm{b}\}$ relative to $\{\mathrm{s}\}$ and that we want to rotate $\{\mathrm{b}\}$ by $\theta$ about a unit axis $\hat{\omega}$, i.e., by a rotation $R = \mathrm{Rot}(\hat{\omega}, \theta)$. To be clear about what we mean, we have to specify whether the axis of rotation $\hat{\omega}$ is expressed in $\{\mathrm{s}\}$ coordinates or $\{\mathrm{b}\}$ coordinates. Depending on our choice, the same numerical $\hat{\omega}$ (and therefore the same numerical $R$) corresponds to different rotation axes in the underlying space, unless the $\{\mathrm{s}\}$ and $\{\mathrm{b}\}$ frames are aligned. Letting $\{\mathrm{b}'\}$ be the new frame after a rotation by $\theta$ about $\hat{\omega}_s = \hat{\omega}$ (the rotation axis $\hat{\omega}$ is considered to be in the fixed frame, $\{\mathrm{s}\}$), and letting $\{\mathrm{b}''\}$ be the new frame after a rotation by $\theta$ about $\hat{\omega}_b = \hat{\omega}$ (the rotation axis $\hat{\omega}$ is considered to be in the body frame $\{\mathrm{b}\}$), representations of these new frames can be calculated as

$$
\begin{aligned}
R_{sb'} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{s}\}\text{\_frame}(R_{sb}) = R R_{sb} \tag{3.23} \\
R_{sb''} &= \text{rotate\_by\_}R\text{\_in\_}\{\mathrm{b}\}\text{\_frame}(R_{sb}) = R_{sb} R. \tag{3.24}
\end{aligned}
$$

[36] In other words, premultiplying by $R = \mathrm{Rot}(\hat{\omega}, \theta)$ yields a rotation about an axis $\hat{\omega}$ considered to be in the fixed frame, and postmultiplying by $R$ yields a rotation about $\hat{\omega}$ considered as being in the body frame.

[37] Rotation by $R$ in the $\{\mathrm{s}\}$ frame and in the $\{\mathrm{b}\}$ frame is illustrated in Figure 3.9.

> 〔原文此处有图：Figure 3.9 — $RR_{sb}$ (fixed frame rotation about $\hat{\mathrm{z}}_s$) vs $R_{sb}R$ (body frame rotation about $\hat{\mathrm{z}}_b$)〕

[38] To rotate a vector $v$, note that there is only one frame involved, the frame in which $v$ is represented, and therefore $\hat{\omega}$ must be interpreted as being in this frame. The rotated vector $v'$, in that same frame, is

$$
v' = R v.
$$

## 3.3.1 Homogeneous Transformation Matrices

[39] We now consider representations for the combined orientation and position of a rigid body. A natural choice would be to use a rotation matrix $R \in SO(3)$ to represent the orientation of the body frame $\{\mathrm{b}\}$ in the fixed frame $\{\mathrm{s}\}$ and a vector $p \in \mathbb{R}^3$ to represent the origin of $\{\mathrm{b}\}$ in $\{\mathrm{s}\}$. Rather than identifying $R$ and $p$ separately, we package them into a single matrix as follows.

[40] **Definition 3.13.** The **special Euclidean group** $SE(3)$, also known as the group of **rigid-body motions** or **homogeneous transformation matrices** in $\mathbb{R}^3$, is the set of all $4 \times 4$ real matrices $T$ of the form

$$
T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} r_{11} & r_{12} & r_{13} & p_1 \\ r_{21} & r_{22} & r_{23} & p_2 \\ r_{31} & r_{32} & r_{33} & p_3 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \tag{3.62}
$$

where $R \in SO(3)$ and $p \in \mathbb{R}^3$ is a column vector.

[41] An element $T \in SE(3)$ will sometimes be denoted $(R, p)$. In this section we will establish some basic properties of $SE(3)$ and explain why we package $R$ and $p$ into this matrix form.

[42] Many robotic mechanisms we have encountered thus far are planar. With planar rigid-body motions in mind, we make the following definition:

[43] **Definition 3.14.** The **special Euclidean group** $SE(2)$ is the set of all $3 \times 3$ real matrices $T$ of the form

$$
T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}, \tag{3.63}
$$

where $R \in SO(2)$, $p \in \mathbb{R}^2$, and $0$ denotes a row vector of two zeros.

[44] A matrix $T \in SE(2)$ is always of the form

$$
T = \begin{bmatrix} r_{11} & r_{12} & p_1 \\ r_{21} & r_{22} & p_2 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta & p_1 \\ \sin\theta & \cos\theta & p_2 \\ 0 & 0 & 1 \end{bmatrix},
$$

where $\theta \in [0, 2\pi)$.

### 3.3.1.1 Properties of Transformation Matrices

[45] We now list some basic properties of transformation matrices, which can be proven by calculation. First, the identity $I$ is a trivial example of a transformation matrix. The first three properties confirm that $SE(3)$ is a group.

[46] **Proposition 3.15.** *The inverse of a transformation matrix $T \in SE(3)$ is also a transformation matrix, and it has the following form:*

$$
T^{-1} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} R^{\mathrm{T}} & -R^{\mathrm{T}}p \\ 0 & 1 \end{bmatrix}. \tag{3.64}
$$

[47] **Proposition 3.16.** *The product of two transformation matrices is also a transformation matrix.*

[48] **Proposition 3.17.** *The multiplication of transformation matrices is associative, so that $(T_1 T_2) T_3 = T_1 (T_2 T_3)$, but generally not commutative: $T_1 T_2 \neq T_2 T_1$.*

[49] Before stating the next proposition, we note that, just as in Section 3.1, it is often useful to calculate the quantity $Rx + p$, where $x \in \mathbb{R}^3$ and $(R, p)$ represents $T$. If we append a '1' to $x$, making it a four-dimensional vector, this computation can be performed as a single matrix multiplication:

$$
T \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ 1 \end{bmatrix} = \begin{bmatrix} Rx + p \\ 1 \end{bmatrix}. \tag{3.65}
$$

[50] The vector $[x^{\mathrm{T}}\ 1]^{\mathrm{T}}$ is the representation of $x$ in **homogeneous coordinates**, and accordingly $T \in SE(3)$ is called a **homogeneous transformation**. When, by an abuse of notation, we write $Tx$, we mean $Rx + p$.

[51] **Proposition 3.18.** *Given $T = (R, p) \in SE(3)$ and $x, y \in \mathbb{R}^3$, the following hold:*
*(a) $\|Tx - Ty\| = \|x - y\|$, where $\|\cdot\|$ denotes the standard Euclidean norm in $\mathbb{R}^3$, i.e., $\|x\| = \sqrt{x^{\mathrm{T}}x}$.*
*(b) $\langle Tx - Tz, Ty - Tz \rangle = \langle x - z, y - z \rangle$ for all $z \in \mathbb{R}^3$, where $\langle \cdot, \cdot \rangle$ denotes the standard Euclidean inner product in $\mathbb{R}^3$, $\langle x, y \rangle = x^{\mathrm{T}}y$.*

[52] In Proposition 3.18, $T$ is regarded as a transformation on points in $\mathbb{R}^3$; $T$ transforms a point $x$ to $Tx$. Property (a) then asserts that $T$ preserves distances, while property (b) asserts that $T$ preserves angles. Specifically, if $x, y, z \in \mathbb{R}^3$ represent the three vertices of a triangle then the triangle formed by the transformed vertices $\{Tx, Ty, Tz\}$ has the same set of lengths and angles as those of the triangle $\{x, y, z\}$ (the two triangles are said to be *isometric*). One can easily imagine taking $\{x, y, z\}$ to be the points on a rigid body, in which case $\{Tx, Ty, Tz\}$ represents a displaced version of the rigid body. It is in this sense that $SE(3)$ can be identified with rigid-body motions.

### 3.3.1.2 Uses of Transformation Matrices

[53] As was the case for rotation matrices, there are three major uses for a transformation matrix $T$:
(a) to represent the configuration (position and orientation) of a rigid body;
(b) to change the reference frame in which a vector or frame is represented;
(c) to displace a vector or frame.

[54] In the first use, $T$ is thought of as representing the configuration of a frame; in the second and third uses, $T$ is thought of as an operator that acts to change the reference frame or to move a vector or a frame.

[55] To illustrate these uses, we refer to the three reference frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, and the point $\mathrm{v}$, in Figure 3.14. The frames were chosen in such a way that the alignment of their axes is clear, allowing the visual confirmation of calculations.

> 〔原文此处有图：Figure 3.14 — Three reference frames in space $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, $\{\mathrm{c}\}$, and a point $\mathrm{v}$ represented in $\{\mathrm{b}\}$ as $v_b = (0, 0, 1.5)$〕

[56] **Representing a configuration.** The fixed frame $\{\mathrm{s}\}$ is coincident with $\{\mathrm{a}\}$ and the frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, represented by $T_{sa} = (R_{sa}, p_{sa})$, $T_{sb} = (R_{sb}, p_{sb})$, and $T_{sc} = (R_{sc}, p_{sc})$, respectively, can be expressed relative to $\{\mathrm{s}\}$ by the rotations

$$
R_{sa} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad R_{sb} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & -1 & 0 \\ 1 & 0 & 0 \end{bmatrix}, \quad R_{sc} = \begin{bmatrix} -1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}.
$$

The location of the origin of each frame relative to $\{\mathrm{s}\}$ can be written

$$
p_{sa} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \quad p_{sb} = \begin{bmatrix} 0 \\ -2 \\ 0 \end{bmatrix}, \quad p_{sc} = \begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix}.
$$

[57] Since $\{\mathrm{a}\}$ is collocated with $\{\mathrm{s}\}$, the transformation matrix $T_{sa}$ constructed from $(R_{sa}, p_{sa})$ is the identity matrix. Any frame can be expressed relative to any other frame, not just to $\{\mathrm{s}\}$; for example, $T_{bc} = (R_{bc}, p_{bc})$ represents $\{\mathrm{c}\}$ relative to $\{\mathrm{b}\}$:

$$
R_{bc} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & -1 \\ -1 & 0 & 0 \end{bmatrix}, \quad p_{bc} = \begin{bmatrix} 0 \\ -3 \\ -1 \end{bmatrix}.
$$

[58] It can also be shown, using Proposition 3.15, that

$$
T_{de} = T_{ed}^{-1}
$$

for any two frames $\{\mathrm{d}\}$ and $\{\mathrm{e}\}$.

[59] **Changing the reference frame of a vector or a frame.** By a subscript cancellation rule analogous to that for rotations, for any three reference frames $\{\mathrm{a}\}$, $\{\mathrm{b}\}$, and $\{\mathrm{c}\}$, and any vector $\mathrm{v}$ expressed in $\{\mathrm{b}\}$ as $v_b$,

$$
\begin{aligned}
T_{ab} T_{bc} &= T_{a\cancel{b}} T_{\cancel{b}c} = T_{ac} \\
T_{ab} v_b &= T_{a\cancel{b}} v_{\cancel{b}} = v_a,
\end{aligned}
$$

where $v_a$ is the vector $\mathrm{v}$ expressed in $\{\mathrm{a}\}$.

[60] **Displacing (rotating and translating) a vector or a frame.** A transformation matrix $T$, viewed as the pair $(R, p) = (\mathrm{Rot}(\hat{\omega}, \theta), p)$, can act on a frame $T_{sb}$ by rotating it by $\theta$ about an axis $\hat{\omega}$ and translating it by $p$. By a minor abuse of notation, we can extend the $3 \times 3$ rotation operator $R = \mathrm{Rot}(\hat{\omega}, \theta)$ to a $4 \times 4$ transformation matrix that rotates without translating,

$$
\mathrm{Rot}(\hat{\omega}, \theta) = \begin{bmatrix} R & 0 \\ 0 & 1 \end{bmatrix},
$$

and we can similarly define a translation operator that translates without rotating,

$$
\mathrm{Trans}(p) = \begin{bmatrix} 1 & 0 & 0 & p_x \\ 0 & 1 & 0 & p_y \\ 0 & 0 & 1 & p_z \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

(To parallel the rotation operator more directly, we could write $\mathrm{Trans}(\hat{p}, \|p\|)$, a translation along the unit direction $\hat{p}$ by a distance $\|p\|$, but we will use the simpler notation with $p = \hat{p}\|p\|$.)

[61] Whether we pre-multiply or post-multiply $T_{sb}$ by $T = (R, p)$ determines whether the $\hat{\omega}$-axis and $p$ are interpreted as in the fixed frame $\{\mathrm{s}\}$ or in the body frame $\{\mathrm{b}\}$:

$$
\begin{aligned}
T_{sb'} &= T T_{sb} = \mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta)\,T_{sb} \qquad (\text{fixed frame}) \\
&= \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R R_{sb} & R p_{sb} + p \\ 0 & 1 \end{bmatrix} \tag{3.66} \\[4pt]
T_{sb''} &= T_{sb} T = T_{sb}\,\mathrm{Trans}(p)\,\mathrm{Rot}(\hat{\omega}, \theta) \qquad (\text{body frame}) \\
&= \begin{bmatrix} R_{sb} & p_{sb} \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{sb} R & R_{sb} p + p_{sb} \\ 0 & 1 \end{bmatrix}. \tag{3.67}
\end{aligned}
$$

[62] The fixed-frame transformation (corresponding to pre-multiplication by $T$) can be interpreted as first rotating the $\{\mathrm{b}\}$ frame by $\theta$ about an axis $\hat{\omega}$ in the $\{\mathrm{s}\}$ frame (this rotation will cause the origin of $\{\mathrm{b}\}$ to move if it is not coincident with the origin of $\{\mathrm{s}\}$), then translating it by $p$ in the $\{\mathrm{s}\}$ frame to get a frame $\{\mathrm{b}'\}$. The body-frame transformation (corresponding to post-multiplication by $T$) can be interpreted as first translating $\{\mathrm{b}\}$ by $p$ considered to be in the $\{\mathrm{b}\}$ frame, then rotating about $\hat{\omega}$ in this new body frame (this does not move the origin of the frame) to get $\{\mathrm{b}''\}$.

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

## Chapter 4 Forward Kinematics (Intro)

[65] The **forward kinematics** of a robot refers to the calculation of the position and orientation of its end-effector frame from its joint coordinates $\theta$. Figure 4.1 illustrates the forward kinematics problem for a 3R planar open chain. The link lengths are $L_1$, $L_2$, and $L_3$. Choose a fixed frame $\{0\}$ with origin located at the base joint as shown, and assume an end-effector frame $\{4\}$ has been attached to the tip of the third link. The Cartesian position $(x, y)$ and orientation $\phi$ of the end-effector frame as functions of the joint angles $(\theta_1, \theta_2, \theta_3)$ are then given by

$$
\begin{aligned}
x &= L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2) + L_3 \cos(\theta_1 + \theta_2 + \theta_3), \tag{4.1} \\
y &= L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2) + L_3 \sin(\theta_1 + \theta_2 + \theta_3), \tag{4.2} \\
\phi &= \theta_1 + \theta_2 + \theta_3. \tag{4.3}
\end{aligned}
$$

[66] If one is only interested in the $(x, y)$ position of the end-effector, the robot's task space is then taken to be the $x\text{–}y$-plane, and the forward kinematics would consist of Equations (4.1) and (4.2) only. If the end-effector's position and orientation both matter, the forward kinematics would consist of the three equations (4.1)–(4.3).

[67] While the above analysis can be done using only basic trigonometry, it is not difficult to imagine that for more general spatial chains the analysis can become considerably more complicated. A more systematic method of deriving the forward kinematics might involve attaching reference frames to each link; in Figure 4.1 the three link reference frames are respectively labeled $\{1\}$, $\{2\}$, and $\{3\}$. The forward kinematics can then be written as a product of four homogeneous transformation matrices:

$$
T_{04} = T_{01} T_{12} T_{23} T_{34}, \tag{4.4}
$$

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

> 〔编者注：原文 p.136–138 中间的 Eq. (4.6)–(4.11) 为旋量与指数积（PoE）引入推导，按 W03 范围边界留待 KIN-09，此处跳过，仅保留结尾关于两种表示法对比的小结段。〕

[69] In this chapter we consider the forward kinematics of general open chains. One widely used representation for the forward kinematics of open chains relies on the **Denavit–Hartenberg parameters** (D–H parameters), and this representation uses Equation (4.4). Another representation relies on the **product of exponentials** (PoE) formula, which corresponds to Equation (4.10). The advantage of the D–H representation is that it requires the minimum number of parameters to describe the robot's kinematics: for an $n$-joint robot, it uses $3n$ numbers to describe the robot's structure and $n$ numbers to describe the joint values. The PoE representation is not minimal (it requires $6n$ numbers to describe the $n$ screw axes, in addition to the $n$ joint values), but it has advantages over the D–H representation (e.g., no link frames are necessary) and it is our preferred choice of forward kinematics representation. The D–H representation, and its relationship to the PoE representation, is described in Appendix C.
