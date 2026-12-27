# Quantum environment reconstruction

**How accurately can a receiver reproduce what noise leaked to the environment?** A weakly noisy channel can leave a coherent record of its errors outside the receiver. Even with a full description of the channel, the receiver sees only the transmitted system.

Write $`\varepsilon`$ for the channel's distance from the identity and $`\eta`$ for the smallest error in reconstructing the environment. Both use the **full diamond norm**, so one simulator must work even on inputs entangled with a reference.

The sharp coefficient of $`\varepsilon^2`$ as noise vanishes is **2**, uniformly over dimension. At finite noise the worst case is strictly larger.

| Question | Result |
|---|---|
| How large can the ratio get as noise vanishes? | [Exactly 2 in the limit](science/model.md#the-local-coefficient), even allowing the dimension to grow |
| What works at every noise strength? | [An explicit simulator](science/global-bound.md) gives $`\eta\le 2.423\,\varepsilon^2`$ |
| Can the coefficient 2 fail in a small system? | [Six qubits suffice](science/finite-noise.md#six-qubits-versus-five-at-fixed-probability) for anticommuting Pauli errors with total probability 8% |
| What is the best universal coefficient? | [The lower bound](science/finite-noise.md) exceeds 2.16996062906626. The exact answer remains open. |

![Error ratio for equal-weight anticommuting Pauli noise. At 8 percent the six-qubit curve crosses above two and the five-qubit curve stays below.](verification/error-ratio.png)

The dots mark 8% error probability. The limiting curve takes the number of qubits to infinity at fixed probability. Its peak near 7.61% is the supremum for this family. At zero the graph uses the right-hand limits. The [numerical plot](verification/figure.py) illustrates the [analytical comparison](science/finite-noise.md#why-no-finite-member-beats-that-peak).

## What controls the error?

An error that first moves a system and then changes its phase can leave a different record when the order is reversed. The [relative law](science/relative-law.md) measures that difference using noise operators normalized by the dominant Kraus operator. It gives matching leading bounds even when the error is much smaller than quadratic. A [four-level example](science/sharpness.md) shows the first correction is sharp.

For finite noise, [two matrix inverses](science/global-bound.md#two-inverse-maps-below-the-cutoff) give a simulator that balances error probabilities against coherences. The inverses are computed offline from the channel description. The receiver implements a trace-preserving channel with no flag, second copy or postselection. The result concerns accuracy and makes no efficient gate compilation claim.

## Reading routes

- Start with the [model and quantifiers](science/model.md), then follow the two upper bounds and the [finite-noise obstruction](science/finite-noise.md).
- For a guided introduction, use the [Watrous bridge](learning/WATROUS_BRIDGE.md) and the [30 milestones](learning/MILESTONES.md).
- For attribution, see [related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib). The [retrieval guide](llms.txt) points to individual arguments.

## Reproduce the checks

Run from the repository root with Python 3.10 or later and NumPy installed.

```bash
python3 verification/run_all.py
```

The [verification guide](verification/README.md) distinguishes exact rational certificates from numerical checks of the reconstructed channels. The examples include noncommuting errors, redundant Kraus lists and inputs entangled with a reference.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
