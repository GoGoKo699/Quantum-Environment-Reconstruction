# Reproducing the reconstruction bounds

[Overview](../README.md) · [Model](../science/model.md) · [Reading guide](../learning/WATROUS_BRIDGE.md)

Use Python 3.10 or later in an environment with NumPy. Run the suite from the repository root. The two exact checks also run separately without external packages. The figure uses Matplotlib only if you rebuild it.

```bash
python3 -m pip install numpy
python3 verification/run_all.py
```

The runner executes each check in a fresh isolated interpreter with assertions on and stops on failure. A successful run ends with `All four checks passed.` The tested environment used Python 3.12, NumPy 2.3.5 and Matplotlib 3.10.8.

## Exact comparisons

- [check_global.py](check_global.py) verifies the [polynomial inequalities](../science/global-bound.md#exact-scalar-certificate). It recovers the numerators by rational interpolation, checks their vanishing orders, and converts each piece to Bernstein form. All 392 coefficients are positive. The smallest is between 0.00221 and 0.00222.
- [check_finite.py](check_finite.py) checks [the Pauli family](../science/finite-noise.md). It enumerates commutation signs through seven qubits and uses rational enclosures of square roots to certify the five-versus-six transition at probability 2/25. It verifies the resultant identity, the comparison polynomial and the enclosure of the limiting peak between 2.16996062906626 and 2.16996062906627.

## Numerical checks and construction

- [check_relative.py](check_relative.py) builds Choi matrices and joint states directly. It checks the Gram residual, filler, reference projection, noncommuting ratios and [four-level identity](../science/sharpness.md). At amplitude 0.001 the scaled correction is approximately 1.99366, approaching two.
- [check_simulator.py](check_simulator.py) constructs Kraus matrices for the [global simulator](../science/global-bound.md). It checks positivity, trace preservation and the positive difference from the weighted comparison map on all matrix units of each sample. Examples include nonscalar dominant operators, loose budgets and nontrivial polar unitaries. The matrix tests use tolerances of order $`3\times10^{-11}`$.

To use the construction, run the following in the `verification` directory.

```python
import numpy as np
from check_simulator import simulator

p = 0.08
noise = np.array([np.sqrt(1-p)*np.eye(2), np.sqrt(p)*np.eye(2)[::-1]])
operators = simulator(noise, p)
rho = np.diag([0.7, 0.3])
received = sum(k @ rho @ k.conj().T for k in noise)
estimate = sum(d @ received @ d.conj().T for d in operators)
print(estimate.trace().real)  # approximately 1
```

The supplied scalar is half the original full diamond distance, which equals the flip probability in this example. For the small-noise branch supply Kraus labels with the dominant operator first, as in the [selection argument](../science/model.md#selecting-a-dominant-kraus-operator). The function checks its singular value and returns the simulator in the original receiver coordinates. It does not learn a channel, find the principal label, or estimate a diamond norm from samples.

## Figure

```bash
python3 -m pip install matplotlib
python3 verification/figure.py
```

[figure.py](figure.py) plots the scalar minimum at probability steps of 0.001 by convex minimization. The [image](error-ratio.png) includes the limiting objective with the finite leakage term set to zero. The zero-probability endpoints are analytic limits. The displayed lines interpolate samples. The rational certificates and written proofs establish the threshold and supremum independently of plot resolution.

The finite matrix checks test implementations. General quantifiers, including the bound over all simulators, depend on the proofs.
