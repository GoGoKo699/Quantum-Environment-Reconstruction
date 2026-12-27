# How much the leading prediction can overestimate the error

[Model](model.md) · [Relative law](relative-law.md) · [Overview](../README.md)

The [relative law](relative-law.md) predicts the error from the size of a column of commutators. A four-level channel shows why its relative accuracy can be limited by a square root. A separate qubit test shows why the normalization inside the commutators matters.

## Four levels suffice

Fix a representation with $`x=\|I-P^2\|`$ and $`c\gt 0`$ as in the relative law. Over all channels and representations at that $`x`$, the lower envelope obeys

```math
\inf\frac{\eta(N)}{2c^2}
=1-2\sqrt x+O(x)\qquad (x\downarrow0).
```

The theorem supplies the lower bound. For the upper bound let $`E_{ab}=|a\rangle\langle b|`$ on four levels numbered from zero. For sufficiently small $`t\gt 0`$, take $`T_0=I`$ and

```math
T_1=t(E_{10}+E_{32}),\qquad
T_2=t(E_{20}-E_{31}).
```

Use $`L(H)=\sum_a T_a^\dagger H T_a`$, $`P=L(I)^{-1/2}`$ and Kraus operators $`K_a=T_aP`$. This defines a channel since $`PL(I)P=I`$. The two paths from level zero to level three have opposite signs,

```math
T_1T_2=t^2 E_{30},\qquad T_2T_1=-t^2 E_{30}.
```

Thus $`c^2=8t^4`$ including both orders. The diagonal of $`L(I)-I`$ is $`(2t^2,t^2,t^2,0)`$, giving $`y=2t^2`$ and $`x=y/(1+y)`$. Varying $`t`$ covers all sufficiently small positive $`x`$.

### A simulator with a controlled coherence error

Let $`q`$ be the smaller root of

```math
q^2-\big(1-t^2+2\sqrt 2\,t(1+t^2)\big)q+8t^4=0.
```

For small positive $`t`$ the discriminant is positive, the roots are positive and the smaller one tends to zero. Expanding the smaller root gives

```math
q=8t^4\big(1-2\sqrt 2\,t+O(t^2)\big).
```

Put $`h=\sqrt{t^2-t^4+q/2}`$ and $`b=\sqrt{1-t^2}`$. Define a simulator $`D`$ by the following dilation blocks.

```math
\begin{aligned}
Y_0&=\mathrm{diag}\big(\sqrt{1-2t^2+2t^4-q},b,b,1\big),\\
Y_1&=h E_{10}+t E_{32},\\
Y_2&=h E_{20}-t E_{31}.
\end{aligned}
```

These are well defined near zero. The squared column norm on level zero is $`1-2t^2+2t^4-q+2h^2=1`$. On each intermediate level it is $`b^2+t^2=1`$, and level three is unchanged. All off-diagonals of $`\sum_{i} Y_{i}^\dagger Y_i`$ vanish, proving trace preservation.

To check all inputs at once, strip off the two outer factors of $`P`$ in the adjoint difference and write

```math
F_{ij}=L(Y_i^\dagger Y_j)-T_i^\dagger T_j.
```

Multiplying the matrix units gives, for $`i=1,2`$,

```math
\begin{aligned}
F_{ii}&=(h^2+t^4-t^2)E_{00}=\tfrac q2 E_{00},\\
F_{12}&=0,\qquad F_{00}=-qE_{00},\\
F_{0i}&=(bh-t-t^3)E_{i0}=-\tfrac q{\sqrt 2} E_{i0}.
\end{aligned}
```

Indeed $`Y_1^\dagger Y_2=T_1^\dagger T_2=-t^2 E_{21}`$ and $`L(E_{21})=E_{21}`$. Trace preservation then fixes $`F_{00}`$ from the other diagonal blocks. For $`F_{0i}`$, the contribution $`-t^3`$ comes from the opposite path. Squaring $`bh=t+t^3-q/\sqrt2`$ gives the defining quadratic and both sides are positive for small $`t`$. The remaining blocks follow by adjunction.

### A certificate for the full diamond norm

Take a channel $`G`$ with dilation blocks

```math
G_0=-E_{11}-E_{22}+E_{33},\qquad
G_i=E_{i0}/\sqrt 2\quad(i=1,2).
```

Their squared moduli sum to the identity. Let $`J`$ replace the input by the environment label zero with the same trace. The blocks above are precisely $`q(G^*-J^*)(e_{ij})`$. Restoring the factors of $`P`$ yields

```math
(DN-N^c)(\rho)=q(G-J)(P\rho P).
```

The filter $`\rho\mapsto P\rho P`$ contracts the trace norm even with a reference. The difference of two channels has diamond norm at most two. Consequently

```math
\frac{\eta(N)}{2c^2}\le\frac{q}{8t^4}
=1-2\sqrt{x}+O(x).
```

This matches the lower bound through the first correction. We have exhibited a simulator with the required asymptotic performance. Its exact finite-$`t`$ optimality is unnecessary for this conclusion.

## Raw noise operators fail in both directions

Use a qubit and a small positive $`s`$. First set $`K_1=sE_{01}`$, $`K_2=sI`$ and choose $`K_0=P`$ positive by trace preservation. The two noise operators commute. Write

```math
P^{-1}=\mathrm{diag}(a,b),\qquad
a=(1-s^2)^{-1/2},\quad b=(1-2s^2)^{-1/2}.
```

The ratios instead satisfy $`[T_1,T_2]=s^2 b(b-a)E_{01}`$. Therefore $`c^2=2s^4 b^2(b-a)^2\sim s^8/2`$ and $`\eta(N)\sim s^8`$. A leading prediction from the two raw noise operators would miss this entire error.

Conversely set $`T_1=sE_{01}`$, $`T_2=sI`$ and $`P=L(I)^{-1/2}`$. Here $`P`$ has unequal diagonal entries $`p_0=(1+s^2)^{-1/2}`$ and $`p_1=(1+2s^2)^{-1/2}`$. The raw commutator is $`s^2 p_1(p_1-p_0) E_{01}\ne0`$, while the commuting ratios give exact reconstruction. These examples use the [dominant Kraus criterion](https://github.com/GoGoKo699/Approximate-Degradability-Separation/blob/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a/science/criterion.md).

[Reproduce the block and reference checks](../verification/check_relative.py)
