# From channel discrimination to environment reconstruction

[Overview](../README.md) · [Milestones](MILESTONES.md) · [Model](../science/model.md)

## Start with a phase flip

A lab flips a qubit's phase with probability $`p`$. A second lab wants to reproduce the environment from the transmitted qubit. It knows $`p`$. Why would it need to look at the qubit?

Choose the isometry with branches $`\sqrt{1-p}\,I`$ and $`\sqrt p\,Z`$. The complementary state is

```math
 \begin{pmatrix}
 1-p & \sqrt{p(1-p)}\,\mathrm{Tr}(Z\rho)\\
 \sqrt{p(1-p)}\,\mathrm{Tr}(Z\rho) & p
 \end{pmatrix}.
```

The populations tell the lab nothing about the input. The coherence distinguishes the two computational basis states. A simulator can measure the receiver in that basis and prepare $`\sqrt{1-p}|0\rangle\pm\sqrt p|1\rangle`$ according to the result. The phase flip preserves that measurement. The construction also works with a reference, since it preserves the entire pair of unnormalized conditional reference states. This is the example in [Lee and Hsieh, equations (2)–(3)](https://arxiv.org/pdf/2612.28146v1#page=1).

Now allow errors in incompatible bases. A simulator that measures one basis can lose information needed for the other. The project asks how much error even the best physical simulator must incur.

## A targeted reading route

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. Section numbers below follow the author's [2018 prepublication manuscript, standard layout](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The book supplies the language of channels and discrimination. The [research comparisons](../references/RELATED_WORK.md) identify the sources for approximate degradability.

| Sections | Read for | Use here |
|---|---|---|
| 1.1.3 | Operator decompositions and norms | A stack of error operators has squared norm equal to the norm of their summed squared moduli. |
| 2.1.2–2.1.3 | States, reductions and purification | A reference lets the comparison test correlations that a receiver cannot inspect. |
| 2.2.1–2.2.2, especially Theorem 2.22 | Channel representations and complete positivity | Test the adjoint on all matrix units at once with a positive block matrix. |
| 2.3.1 and 3.1.1 | Measurements and binary discrimination | A probability gap gives twice that gap as a lower bound in full trace norm. |
| 3.2.1 | Overlap of purifications | A common dominant component bounds the distance of the complement to a fixed state. |
| 3.3.1–3.3.3 | Channel discrimination, completely bounded trace norm and distances | One simulator must perform uniformly on entangled inputs. |

### Translate the notation

The channel denoted by $`\Phi`$ in a generic textbook statement is $`N`$ here. Its isometry $`V`$ has environment first and receiver second. Tracing out the receiver gives $`N^c`$. The simulator $`D`$ has receiver input and environment output. The star denotes a map's adjoint and the dagger denotes an operator's adjoint. The book's completely bounded trace norm is our diamond norm. Neither $`\varepsilon`$ nor $`\eta`$ has a factor of one half.

For example, on environment matrix units $`e_{ij}`$, the target adjoint has entries $`K_i^\dagger K_j`$. A simulator dilation has blocks $`Y_i`$, so its adjoint has entries $`Y_i^\dagger Y_j`$. Pulling this matrix back through the receiver channel produces

```math
 (DN)^*(e_{ij})=\sum_a K_a^\dagger Y_i^\dagger Y_j K_a .
```

This is the bridge from a physical laboratory question to operator products. Complete positivity couples all the entries. Fitting each scalar expectation separately would miss that constraint.

## From the textbook to the proofs

### M01–M09 · Set up the test

Start with the [model](../science/model.md). The tester chooses a joint input, retains the reference and can measure the reference and output together. The receiver sees only the channel output. A measurement whose event never occurs for the true environment is especially useful. Its occurrence probability for the simulation is a direct error certificate.

### M10–M20 · Compare histories coherently

The dominant Kraus operator *P* supplies a common input factor. Removing it on paper gives $`T_i=K_iP^{-1}`$. Two orders can now be compared in common coordinates. When the branch labels are $`i,a`$, their difference is $`T_{i}T_{a}-T_{a}T_{i}`$.

In the [relative law](../science/relative-law.md), matching the dominant row first makes the remaining error a positive Gram matrix. This is why a residual in amplitude appears **squared** in the final bound. Conversely the reference test subtracts two amplitudes that agree for the target. The proof has to bound an entire column of errors at once to avoid a cost proportional to the number of labels. The [four-level example](../science/sharpness.md) shows how changing a coherence can lower the error even when the leading prediction is accurate.

### M21–M25 · Make the guarantee uniform

For a larger error budget, the receiver can use the complement of the known channel on the system it receives. For a smaller budget, the [global construction](../science/global-bound.md) solves two linear equations on matrices. The alternating inverse corrects coherences. The positive inverse pays enough weight into the noise block to obtain a physical map. A filler state restores trace preservation.

The last step retains the dominant component of a purified output and combines all other components into a single orthogonal vector. Only this particular input has been compressed to two directions. The simulator is fixed before the input is chosen. The polynomial certificate covers all possible weights of those directions.

### M26–M30 · See why the two limits differ

The [Pauli family](../science/finite-noise.md) admits an exact compression of a different kind. A maximally entangled test converts every simulator into a density matrix on the error labels. Conversely each such matrix specifies a simulator. The two directions together justify minimizing over just those matrices.

In the many-qubit limit the attainable plane becomes an ellipse. The target point on the Bloch circle is outside it. Its distance to the ellipse is the reconstruction error. Shrinking the probability first probes the neighborhood of one point on the circle. Keeping the probability fixed explores the full gap. The [plot and checks](../verification/README.md) show how to reproduce the difference.

The ellipse describes this family. The universal proof needs no Pauli symmetry. The interval between the two bounds remains a question about arbitrary channels.

[Return to the milestone map](MILESTONES.md)
