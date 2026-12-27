# Reproducing the environment from the receiver alone

[Overview](../README.md) · [Relative law](relative-law.md) · [Universal bound](global-bound.md) · [Finite noise](finite-noise.md)

## One receiver, two possible outputs

Imagine a channel that usually leaves a system alone and occasionally applies a Pauli error. Predicting how often it errs is easy if the probabilities are known. Reconstructing its environment also requires the **coherences** between the different error labels. These depend on the unknown input. A valid simulator must get them right even when the input is entangled with something the receiver never sees.

All systems are finite dimensional. The channel $`N`$ has equal input and output dimension $`d\ge2`$. Fix any Kraus list with $`\sum_i K_i^\dagger K_i=I`$. One isometry gives both outputs,

```math
\begin{aligned}
V&=\sum_i |i\rangle_E\otimes K_i,\\
N(\rho)&=\mathrm{Tr}_E(V\rho V^\dagger),\\
N^c(\rho)&=\mathrm{Tr}_{B}(V\rho V^\dagger).
\end{aligned}
```

Here $`B`$ denotes the receiver. In particular $`(N^c)^*(|i\rangle\langle j|)=K_i^\dagger K_j`$, where the star denotes the Hilbert–Schmidt adjoint. The branch labels are a basis for the environment. There is no label measurement or side channel to the receiver.

A simulator $`D`$ is a completely positive trace-preserving map from $`B`$ to $`E`$. It can depend on the entire channel description and consume the receiver state. It has no access to a second input, the actual environment or the reference. We use the **full** diamond norm,

```math
\begin{aligned}
\varepsilon&=\|N-\mathrm{id}\|_\diamond,\\
\eta(N)&=\min_D\|DN-N^c\|_\diamond .
\end{aligned}
```

For a difference of channels this is the maximum output trace norm over pure inputs with a reference of dimension $`d`$. Larger references give the same answer by Schmidt decomposition. The trace norm sums singular values. A binary event has probability gap at most half the full norm. The minimum exists by compactness of the simulator Choi matrices.

Changing from a minimal environment to another dilation embeds the environment by an isometry. Embed the simulated output in the forward direction. For the reverse direction project onto the range, invert there and prepare a fixed state on rejection. Both are channels and contract the error. Thus redundant Kraus lists leave $`\eta`$ unchanged. A known output unitary also leaves $`\eta`$ unchanged because the receiver can undo it. The distance $`\varepsilon`$ always refers to the original channel.

## Two constants with different quantifiers

Let $`R(N)=\eta(N)/\varepsilon^2`$ for $`\varepsilon\gt0`$. Take both suprema over all finite square channels and dimensions,

```math
\begin{aligned}
C_{\mathrm{loc}}&=\lim_{\delta\downarrow0}
\ \sup_{0\lt\varepsilon\le\delta} R(N),\\
C_*&=\sup_{\varepsilon\gt0}R(N).
\end{aligned}
```

The local limit exists by monotonicity. Dimension and the entire error model may vary with $`\delta`$. Our conclusions are

```math
 C_{\mathrm{loc}}=2,\qquad
 2.16996062906626\lt C_*\le 2.423.
```

The [global construction](global-bound.md) gives the upper bound. The [finite family](finite-noise.md) gives an exact family optimum and the universal lower bound. An exact value of $`C_*`$ is open. The parameter measures environment simulation. No capacity separation follows just from its positivity.

## Selecting a dominant Kraus operator

We recall [Lee and Hsieh, equations (9)–(11)](https://arxiv.org/pdf/2612.28146v1#page=2). Put $`s=\varepsilon/2\lt1`$. For each density matrix $`\rho`$ form the vector with entries $`v_i(\rho)=\mathrm{Tr}(\rho K_i)`$. Projecting a purification after transmission onto the original purification gives success $`\|v(\rho)\|^2\ge 1-s`$. This holds for **every** density matrix because the test may use its reference.

The image of the state space is compact and convex. At its shortest vector $`v_*`$, differentiating squared length toward any other image point gives

```math
 \mathrm{Re}\langle v_*,v(\rho)\rangle\ge\|v_*\|^2 .
```

Mix Kraus labels unitarily with first row $`v_*^\dagger/\|v_*\|`$. The resulting first Kraus operator has real expectation at least $`\sqrt{1-s}`$ on each unit vector. Its least singular value is therefore at least $`\sqrt{1-s}`$. Undo the unitary in its polar decomposition at the receiver. In these coordinates the channel has

```math
 K_0=P\gt0,\qquad x=\|I-P^2\|\le s .
```

We use $`N`$ for this rotated channel when constructing a simulator. The original receiver applies that rotation first. Operator norms without subscripts are spectral norms. For $`x\lt1/2`$, use ratios $`T_i=K_iP^{-1}`$ with $`T_0=I`$ and define

```math
 \Psi(A)=\sum_{i\gt0} T_i^\dagger A T_i,\qquad
 L=\mathrm{id}+\Psi .
```

Then $`N^*(A)=PL(A)P\,`$, $`L(I)=P^{-2}`$ and $`\|\Psi(I)\|=x/(1-x)`$. These are matrix calculations at design time. They require neither an inverse channel on unknown data nor postselection.

## The local coefficient

Write $`c^2=\|\sum_{i,j\gt0}[T_i,T_j]^\dagger[T_i,T_j]\|`$. In the [relative theorem](relative-law.md), $`c\le2x/(1-x)`$ and $`\eta\le 2c^2(1+O(x))`$ with absolute constants. Thus $`R(N)\le 2+O(\varepsilon)`$ uniformly. When $`c=0`$, the error is exactly zero.

Conversely take the [anticommuting Pauli family](finite-noise.md) with $`n=2m+1`$ and error probability $`p`$. Its natural representation gives $`x=p`$ and

```math
 c^2=4(1-1/n)\left(\frac p{1-p}\right)^2.
```

There are $`n(n-1)`$ ordered unequal pairs and each unscaled commutator has squared modulus $`4I`$. Since $`\varepsilon=2p`$, the relative theorem gives $`R\to 2(1-1/n)`$ at fixed $`n`$, as in Lee and Hsieh. Letting $`n`$ increase proves the reverse inequality. This last step only requires fixed-family limits. Uniformity is essential in the upper bound.

[Next · How branch order controls reconstruction](relative-law.md)
