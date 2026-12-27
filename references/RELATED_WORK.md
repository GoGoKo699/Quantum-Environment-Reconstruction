# Which ingredients are inherited?

[Overview](../README.md) · [Model](../science/model.md) · [Bibliography](references.bib)

## The operational problem

[Sutter, Scholz, Winter and Renner](https://arxiv.org/abs/1412.0980) define approximate degradability by the diamond error in simulating the complementary output from the received system. We use this full norm. The simulator may depend on the channel, and a single simulator must work on all inputs. Closeness to a different, exactly degradable channel is a separate optimization.

[Leditzky, Leung and Smith](https://arxiv.org/abs/1705.04335) studied low-noise channels, giving a general bound of order $`\varepsilon^{3/2}`$ and stronger behavior in specific families. Approximate degradability also enters capacity bounds. Our optimization is the environment error itself. We make no inference of a nonzero capacity gap from a positive error.

## The closest quantitative comparison

[Lee and Hsieh, version 1](https://arxiv.org/pdf/2612.28146v1), Theorems 1 and 2 and equations (27), (31) and (60)–(62), establish a dimension-independent upper bound of $`6\varepsilon^2`$. For each fixed channel mixed with the identity they compute the optimal quadratic coefficient from the ordered Kraus commutators. They introduce the anticommuting Pauli example here and obtain $`2\le C_*\le6`$. We use their principal Kraus selection and recover their fixed-mixture limit. Their paper also supplies the introductory phase-flip example.

The [relative law](../science/relative-law.md) gives a multiplicative estimate for a general dominant operator and changing noise directions. Its error term remains relative even for an arbitrarily small positive commutator norm. In the [qubit example](../science/sharpness.md#raw-noise-operators-fail-in-both-directions), the raw noise operators commute but the simulation error is asymptotic to the eighth power of the amplitude. This falls outside the fixed-mixture conclusion.

The [global simulator](../science/global-bound.md) uses two inverse maps and a positive block completion to bound the full range by 2.423. The [finite-noise analysis](../science/finite-noise.md) optimizes all receiver maps on the earlier Pauli family. Its finite-probability peak separates the local and global constants. The peak is a lower bound for the unrestricted problem.

## Algebra and flag extraction

The earlier [ring-channel study](https://github.com/GoGoKo699/Approximate-Degradability-Separation/tree/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a) separates small environment error from distance to the degradable set at fixed noise and growing dimension. We rely on two of its ideas.

- Its [exact criterion](https://github.com/GoGoKo699/Approximate-Degradability-Separation/blob/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a/science/criterion.md) factors out an invertible Kraus operator on the right. Under strict dominance, exact simulation is equivalent to commutation of the ratios. Here a reference test and a trace-corrected simulator quantify the error away from that zero set.
- Its [controlled-reference argument](https://github.com/GoGoKo699/Approximate-Degradability-Separation/blob/2657d58b4217f7ef82c2ab43848ea4eb922b4e7a/science/recovery.md#exact-reduction) reduces a ring example to a state on three labels. We verify the required product eigenoperators for the Pauli family. Its permutation symmetry then permits the one-variable optimum and the comparison of all finite members with their limiting peak.

## Foundations

[Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Chapters 1–3, supplies the channel representations, trace duality and discrimination norms. The [reading guide](../learning/WATROUS_BRIDGE.md) identifies the sections and translates conventions. The two universal estimates and the optimization over the Pauli family are developed in the linked proof pages.
