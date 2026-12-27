# When finite noise beats the local coefficient

[Overview](../README.md) · [Model and notation](model.md) · [Exact checks](../verification/check_finite.py)

How far can the receiver fall short if it must reconstruct every coherence between error labels? In the family below, **six qubits suffice to cross the local ceiling of two** at an error probability of 8%. We determine the supremum for this family over all qubit counts and noise probabilities. It implies the universal lower bound

```math
 C_* \gt 2.16996062906626 .
```

The limit here takes the number of qubits to infinity at **fixed** error probability. The maximizing probability is about 7.61%. This calculation leaves the exact optimum over all channels open.

## The experiment

Use the anticommuting family of [Lee and Hsieh, Eqs. (60)–(62)](https://arxiv.org/pdf/2612.28146v1#page=6). On $`m\ge 1`$ qubits let $`n=2m+1`$. Choose $`g_0=I`$ and take the other $`g_i`$ to be the following Pauli strings, with $`1\le j\le m`$ and $`S=X,Y`$.

```math
 Z^{\otimes(j-1)}\otimes S\otimes I^{\otimes(m-j)},
 \qquad Z^{\otimes m}.
```

Each pair of distinct nonidentity strings anticommutes at exactly one site. Write $`q=1-p`$ and consider

```math
 N(\rho)=q\rho+\frac{p}{n}\sum_{i=1}^n g_i\rho g_i .
```

We have $`\varepsilon=\|N-\mathrm{id}\|_\diamond=2p`$. The triangle inequality gives the upper bound. On half of a maximally entangled state each traceless Pauli moves the input into its orthogonal complement, attaining the bound. For $`p\ge 1/2`$ the normalized error $`\eta/\varepsilon^2`$ is at most two since $`\eta\le 2`$. We therefore focus on $`0\lt p\le 1/2`$.

Lee and Hsieh take $`p\to 0`$ first and obtain $`2(1-1/n)`$ for this ratio. For finite $`p`$ the receiver must match both the populations and the coherences of the error record.

## Reducing arbitrary simulators to a flag state

In the label space with basis $`|0\rangle,\ldots,|n\rangle`$, set

```math
 \begin{aligned}
 u&=\frac{1}{\sqrt n}\sum_{i=1}^n |i\rangle,\\
 v&=\sqrt q\,|0\rangle+\sqrt p\,u,\quad F=vv^\dagger .
 \end{aligned}
```

The matrix $`\lambda`$ defined by $`N^*(g_i g_j)=\lambda_{ij}g_i g_j`$ has unit diagonal. Its two off-diagonal values are

```math
 \begin{aligned}
 k&=\lambda_{0j}=\lambda_{j0}=1-2p+2p/n,\\
 b&=\lambda_{ij}=1-4p/n \qquad (i\ne j).
 \end{aligned}
```

Here $`i,j`$ range over nonzero labels. In the first line all errors except $`g_j`$ reverse the sign. In the second line only $`g_i`$ and $`g_j`$ reverse it. In particular $`b\ge 0`$ in the stated range.

We use the [controlled-reference reduction for a ring channel](https://github.com/GoGoKo699/Approximate-Degradability-Separation/blob/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a/science/recovery.md#exact-reduction). The eigenoperator identities above are what allow the same argument here. With $`\odot`$ denoting entrywise multiplication, the exact error is

```math
 \eta=\min_{S\ge 0,\ \mathrm{Tr} S=1}
       \|F-\lambda\odot S\|_1 .
```

**Achievability.** Define a map by $`D_S^*(E_{ij})=S_{ij}g_i g_j`$ on matrix units. Its adjoint Choi matrix is the conjugate of $`S\otimes I`$ by the block diagonal unitary with blocks $`g_i`$. The adjoint is unital, so $`D_S`$ is a channel. The complementary channel with the given error labels is $`D_F`$, and $`D_S N=D_{\lambda\odot S}`$. Split the Hermitian coefficient difference into its positive and negative parts. Each part gives a channel scaled by its trace, bounding the diamond error above by the trace norm displayed above.

**Converse.** For any simulator $`D`$, put $`B_{ij}=D^*(E_{ij})`$ and $`d=2^m`$. The entries

```math
 S_{ij}=\frac1d\,\mathrm{Tr}(g_i B_{ij}g_j)
```

give a density matrix by the same controlled conjugation of the adjoint Choi matrix and a normalized partial trace. Replacing $`D`$ by $`DN`$ changes $`S`$ into $`\lambda\odot S`$ by cyclicity and the eigenoperator identities. For $`D_F`$ the extracted matrix is $`F`$.

To see this as a physical test, send half a normalized maximally entangled state through $`D`$. Output block $`ij`$ on the reference is $`B_{ji}^{T}/d`$. Apply $`\overline{g_i}`$ to the reference controlled by label $`i`$, then trace out the reference. The result is $`S^T`$. Trace distance contracts under this test, and transposition preserves the trace norm. Thus even an unrestricted simulator must pay at least the displayed minimum. Only the test uses the reference.

## An exact one-variable formula

Let $`a=S_{00}`$ and define

```math
 \begin{aligned}
 h&=4p(n-1)/n^2,\quad \ell=h(1-a),\\
 e&=\max\{0,\sqrt{pq}-k\sqrt{a(1-a)}\}.
 \end{aligned}
```

Then

```math
 \eta=\min_{0\le a\le 1}
 \left[\ell+\sqrt{(2(q-a)-\ell)^2+4e^2}\right].
```

Indeed, the traceless residual $`F-\lambda\odot S`$ has at most one positive eigenvalue since $`F`$ has rank one and $`\lambda\odot S`$ is positive. Its trace norm is twice its largest eigenvalue. Compress onto the plane spanned by $`|0\rangle,u`$. The first diagonal entry of the residual is $`q-a`$. For the simulated state,

```math
 \begin{aligned}
 u^\dagger(\lambda\odot S)u
 &=b\,u^\dagger S u +(1-b)(1-a)/n\\
 &\le (1-h)(1-a).
 \end{aligned}
```

Hence the second residual diagonal is at least $`a-q+\ell`$. Positivity of $`S`$ bounds its plane coherence by $`\sqrt{a(1-a)}`$ in modulus. The residual off-diagonal modulus is therefore at least $`e`$. The largest eigenvalue of a Hermitian two-by-two matrix increases weakly in each diagonal and in the off-diagonal modulus. These bounds give the stated lower estimate.

Take $`S`$ supported on that plane with diagonal $`(a,1-a)`$ and real coherence $`\min\{\sqrt{a(1-a)},\sqrt{pq}/k\}`$. It meets all three bounds at once. There are no cross terms to the orthogonal subspace, where the residual is nonpositive. This proves attainability and specifies a simulator through $`D_S`$.

## Six qubits versus five at fixed probability

Set $`p=2/25`$, so the threshold $`2\varepsilon^2`$ is $`32/625`$. A lower bound that needs no minimization comes from a Hermitian observable $`W`$ with the following blocks on the plane and its orthogonal complement.

```math
 \begin{aligned}
 W&=\begin{pmatrix} z & x\\ x & -z \end{pmatrix}
       \oplus (-B I),\\
 z&\le B\le\sqrt{x^2+z^2}.
 \end{aligned}
```

Use positive $`x,z`$. The nonzero-label block is $`-BI+(B-z)uu^\dagger`$. After multiplication by $`\lambda`$, the plane diagonals are $`z,-z-2d_0`$ with $`d_0=(B-z)h/2`$, and the off-diagonal is $`kx`$. The remaining eigenvalues are nonpositive. Maximizing the expectation over all $`S`$ gives the largest eigenvalue of $`\lambda\odot W`$. By trace-norm duality,

```math
 \begin{aligned}
 L&=\sqrt{(z+d_0)^2+k^2 x^2}-d_0,\\
 \eta&\ge
 \frac{2x\sqrt{pq}+z(q-p)-L}{\sqrt{x^2+z^2}} .
 \end{aligned}
```

- At $`n=13`$ take $`(x,z,B)=(45,51,68)`$. The normalized error exceeds $`2.00019`$.
- At $`n=15`$ take $`(25,28,28)`$. The normalized error exceeds $`2.00222`$. Here $`d_0=0`$ and $`k`$ decreases with $`n`$, so the same lower bound holds at every larger odd $`n`$.
- At $`n=3,5,7,9,11`$ use the physical simulator given by $`S`$ with plane diagonal $`(9/10,1/10)`$ and real coherence $`3/10`$. Substituting this state gives $`\eta/\varepsilon^2\lt 1.972`$ in all five cases.

These rational comparisons make six the first qubit count **in this family at this probability**. They do not bound the smallest dimension for arbitrary channels.

## Optimizing the limiting family

Write $`r=1-2p`$ and $`s=\sqrt{1-r^2}`$. At fixed $`p`$, the one-variable objective converges uniformly on $`[0,1]`$ since $`h\to 0`$ and $`k\to r`$. Equivalently the plane Bloch disk is squeezed to the ellipse $`(r u_1,u_2)`$ with $`u_1^2+u_2^2\le 1`$. Its distance to the target $`(s,r)`$ is the limiting trace norm. The point lies outside for $`0\le r\lt1`$. For $`r\gt0`$ this follows from $`s^2/r^2+r^2\gt1`$. At zero the ellipse collapses to a vertical segment.

Projecting onto the line from the closest point to the target gives the distance as the largest difference of supporting projections over unit directions. Reflection symmetry allows both coordinates of the direction to be nonnegative. The vertical direction cannot separate. Thus the limiting normalized ratio is

```math
 \begin{aligned}
 A&=\sqrt{r^2+t^2},\\
 R(r)&=\max_{t\ge 0}
   \frac{s+rt-A}{(1-r)^2\sqrt{1+t^2}} .
 \end{aligned}
```

For $`0\lt r\lt 1`$ the derivative in $`t`$ has the sign of

```math
 r-st-s^2t/A .
```

This function is strictly decreasing from positive to negative, giving one maximizing slope. The endpoint $`r=0`$ gives $`R(0)=1`$. Near $`r=1`$ choose the ellipse point with first coordinate $`s`$ and second coordinate $`v_2=\sqrt{1-s^2/r^2}`$. Then

```math
 R(r)\le\frac{r-v_2}{(1-r)^2}
 =\frac{(1+r)^2}{r^2(r+v_2)}\longrightarrow 2 .
```

The finite witness with $`n\ge 15`$ already ensures a value above two in the limit. Continuity of the distance formula for $`0\le r\lt1`$ and the endpoint bounds imply the maximum is attained inside. At such a point differentiation in $`r`$ gives

```math
 (1-r)(-r/s+t-r/A)+2(s+rt-A)=0 .
```

For the elimination set $`w=A/s`$ and $`a_0=1-r^2`$. The slope condition gives $`t/s=rw/[a_0(w+1)]`$. Substituting this identity into $`A^2=r^2+t^2`$ and the last equation gives two polynomials vanishing at $`w`$. They are

```math
 \begin{aligned}
 f&=(a_0^2w^2-r^2a_0)(w+1)^2-r^2w^2,\\
 g&=-2a_0w^3+2r^2w^2+2(1-r)w+r^2-r .
 \end{aligned}
```

Their resultant in $`w`$ is $`r^4(r-1)^7(r+1)^3 P(r)`$, where

```math
 \begin{aligned}
 P(r)={}&5r^6+40r^5+109r^4+108r^3\\
        &-21r^2-96r-45 .
 \end{aligned}
```

The polynomial has one sign change and opposite signs at zero and one. The already established existence of an interior maximizer therefore selects the unique positive root without assuming that elimination is reversible. It yields $`p\approx 0.076117827604`$ and

```math
 \begin{aligned}
 2.16996062906626 &\lt \max_r R(r)\\
                  &\lt 2.16996062906627 .
 \end{aligned}
```

The [rational checks](../verification/check_finite.py) verify the determinant identity at 21 distinct points, sufficient for degree at most 20. They bracket the root and the unique maximizing slope by signs and enclose every radical by integer square roots. The limiting maximum gives a lower bound on $`C_*`$ because each channel in the sequence has finite dimension.

## Why no finite member beats that peak

This is also the supremum over **all qubit counts and probabilities in this family**. For $`p\ge 7/30`$, using $`D=N^c`$ gives $`\eta\le\varepsilon`$ by contractivity. The ratio is at most $`15/7`$, below the limiting peak. For the remaining range we prove the stronger pointwise comparison $`\eta/\varepsilon^2\le R(r)`$.

Fix $`8/15\le r\lt 1`$ and use the maximizing slope $`t`$ above. The supporting point of the ellipse has coordinates $`(r^2/A,t/A)`$. Write

```math
 \begin{aligned}
 y&=t/A,\quad a=(1+y)/2,\quad d=q-a,\\
 e_0&=\sqrt{pq}-r\sqrt{a(1-a)} .
 \end{aligned}
```

Thus $`(2e_0,2d)`$ is the vector from that point to the target. It is a positive multiple of $`(1,t)`$. With $`J=\sqrt{d^2+e_0^2}`$, we have $`2J=(1-r)^2R(r)`$.

Use this same $`a`$ in the finite formula. Population leaks by $`\ell`$, but the larger coherence multiplier reduces the off-diagonal difference to $`\max(0,e_0-z_0)`$, where $`z_0=2p\sqrt{a(1-a)}/n`$. The estimates we need are

```math
 \ell\le 2d,\qquad
 \frac{J-d}{e_0}\le\frac{z_0}{\ell}.
```

To see sufficiency, the desired bound by $`2J`$ follows on squaring if

```math
 \ell(J-d)\le e_0^2-\max(0,e_0-z_0)^2 .
```

When $`z_0\le e_0`$, the right side is at least $`e_0 z_0`$ and the second estimate applies. Otherwise use $`\ell\le 2d\le J+d`$.

**Proof of the estimates.** Substituting $`t=ry/\sqrt{1-y^2}`$ in the slope condition gives

```math
 1=\frac{s y}{\sqrt{1-y^2}}+\frac{s^2 y}{r}.
```

The right side increases with $`y`$ and decreases with $`r`$. At $`r=8/15,\ y=3/7`$ it is below one. Consequently $`y\ge 3/7`$ and $`t\ge 1/4`$, giving

```math
 \begin{aligned}
 \frac{J-d}{e_0}
 &=\sqrt{1+t^2}-t\le(\sqrt{17}-1)/4\\
 &\lt \sqrt{5/8}\le \tfrac12\sqrt{a/(1-a)}
 \le z_0/\ell .
 \end{aligned}
```

For the first estimate, $`n\ge 3`$ implies $`\ell\le (1-r)(1-y)/3`$. It suffices to prove $`y\le Y=(4r-1)/(2+r)`$, since then $`(1-r)(1-y)/3\le r-y=2d`$. Substitute $`Y`$ into the increasing right side of the slope equation. It is at least one because

```math
 \begin{aligned}
 &s^2r^2 Y^2-(r-s^2Y)^2(1-Y^2)\\
 &\qquad=\frac{(1-r)^2}{(r+2)^4}H(r)\ge 0,\\
 H(r)={}&224r^6+200r^5-129r^4-62r^3\\
        &+46r^2-6r-3 .
 \end{aligned}
```

Indeed $`H(8/15+u)`$ has all positive coefficients. This completes the comparison, and the limiting sequence supplies the reverse inequality for the supremum.

[Return to the model](model.md) · [Project overview](../README.md)
