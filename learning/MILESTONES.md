# Understanding environment reconstruction in 30 milestones

[Project overview](../README.md) · [Watrous bridge](WATROUS_BRIDGE.md) · [Scientific model](../science/model.md)

Can a receiver recreate the information that leaked into an environment, including correlations with an unseen reference?

The first **nine milestones** assemble the physical experiment and its error measure. The remaining **21 milestones** connect the weak-noise mechanism, the all-channel construction and the finite-noise obstruction. These three arguments need separate treatment because a sharp local coefficient can underestimate the error at a fixed noise strength.

Section numbers refer to John Watrous, *The Theory of Quantum Information* (2018), using the [author’s Waterloo draft and notation guide](WATROUS_BRIDGE.md). The textbook supplies background. Each linked proof develops the project-specific steps.

| Route | Scientific question |
|---|---|
| [M01](#m01-a-system-and-a-reference)–[M09](#m09-the-complete-reconstruction-problem) | What does a receiver have to simulate? |
| [M10](#m10-one-dominant-branch)–[M20](#m20-the-local-supremum) | How does branch order control weak noise? |
| [M21](#m21-direct-simulation-at-larger-errors)–[M25](#m25-a-bound-for-every-noise-strength) | What can one guarantee for every channel? |
| [M26](#m26-a-coherent-flag-test)–[M30](#m30-what-the-two-constants-say) | Which finite devices exceed the local prediction? |

## Phase I · Background and preliminaries

### M01 A system and a reference

**Central question.** What else can be entangled with the input?

**Understanding target.** Track the input, the receiver, the environment and an untouched reference. Describe each local state by tracing out the other registers.

**Prerequisites.** None within this map.

**Conceptual connection.** A receiver can reproduce a marginal state while losing correlations visible to the tester.

**Canonical sources.** Watrous §2.1 · [Registers and inputs](../science/model.md#one-receiver-two-possible-outputs)

### M02 Two outputs of one isometry

**Central question.** What information leaves the receiver?

**Understanding target.** Build an isometry from a Kraus list. Obtain the channel and its complement by tracing out opposite registers.

**Prerequisites.** [M01](#m01-a-system-and-a-reference).

**Conceptual connection.** One physical interaction fixes both maps, so the receiver must simulate a specific target.

**Canonical sources.** Watrous §§2.2.1–2.2.2 · [Complementary outputs](../science/model.md#one-receiver-two-possible-outputs)

### M03 Coherence between error labels

**Central question.** Why would the right error frequencies still give the wrong answer?

**Understanding target.** Apply the adjoint complement to a matrix unit. Explain how the products of distinct Kraus operators determine off-diagonal entries.

**Prerequisites.** [M02](#m02-two-outputs-of-one-isometry).

**Conceptual connection.** A classical sampler can copy known Pauli probabilities while missing every input-dependent coherence.

**Canonical sources.** Watrous §2.2.1 · [Adjoint identity](../science/model.md#one-receiver-two-possible-outputs)

### M04 A physical simulator

**Central question.** How can we verify a proposed operation on all inputs?

**Understanding target.** Read complete positivity from a positive Choi matrix or a Gram factorization. Check trace preservation separately via the adjoint identity effect.

**Prerequisites.** [M02](#m02-two-outputs-of-one-isometry), [M03](#m03-coherence-between-error-labels).

**Conceptual connection.** The block representation lets us build a simulator and identify any missing trace condition.

**Canonical sources.** Watrous §§2.2.1–2.2.2 · [Simulator blocks](../science/relative-law.md#columns-and-the-reconstruction-residual)

### M05 A binary test and its normalization

**Central question.** How much can one event distinguish two normalized outputs?

**Understanding target.** Relate the trace norm of a traceless Hermitian difference to twice the largest event gap. Use an observable divided by its operator norm to certify a lower bound.

**Prerequisites.** [M01](#m01-a-system-and-a-reference).

**Conceptual connection.** An observed probability difference gives a quantitative witness with a specific factor of two.

**Canonical sources.** Watrous §§1.1.3, 2.3.1, 3.1.1 · [Full norm convention](../science/model.md#one-receiver-two-possible-outputs)

### M06 The diamond norm

**Central question.** What must hold even for a receiver that never sees the reference?

**Understanding target.** Maximize the full output trace norm over joint inputs. Explain why one entangled test proves a lower bound while a simulator guarantee must cover all tests.

**Prerequisites.** [M04](#m04-a-physical-simulator), [M05](#m05-a-binary-test-and-its-normalization).

**Conceptual connection.** The reference strengthens the test without giving the simulator additional resources.

**Canonical sources.** Watrous §§3.3.1–3.3.3 · [Operational norm](../science/model.md#one-receiver-two-possible-outputs)

### M07 Freedom of representation

**Central question.** Does a different set of error labels change the optimal simulation error?

**Understanding target.** Embed a minimal environment into a larger one and construct a trace-preserving return map. Explain why the receiver can undo a known output rotation.

**Prerequisites.** [M02](#m02-two-outputs-of-one-isometry), [M04](#m04-a-physical-simulator), [M06](#m06-the-diamond-norm).

**Conceptual connection.** These operations preserve the simulation optimum. The distance to the identity still refers to the original channel.

**Canonical sources.** Watrous §§2.2.1–2.2.2, 3.3.1 · [Equivalent representations](../science/model.md#one-receiver-two-possible-outputs)

### M08 Columns of operators

**Central question.** How can a norm track many branches at once?

**Understanding target.** Stack their outputs on one input. Express the squared column norm as the largest eigenvalue of the sum of squared operators. Distinguish this from summing individual worst cases.

**Prerequisites.** [M03](#m03-coherence-between-error-labels), [M04](#m04-a-physical-simulator).

**Conceptual connection.** A bound on the whole column can remain useful as the number of errors grows.

**Canonical sources.** Watrous §1.1.3 · [Column convention](../science/relative-law.md#columns-and-the-reconstruction-residual)

### M09 The complete reconstruction problem

**Central question.** What does a sharp coefficient have to cover?

**Understanding target.** Minimize over a single channel from receiver to environment for each known noise model. Compare the supremum in shrinking neighborhoods with the supremum over every nonzero noise strength.

**Prerequisites.** [M06](#m06-the-diamond-norm), [M07](#m07-freedom-of-representation), [M08](#m08-columns-of-operators).

**Conceptual connection.** The local problem allows dimension and noise direction to change. A calculation for one fixed noise mixture alone cannot settle it.

**Canonical sources.** Watrous §§3.3.1–3.3.3 · [Local and global objectives](../science/model.md#two-constants-with-different-quantifiers)

## Phase II · Narrative and innovation

### M10 One dominant branch

**Central question.** Can one branch work uniformly for every input?

**Understanding target.** Test each purified input against itself. Use the shortest vector of the convex set of Kraus expectations to choose one label rotation, then take a polar decomposition.

**Prerequisites.** [M07](#m07-freedom-of-representation), [M09](#m09-the-complete-reconstruction-problem).

**Conceptual connection.** The resulting positive branch has squared singular values at least one minus half the original diamond distance. This brings arbitrary weak noise into the same coordinates.

**Canonical sources.** Watrous §§2.1, 3.2.1 · [Principal branch selection](../science/model.md#selecting-a-dominant-kraus-operator)

### M11 Comparing branch orders

**Central question.** Why divide each Kraus operator by the dominant one on the right?

**Understanding target.** Write $`T_i=K_iP^{-1}`$ and factor the channel adjoint through $`L=\mathrm{id}+\Psi`$. Form the column of commutators and count both orders of every distinct pair.

**Prerequisites.** [M08](#m08-columns-of-operators), [M10](#m10-one-dominant-branch).

**Conceptual connection.** The ratios compare error paths in common coordinates. The inverse of the dominant branch enters only the design calculation.

**Canonical sources.** Watrous §§1.1.3, 2.2.1 · [Relative theorem](../science/relative-law.md#statement)

### M12 The residual of reconstruction

**Central question.** What remains when a candidate matches the dominant branch?

**Understanding target.** Expand the difference between a simulated branch column and the dominant simulated column followed by its target ratio. Isolate a mismatch term and an ordered commutator.

**Prerequisites.** [M04](#m04-a-physical-simulator), [M11](#m11-comparing-branch-orders).

**Conceptual connection.** This identity supplies one object for both the simulator design and the lower-bound test.

**Canonical sources.** Watrous §2.2.2 · [Residual identity](../science/relative-law.md#columns-and-the-reconstruction-residual)

### M13 Matching the dominant row

**Central question.** How can the simulator match all coherences with label zero?

**Understanding target.** Use the convergent inverse series for $`L`$ to choose the first simulator block and the other blocks. Explain why the remaining adjoint error is a positive Gram matrix.

**Prerequisites.** [M11](#m11-comparing-branch-orders), [M12](#m12-the-residual-of-reconstruction).

**Conceptual connection.** Matching one row makes the leading residual enter quadratically and gives a construction with no rank factor.

**Canonical sources.** Watrous §§2.2.1–2.2.2 · [Matching and residual control](../science/relative-law.md#upper-bound-by-an-explicit-simulator)

### M14 Repairing the trace

**Central question.** How can a preliminary completely positive map run deterministically?

**Understanding target.** Bound its excess trace by grouping even and odd inverse powers. Add a fixed-state preparation with the complementary effect and rescale both outcomes together.

**Prerequisites.** [M04](#m04-a-physical-simulator), [M13](#m13-matching-the-dominant-row).

**Conceptual connection.** Every input contributes to the error guarantee. No successful branch receives a special normalization.

**Canonical sources.** Watrous §§2.2.2, 2.3.1 · [Trace repair](../science/relative-law.md#upper-bound-by-an-explicit-simulator)

### M15 A forbidden outcome

**Central question.** How can one reference test expose all the residuals?

**Understanding target.** Pair each excited label with a reference label so the target amplitudes cancel. Track the normalization of the joint state and the orthogonal test vectors.

**Prerequisites.** [M05](#m05-a-binary-test-and-its-normalization), [M06](#m06-the-diamond-norm), [M12](#m12-the-residual-of-reconstruction).

**Conceptual connection.** An event of probability zero for the true environment measures the squared residual for any proposed simulator.

**Canonical sources.** Watrous §§2.3.1, 3.3.1 · [Joint probe](../science/relative-law.md#lower-bound-by-a-reference-test)

### M16 From a small error to small commutators

**Central question.** Can a simulator hide an order mismatch inside its own dilation?

**Understanding target.** Use the label-zero probability to bound the dominant block from below. Apply amplified norm duality to the column of dominant-row errors and recover the needed component of the mismatch.

**Prerequisites.** [M08](#m08-columns-of-operators), [M15](#m15-a-forbidden-outcome).

**Conceptual connection.** The estimate avoids assuming that different operator columns attain their norms on the same input.

**Canonical sources.** Watrous §§1.1.3, 3.3.1–3.3.3 · [Recovering commutators](../science/relative-law.md#lower-bound-by-a-reference-test)

### M17 A uniform relative estimate

**Central question.** What if the error is far smaller than the square of the noise strength?

**Understanding target.** Combine the two bounds to explain why the leading prediction is twice the squared commutator-column norm. Treat the commuting case separately before dividing.

**Prerequisites.** [M14](#m14-repairing-the-trace), [M16](#m16-from-a-small-error-to-small-commutators).

**Conceptual connection.** A relative estimate still conveys information when the commutators shrink exceptionally fast. Commuting ratios give exact reconstruction under the dominance condition.

**Canonical sources.** Watrous §1.1.3 · [Dimension-independent estimate](../science/relative-law.md#statement)

### M18 Two misleading raw tests

**Central question.** Can the unnormalized noise operators decide exact reconstruction?

**Understanding target.** Compare a commuting qubit pair whose ratios fail to commute with a commuting ratio pair whose raw operators fail to commute.

**Prerequisites.** [M11](#m11-comparing-branch-orders), [M17](#m17-a-uniform-relative-estimate).

**Conceptual connection.** The two examples distinguish an exactly zero error from one that first appears at eighth order in the example parameter.

**Canonical sources.** Watrous §2.2.1 · [Qubit examples](../science/sharpness.md#raw-noise-operators-fail-in-both-directions)

### M19 A sharp square-root correction

**Central question.** Could the relative remainder always be linear in the branch weight?

**Understanding target.** Follow the two paths on four levels and their opposite signs. Use a trace-preserving dilation and the difference of two channels to bound the error on every input.

**Prerequisites.** [M14](#m14-repairing-the-trace), [M17](#m17-a-uniform-relative-estimate).

**Conceptual connection.** A simulator with a deliberate coherence mismatch attains the first correction allowed by the converse. This pins down the worst relative shortfall.

**Canonical sources.** Watrous §§2.2.2, 3.3.1 · [Four-level construction](../science/sharpness.md#four-levels-suffice) · [All-input certificate](../science/sharpness.md#a-certificate-for-the-full-diamond-norm)

### M20 The local supremum

**Central question.** Why does the number two survive unbounded dimension?

**Understanding target.** Bound the whole commutator column by twice the squared ratio-column norm. In the reverse direction count the ordered pairs of anticommuting Paulis and take the weak-noise limit at each fixed qubit count.

**Prerequisites.** [M09](#m09-the-complete-reconstruction-problem), [M10](#m10-one-dominant-branch), [M17](#m17-a-uniform-relative-estimate).

**Conceptual connection.** Uniformity is needed for the upper bound. The reverse bound needs only a sequence of fixed-family limits.

**Canonical sources.** Watrous §§3.3.1–3.3.3 · [Local coefficient](../science/model.md#the-local-coefficient) · [Pauli family](../science/finite-noise.md#the-experiment)

### M21 Direct simulation at larger errors

**Central question.** When can the receiver apply the original complement to its own state?

**Understanding target.** Compare the original dilation with appending a fixed label. Use the overlap of pure states, partial trace and cancellation of the replacement channel on a trace-zero difference.

**Prerequisites.** [M06](#m06-the-diamond-norm), [M10](#m10-one-dominant-branch), [M20](#m20-the-local-supremum).

**Conceptual connection.** This inexpensive argument covers half-distances at least 0.171. Below that cutoff its normalized bound becomes too large.

**Canonical sources.** Watrous §§3.2.1, 3.3.1 · [Direct construction](../science/global-bound.md#a-direct-simulator-above-the-cutoff)

### M22 Two inverses for smaller errors

**Central question.** Why use both alternating and positive series?

**Understanding target.** Distinguish the inverse that matches the dominant row from the inverse that sums positive contributions of all word lengths. Compare their identity effects using the even and odd terms.

**Prerequisites.** [M11](#m11-comparing-branch-orders), [M13](#m13-matching-the-dominant-row), [M21](#m21-direct-simulation-at-larger-errors).

**Conceptual connection.** The comparison allows attenuation of the coherences while retaining useful positive weight in the other block.

**Canonical sources.** Watrous §§1.1.3, 2.2.1 · [Series comparison](../science/global-bound.md#two-inverse-maps-below-the-cutoff)

### M23 A second physical simulator

**Central question.** Where does positivity come from after attenuation?

**Understanding target.** Build a Gram matrix indexed by words of ratios. Rescale its columns, increase the first diagonal block and verify the trace budget before filling the deficit.

**Prerequisites.** [M04](#m04-a-physical-simulator), [M14](#m14-repairing-the-trace), [M22](#m22-two-inverses-for-smaller-errors).

**Conceptual connection.** The word expansion proves positivity. Finite matrix solves and a Choi factorization specify the actual operation.

**Canonical sources.** Watrous §§2.2.1–2.2.2 · [Block construction](../science/global-bound.md#a-positive-block-matrix-gives-a-simulator)

### M24 An effective two-dimensional test

**Central question.** How do many labels reduce to a pair of amplitudes?

**Understanding target.** Group a purified target into label zero and its orthogonal complement. Drop only positive simulator terms, then bound the positive part before partial trace.

**Prerequisites.** [M05](#m05-a-binary-test-and-its-normalization), [M23](#m23-a-second-physical-simulator).

**Conceptual connection.** Subtracting a positive matrix from a rank-one target leaves at most one positive eigenvalue. Trace preservation of the actual outputs recovers the full norm.

**Canonical sources.** Watrous §§3.1.1, 3.3.1 · [Two-group comparison](../science/global-bound.md#bounding-the-error-with-a-two-dimensional-test)

### M25 A bound for every noise strength

**Central question.** How do finitely many rational signs cover continuously many channels?

**Understanding target.** Translate an eigenvalue ceiling into two diagonal tests and a determinant test. Explain why positive Bernstein coefficients on closed subintervals certify the inequalities between sampled values.

**Prerequisites.** [M21](#m21-direct-simulation-at-larger-errors), [M24](#m24-an-effective-two-dimensional-test).

**Conceptual connection.** Joining the two simulator ranges gives the universal upper bound 2.423. This certificate concerns performance and provides no efficiency guarantee.

**Canonical sources.** Watrous §1.1.3 · [Polynomial certificate](../science/global-bound.md#exact-scalar-certificate)

### M26 A coherent flag test

**Central question.** How can a finite-noise witness constrain every simulator?

**Understanding target.** Send half a maximally entangled state and apply a controlled Pauli to the reference after simulation. Match the extracted flag matrix with the adjoint construction for any candidate density matrix.

**Prerequisites.** [M04](#m04-a-physical-simulator), [M06](#m06-the-diamond-norm), [M20](#m20-the-local-supremum).

**Conceptual connection.** The two directions turn the full diamond optimization into an exact trace-norm optimization over flag states.

**Canonical sources.** Watrous §§2.2.1, 3.3.1 · [Extraction and realization](../science/finite-noise.md#reducing-arbitrary-simulators-to-a-flag-state)

### M27 One scalar and a qubit threshold

**Central question.** What is gained by compressing to the uniform error direction?

**Understanding target.** Fix the vacuum population. Minimize the two-dimensional residual using the population bound and a coherence clipped to the allowed range. Construct a flag state attaining both residual bounds.

**Prerequisites.** [M05](#m05-a-binary-test-and-its-normalization), [M26](#m26-a-coherent-flag-test).

**Conceptual connection.** At 8% error a physical simulator keeps five qubits below two. An observable proves that six exceed it within this family.

**Canonical sources.** Watrous §3.1.1 · [Scalar optimum](../science/finite-noise.md#an-exact-one-variable-formula) · [Finite certificates](../science/finite-noise.md#six-qubits-versus-five-at-fixed-probability)

### M28 The limiting ellipse

**Central question.** Where does this family perform worst as its size grows?

**Understanding target.** Hold error probability fixed and take the qubit count to infinity. Interpret the resulting distance to an ellipse using supporting directions. Explain why an interior optimum and a single positive polynomial root identify the maximizing probability.

**Prerequisites.** [M20](#m20-the-local-supremum), [M27](#m27-one-scalar-and-a-qubit-threshold).

**Conceptual connection.** Optimizing the noise strength after taking this limit exposes a larger ratio than the weak-noise calculation.

**Canonical sources.** Watrous §§1.1.3, 3.1.1 · [Ellipse and stationary point](../science/finite-noise.md#optimizing-the-limiting-family)

### M29 Uniformity over the family

**Central question.** Could a finite member exceed the limiting peak?

**Understanding target.** Compare the finite formula at the limiting optimizer with the gain in coherence and loss of population. Identify the range covered directly by contractivity.

**Prerequisites.** [M21](#m21-direct-simulation-at-larger-errors), [M27](#m27-one-scalar-and-a-qubit-threshold), [M28](#m28-the-limiting-ellipse).

**Conceptual connection.** The comparison upgrades a limiting lower bound to an exact family supremum near 2.169960629 at probability 0.07612 in the limit.

**Canonical sources.** Watrous §3.3.1 · [Finite comparison](../science/finite-noise.md#why-no-finite-member-beats-that-peak)

### M30 What the two constants say

**Central question.** How much can weak-noise analysis tell us about a finite device?

**Understanding target.** Combine the uniform relative law, its sharp correction, the local optimum, the constructive ceiling and the anticommuting example. Distinguish the full channel class from the solved family.

**Prerequisites.** [M18](#m18-two-misleading-raw-tests), [M19](#m19-a-sharp-square-root-correction), [M20](#m20-the-local-supremum), [M25](#m25-a-bound-for-every-noise-strength), [M29](#m29-uniformity-over-the-family).

**Conceptual connection.** The sharp local coefficient is two. The universal coefficient exceeds 2.16996062906626 and is at most 2.423. Its precise value and any separate capacity consequences require further arguments.

**Canonical sources.** Watrous §§3.3.1–3.3.3 · [Scope of the results](../science/model.md#two-constants-with-different-quantifiers) · [Upper bound](../science/global-bound.md#exact-scalar-certificate) · [Lower bound](../science/finite-noise.md#why-no-finite-member-beats-that-peak)

[Return to the overview](../README.md) · [Read the bridge](WATROUS_BRIDGE.md)
