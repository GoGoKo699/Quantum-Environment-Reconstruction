# A universal reconstruction bound

[Overview](../README.md) · [Model](model.md) · [Finite-noise lower bound](finite-noise.md)

**Theorem.** Every finite-dimensional square channel satisfies

```math
 \eta(N)\le \frac{2423}{1000}\,\varepsilon^2 .
```

At moderate noise strengths the trace correction in the [relative law](relative-law.md) can be expensive. We build a second simulator that retains positive contributions from the noise block and slightly attenuates the coherences with the dominant branch. Its error reduces to a two-dimensional inequality regardless of the number of Kraus operators.

Write $`s=\varepsilon/2`$, $`C=2423/1000`$ and $`s_0=171/1000`$. The identity has zero error. We handle two overlapping ranges.

## A direct simulator above the cutoff

For $`s\lt1`$ the [dominant Kraus selection](model.md) gives an operator $`K_0`$ with real part at least $`\sqrt{1-s}\,I`$ before undoing any polar unitary. Compare the original dilation with the map that appends label zero. For every purified input the overlap has modulus at least $`\sqrt{1-s}`$. The pure-state trace norm formula and partial trace therefore give

```math
 \|N^c-J\|_\diamond\le 2\sqrt{s},
```

where $`J`$ prepares label zero and forgets its input. At $`s=1`$ the same bound is immediate. Use the **original** complementary channel itself as the simulator on the receiver, whose space equals the input space. Since $`J(N-\mathrm{id})=0`$,

```math
 \begin{aligned}
 \eta&\le \|(N^c-J)(N-\mathrm{id})\|_\diamond\\
 &\le 2\sqrt{s}\,\varepsilon .
 \end{aligned}
```

For $`s\ge s_0`$ this gives $`\eta/\varepsilon^2\le1/\sqrt{s_0}\lt C`$.

## Two inverse maps below the cutoff

Suppose $`0\lt s\le s_0`$. Work in the polar coordinates of the [model](model.md), where $`x\le s`$. Use the maps $`\Psi`$ and $`L=\mathrm{id}+\Psi`$ defined there. Introduce scalars

```math
 Y=\frac{s}{1-s},\quad l=1-2s,\quad
 K=\frac{1+Y}{1-Y}=\frac1l,\quad t=1-6s^2 .
```

We have $`\Psi(I)\le YI`$ with $`Y\lt1`$. We will use $`t^2\ge l`$, verified below. Define

```math
 \begin{aligned}
 U&=(\mathrm{id}-\Psi)^{-1},\quad H_0=L^{-1}(I),\\
 X_i&=L^{-1}(T_i),\qquad i\gt0.
 \end{aligned}
```

The inverse series converge in norm since the completely positive map $`\Psi`$ has norm at most $`Y`$. The map $`U`$ is completely positive. Write $`U(I)=A+B_0`$ where $`A`$ and $`B_0`$ sum the even and odd powers of $`\Psi`$ applied to the identity. Then $`H_0=A-B_0`$. Termwise, $`B_0\le YA`$ by positivity and $`\Psi(I)\le YI`$. Hence

```math
 H_0\ge(1-Y)I,\qquad U(I)\le K H_0.
```

## A positive block matrix gives a simulator

Specify a preliminary map $`D_0`$ by its adjoint on environment matrix units. The entries of this block matrix are $`D_0^*(e_{ij})`$. In its bottom right block $`i,j\gt0`$.

```math
 \begin{pmatrix}
 H_0 & [tX_j]_j\\
 [tX_i^\dagger]_i & [Kt^2 U(T_i^\dagger T_j)]_{ij}
 \end{pmatrix}.
```

To prove positivity, let $`T_w`$ range over all products of positive-index ratios, including the empty word. Form columns indexed by these words, with blocks

```math
 A_w=T_w,\qquad B_{i,w}=(-1)^{|w|} T_i T_w .
```

Their Gram matrix has upper left block $`U(I)`$, upper row entries $`X_j`$ and lower blocks $`U(T_i^\dagger T_j)`$. Norm convergence follows from the geometric bound on the powers of $`\Psi`$. Rescale the first column by $`1/\sqrt K`$ and the others by $`t\sqrt K`$. Increasing the top left block from $`U(I)/K`$ to $`H_0`$ preserves positivity. Choi's criterion now gives complete positivity of $`D_0`$. The infinite word list is only a proof device. The displayed finite matrix uses linear solves.

**Trace budget.** Since $`H_0=I-\Psi(H_0)`$ and $`\sum_{i\gt0}T_i^\dagger T_i=\Psi(I)`$,

```math
 D_0^*(I)-I=Kt^2\Psi(U(I))-\Psi(H_0).
```

The coefficient of $`\Psi^j(I)`$ on the right is $`Kt^2-(-1)^{j-1}\ge0`$ for every $`j\ge1`$. Bounding each power by $`Y^j I`$ and summing gives the scalar upper bound $`z I`$, where

```math
 z=Kt^2\frac{Y}{1-Y}-\frac{Y}{1+Y}
   =s(K^2t^2-1).
```

Add a map that prepares label zero with effect $`(1+z)I-D_0^*(I)`$, then divide the sum by $`1+z`$. The resulting $`D`$ is trace preserving. It acts deterministically, including the preparation branch.

## Bounding the error with a two-dimensional test

After composition with $`N`$, apply $`L`$ to each adjoint block and conjugate by $`P`$. The first row uses $`L(H_0)=I`$ and $`L(X_j)=T_j`$. For the remaining blocks,

```math
 LU=\mathrm{id}+2\Psi U .
```

The extra term is completely positive, also when applied to the whole block matrix of ratio products. It follows that $`DN`$ dominates, in completely positive order, the target complement with label blocks weighted by

```math
 \frac{1}{1+z}
 \begin{pmatrix}1&t\\t&Kt^2\end{pmatrix}.
```

The two groups are label zero and its orthogonal complement. The weighting multiplies each entire block by the corresponding scalar. The discarded positive terms include the filler. Keeping the factor $`K`$ in the second group is important.

Apply the dilation to any pure input with reference. Its two orthogonal components have squared norms $`1-p,p`$, where $`p\le x\le s`$. Before tracing out the receiver, the difference between the target and this lower comparison lives on their two-dimensional span. In the normalized component basis its matrix is

```math
 \frac1{1+z}
 \begin{pmatrix}
 (1-p)z & \sqrt{p(1-p)}(1+z-t)\\
 \sqrt{p(1-p)}(1+z-t) & p(1+z-Kt^2)
 \end{pmatrix}.
```

A zero component is handled by continuity. This matrix has at most one positive eigenvalue because it subtracts a positive matrix from a rank-one projector. Taking a partial trace cannot increase the trace of the positive part, by the variational maximum over effects. Subtracting the additional positive simulator terms cannot increase it either. The actual output difference has trace zero, so twice this positive part bounds the full error.

## Exact scalar certificate

Clear the denominator using the following polynomials.

```math
 \begin{aligned}
 Z&=s(t^2-l^2), & W&=l^2+Z,\\
 B&=W-lt^2, & H&=W-l^2t,\\
 M&=2Cs^2W .
 \end{aligned}
```

The matrix above has entries $`(1-p)Z/W`$, $`pB/W`$ and $`\sqrt{p(1-p)}H/W`$. We need its largest eigenvalue to be at most $`2Cs^2`$. For the diagonal tests it suffices to check $`M-Z\ge0`$ and $`M-sB\ge0`$ since $`Z\ge0`$ and $`M\ge0`$. For the determinant set $`p=rs`$, $`0\le r\le1`$, and check

```math
 \begin{aligned}
 F={}&(M-(1-p)Z)(M-pB)\\
     &-p(1-p)H^2\ge0 .
 \end{aligned}
```

Here is a finite proof of these signs. Cancel the indicated powers of $`s`$ algebraically. Use degree two in $`r`$ for the last row and degree zero otherwise. Divide $`[0,171/1000]`$ into eight equal closed intervals and substitute $`s=171(j+u)/8000`$ for $`j=0,\ldots,7`$. For each variable use the stated degrees to convert powers to the Bernstein basis. If the power coefficients are $`a_k`$ through degree $`d`$, the new coefficient at index $`i`$ is

```math
 b_i=\sum_{k=0}^i a_k
 \frac{\binom{i}{k}}{\binom{d}{k}} .
```

The identity follows by expanding $`u^k(u+1-u)^{d-k}`$. The basis functions are nonnegative and sum to one. Applying this rule successively in both variables bounds each polynomial below by its smallest coefficient.

| Polynomial | Degree in $`s`$ | Strict lower bound on every coefficient |
|---|---:|---:|
| $`(t^2-l)/s`$ | 3 | 0.12 |
| $`(M-Z)/s^2`$ | 5 | 0.72 |
| $`(M-sB)/s^2`$ | 5 | 2.14 |
| $`F/s^4`$ | 10 | 0.002 |

The [exact arithmetic check](../verification/check_global.py) computes all 392 coefficients. Before cancellation each numerator has degree at most 14 in $`s`$, so 15 rational values recover the polynomial exactly. The code verifies the vanishing low coefficients before division. Multiplying the eigenvalue bound by two gives $`4Cs^2=C\varepsilon^2`$, completing the proof.

The bound prices error only. Given the channel description, the operator inverses act on a space of dimension $`d^2`$. A Choi factorization and the trace correction give a finite implementation. No efficient compilation or claim of optimality for this simulator is required.

[Next · A family where finite noise is worse](finite-noise.md)
