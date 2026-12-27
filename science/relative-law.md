# A relative law for environment reconstruction

[Model](model.md) · [Sharpness](sharpness.md) · [Overview](../README.md)

Noise branches can arrive in two orders. A simulator that reproduces each branch separately must also reproduce the coherence between them. The obstruction is a difference of ordered products. The useful products involve Kraus operators **relative to the dominant branch**.

## Statement

Use the [full diamond norm convention](model.md). After a receiver unitary, let $`K_0=P\gt 0`$ be the dominant Kraus operator of a square channel $`N`$. Write

```math
\begin{aligned}
x&=\|I-P^2\|\lt 1/2,\qquad T_i=K_iP^{-1},\\
T_0&=I,\qquad y=\frac{x}{1-x},\\
c^2&=\left\|\sum_{i,a\gt 0}
[T_i,T_a]^\dagger[T_i,T_a]\right\|.
\end{aligned}
```

All unmarked norms are operator norms. Count **both orders** of each pair. The ratios serve in designing and analyzing the simulator. The receiver never applies a physical inverse of $`P`$.

**Theorem.** For any such representation, including a redundant one, define

```math
\begin{aligned}
A(y)&=\frac{y}{(1-y)^3}+
\left(1+\frac{y}{(1-y)^{3/2}}\right)^2,\\
z&=\frac{A(y)c^2}{1-y^2},\\
a&=c+2\sqrt y(1+\sqrt y),\\
b&=(1+y)(1+\sqrt y),\\
\ell&=\frac{2(1-y)c}{b+\sqrt{b^2+4a(1-y)c}}.
\end{aligned}
```

Then the optimal reconstruction error satisfies

```math
2(1-x)\ell^2
\ \le\ \eta(N)\ \le\ \frac{2z}{1+z}.
```

In particular, whenever $`c\gt 0`$,

```math
1-2\sqrt{x}-O(x)
\ \le\ \frac{\eta(N)}{2c^2}\ \le\ 1+O(x).
```

The constants are independent of dimension, Kraus count and how quickly the commutators vanish. At $`c=0`$ the simulator below is exact. The [four-level example](sharpness.md) attains the lower correction through order $`\sqrt{x}`$.

The [earlier exact criterion](https://github.com/GoGoKo699/Approximate-Degradability-Separation/blob/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a/science/criterion.md) establishes the zero set and supplies the block factorization used here. [Lee and Hsieh, Theorem 2](https://arxiv.org/pdf/2612.28146v1) give the leading coefficient along each fixed mixture of identity and a channel. For mixing probability $`p`$ and fixed noise operators $`B_i`$, one has $`T_i=\sqrt{p/(1-p)}B_i`$, so this theorem recovers their optimal coefficient. Uniform relative control also covers changing noise directions and nonscalar $`P`$.

## Columns and the reconstruction residual

A column of operators acts by stacking their outputs on a common input. Its squared norm is the norm of the sum of their squared moduli. Let

```math
\Psi(H)=\sum_{a\gt 0} T_a^\dagger H T_a,\qquad
L(H)=H+\Psi(H).
```

Trace preservation gives $`L(I)=P^{-2}`$ and $`\|\Psi(I)\|=y`$. Thus the column of nonzero-index ratios has norm $`\sqrt y`$. The column of all products $`T_{i}T_{a}`$ for positive indices has norm at most $`y`$, by applying this bound twice. Hence $`c\le 2y`$. If $`y=0`$, the environment is fixed and the theorem follows. Assume $`0\lt y\lt 1`$ below.

Represent a completely positive simulator by blocks $`Y_i`$ mapping the receiver to a common residual space. It applies the column $`\sum_i |i\rangle\otimes Y_i`$ and traces out that space. This represents any channel by Stinespring dilation, with $`\sum_{i} Y_{i}^\dagger Y_i=I`$ for trace preservation. Write $`e_{ij}=|i\rangle\langle j|`$ on the environment. Then

```math
\begin{aligned}
D^*(e_{ij})&=Y_i^\dagger Y_j,\\
Z_i&=(Y_iT_a)_{a\ge 0},\\
(DN)^*(e_{ij})&=P Z_i^\dagger Z_j P,\\
(N^c)^*(e_{ij})&=P T_i^\dagger T_j P .
\end{aligned}
```

Here $`DN`$ denotes composition. Define $`E_i=Y_i-Y_{0}T_{i}`$ and stack the residuals

```math
\begin{aligned}
R_i&=Z_i-Z_{0}T_{i},\\
R_{ia}&=E_iT_a+Y_0[T_i,T_a].
\end{aligned}
```

In particular $`R_0=0`$ and $`R_{i0}=E_i`$. We use $`R`$ for the full column and $`E`$ for the column of the $`E_i`$.

## Upper bound by an explicit simulator

**Match the dominant row.** The series $`L^{-1}=\sum_{k\ge 0}(-\Psi)^k`$ converges even when applied entrywise to columns. Indeed $`\Psi`$ on a column first applies the ratio column, then applies each column entry to the system register and finally contracts the ratio index against the adjoint ratio column. The two outer maps each have norm $`\sqrt y`$. Thus the inverse norm is at most $`1/(1-y)`$ on every such column.

Let $`H=L^{-1}(I)`$. Grouping consecutive terms gives

```math
H=\sum_{k\ge 0}\Psi^{2k}(I-\Psi(I))\ge(1-y)I.
```

Also $`H=I-\Psi(H)\le I`$. Use the following blocks for a preliminary completely positive map $`D_0`$.

```math
Y_0=H^{1/2},\qquad
Y_i=H^{-1/2}L^{-1}(T_i)\quad(i\gt 0).
```

They give $`Z_0^\dagger Z_i=L(Y_0^\dagger Y_i)=T_i`$ for every index. Consequently $`Z_0`$ is an isometry and $`Z_0^\dagger R_i=0`$. The remaining error is completely positive because its adjoint blocks are a Gram matrix,

```math
(D_0 N-N^c)^*(e_{ij})=P R_i^\dagger R_j P .
```

**Control the residual.** Subtracting $`L(H)T_i`$ from $`L(HT_i)`$ yields

```math
E_i=-H^{-1/2} L^{-1}\left(
\sum_{a\gt 0}T_a^\dagger H[T_i,T_a]\right).
```

Contract the commutator column against the adjoint ratio column on its second index and use $`\|H\|\le 1`$. The inverse estimates give

```math
\|E\|\le\frac{\sqrt y}{(1-y)^{3/2}}c.
```

The $`a=0`$ part of $`R`$ is $`E`$. The remaining column has norm at most $`\sqrt y\|E\|+c`$. Squaring and adding these two bounds gives $`\|R\|^2\le A(y)c^2`$.

**Restore trace preservation.** Sum the diagonal Gram blocks and cancel the two outer factors of $`P`$ to obtain

```math
D_0^*(I)-I=L^{-1}\left(\sum_i R_i^\dagger R_i\right).
```

Write $`M=\sum_{i} R_{i}^\dagger R_i\ge 0`$. An upper bound in the positive-semidefinite order suffices here. Grouping the series in pairs gives

```math
\begin{aligned}
L^{-1}(M)
&=\sum_{k\ge 0}\Psi^{2k}(M-\Psi(M))\\
&\le \sum_{k\ge 0}\Psi^{2k}(M)
\le \frac{\|R\|^2}{1-y^2}I
\le zI.
\end{aligned}
```

Let $`F`$ prepare the fixed environment state $`|0\rangle\langle0|`$ with weight given by the positive operator $`(1+z)I-D_0^*(I)`$. The map $`D=(D_0+F)/(1+z)`$ is a channel. It can be implemented by the scaled preliminary blocks and the filler operation as the alternative outcome. No outcome is discarded.

The map $`(D_0+F)N-N^c`$ is completely positive with trace multiplier $`z`$. If $`z\gt 0`$, dividing it by $`z`$ gives a channel. Thus $`DN-N^c`$ is $`z/(1+z)`$ times the difference of two channels, proving the upper bound. For $`z=0`$ the completely positive difference has zero trace and vanishes.

This construction assumes a known channel description. For example, one can solve linear systems for $`H`$ and the $`L^{-1}(T_i)`$ offline, then implement a dilation. The bound prices reconstruction error and makes no gate complexity guarantee.

## Lower bound by a reference test

Take any trace-preserving simulator, with error $`\delta=\|DN-N^c\|_\diamond`$. Put $`d_0=\delta/(1-x)`$. The trace distance bound for a binary measurement gives a probability difference of at most $`\delta/2`$ on any normalized test.

**Probe all residuals together.** For a unit vector $`u`$, use an unnormalized joint input on system and reference,

```math
w=P^{-1}u\otimes |0\rangle+
\alpha\sum_{i\gt 0}P^{-1}T_i u\otimes |i\rangle,
\qquad \alpha=y^{-1/4}.
```

Its squared norm is at most $`(1+\alpha^2 y)/(1-x)`$. Project the output and reference onto the span of the orthonormal vectors

```math
\frac{|i,0\rangle-\alpha^{-1}|0,i\rangle}
{\sqrt{1+\alpha^{-2}}},\qquad i\gt 0 .
```

The target gives probability zero because both amplitudes reduce to $`T_i u`$ before subtraction. For the simulation the two amplitudes reduce to $`Z_i u`$ and $`Z_{0}T_{i} u`$. Before normalizing the input the probability weight is therefore $`\|Ru\|^2/(1+\alpha^{-2})`$. Taking a supremum gives

```math
\|R\|^2\le \tfrac12 d_0(1+\sqrt y)^2 .
```

The reference is accessible only to the test. Its dimension can exceed the channel input dimension, since the diamond norm allows arbitrary finite references.

**Recover the commutators.** Testing the environment label zero alone yields

```math
P L(Y_0^\dagger Y_0)P\ge P^2-\tfrac12\delta I.
```

Conjugate by $`P^{-1}`$ and use $`0\le Y_0^\dagger Y_0\le I`$ to subtract at most $`yI`$ from the left. This gives $`Y_0^\dagger Y_0\ge(1-y-d_0/2)I`$.

The columns of residuals and of their zero-index components might attain their norms on different input vectors. We use the dominant row to control only the component needed in the commutator estimate.

Let $`B_i=Z_0^\dagger R_i`$ for $`i\gt 0`$. From the adjoint error blocks one has

```math
\|(B_i)_i\|\le d_0(1+\sqrt y).
```

To see this, write $`\Delta=(DN-N^c)^*`$. Then

```math
B_i=P^{-1}\Delta(e_{0i})P^{-1}
-P^{-1}\Delta(e_{00})P^{-1}T_i .
```

The column of matrix units $`(e_{0i})_{i\gt 0}`$ has norm one. Applying the error adjoint entrywise costs at most $`\delta`$ by duality of diamond and completely bounded operator norms. Explicitly, place the column in the first column of a square block matrix with zeros elsewhere. Its norm is unchanged. The induced operator norm of the amplified adjoint equals the induced trace norm of the amplified original map by trace duality, hence is at most $`\delta`$. Conjugating by $`P^{-1}`$ costs at most $`1/(1-x)`$ and subtracting the vacuum block error times the ratio column adds at most $`d_0\sqrt y/2`$. Since

```math
Y_0^\dagger E_i=B_i-\sum_{a\gt 0} T_a^\dagger Y_0^\dagger R_{ia},
```

the column on the left obeys

```math
\|(Y_0^\dagger E_i)_i\|
\le d_0(1+\sqrt y)+\sqrt y\|R\|.
```

Here the second term uses $`\|Y_0\|\le 1`$ and the same contraction on the ratio index as in the upper bound. Set $`m=1-y-d_0/2`$. Left-multiply each residual identity by $`Y_0^\dagger`$ and restrict to positive indices. This gives

```math
\begin{aligned}
m c
&\le \|(Y_0^\dagger Y_0[T_i,T_a])_{i,a\gt 0}\|\\
&\le \|R\|+\sqrt y\|(Y_0^\dagger E_i)_i\|\\
&\le (1+y)\|R\|+\sqrt y\,d_0(1+\sqrt y).
\end{aligned}
```

The first inequality is automatic if $`m\le 0`$. Otherwise it uses the smallest singular value bound on $`Y_0^\dagger Y_0`$. In the second line, applying the ratio column first costs $`\sqrt y`$.

Substituting the reference test bound and setting $`s=\sqrt{d_0/2}`$ yields $`as^2+bs\ge (1-y)c`$, with the scalars from the theorem. The nonnegative root is $`\ell`$. This proves the lower bound for every simulator.

Finally $`ac=O(y^{3/2})`$ because $`c\le 2y`$. Thus $`\ell/c=1-\sqrt y+O(y)`$ for $`c\gt 0`$, while $`z/c^2=1+O(y)`$. Since $`y=x/(1-x)`$, the relative estimate follows with absolute constants.

[Next · Why the square-root term is necessary](sharpness.md)
