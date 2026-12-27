"""Construct and check the simulator from science/global-bound.md using NumPy.

Run with python3 verification/check_simulator.py from the repository root.
"""

import numpy as np


CUTOFF = 0.171
TOL = 3e-11


def _positive(matrix):
    """Check Hermiticity before eigendecomposition, allowing roundoff."""
    np.testing.assert_allclose(matrix, matrix.conj().T, atol=TOL, rtol=0)
    values, vectors = np.linalg.eigh((matrix + matrix.conj().T)/2)
    if values[0] < -TOL:
        raise ValueError(f'Negative eigenvalue {values[0]}')
    return values.clip(min=0), vectors


def _parameters(s):
    K, t = 1/(1-2*s), 1-6*s*s
    return K, t, s*((K*t)**2-1)


def _small_channel(ratios, s):
    """Factor the adjoint Choi matrix in the polar coordinates of the model."""
    h, d, _ = ratios.shape
    eye = np.eye(d)
    noise = ratios[1:]
    K, t, z = _parameters(s)
    # In row-major order vec(A X B) = (A tensor B.T) vec(X).
    psi = sum((np.kron(a.conj().T, a.T) for a in noise),
              np.zeros((d*d, d*d), complex))

    def solve(sign, rhs):
        columns = rhs.reshape(-1, d*d).T
        result = np.linalg.solve(np.eye(d*d) + sign*psi, columns)
        return result.T.reshape(rhs.shape)

    H0, *X = solve(1, ratios)
    blocks = np.empty((h, h, d, d), complex)
    blocks[0, 0] = H0
    if h > 1:
        blocks[0, 1:] = t*np.array(X)
        blocks[1:, 0] = blocks[0, 1:].conj().transpose(0, 2, 1)
        products = np.einsum('ika,jkb->ijab', noise.conj(), noise)
        blocks[1:, 1:] = K*t*t*solve(-1, products)

    # The trace correction always prepares label zero on its branch.
    choi = blocks.transpose(0, 2, 1, 3).reshape(h*d, h*d)
    _positive(choi)
    filler = (1+z)*eye - np.trace(blocks, axis1=0, axis2=1)
    _positive(filler)
    blocks[0, 0] += filler
    choi = blocks.transpose(0, 2, 1, 3).reshape(h*d, h*d)/(1+z)
    values, vectors = _positive(choi)
    # Rows of this square root are flattened simulator Kraus matrices.
    rows = np.sqrt(values)[:, None]*vectors.conj().T
    return rows.reshape(-1, h, d)


def simulator(kraus, s):
    """Return Kraus matrices of a channel from receiver to environment.

    Supply a trace-preserving array of shape (h, d, d) and s = epsilon/2
    for the original channel. The code does not compute a diamond norm.
    For s <= 0.171 the caller must first select the dominant Kraus label
    as in science/model.md. Its squared least singular value must be >= 1-s.
    The small-noise construction also works with any budget s in this range
    satisfying that condition, giving the error bound 4*2.423*s**2.

    The returned array has shape (number of Kraus matrices, h, d). It
    includes the receiver's polar correction and uses the supplied label
    basis for the environment. On input rho, sum A @ rho @ A.conj().T
    over the returned matrices A. No branch information is required.
    """
    a = np.asarray(kraus, dtype=complex)
    if a.ndim != 3 or min(a.shape) < 1 or a.shape[1] != a.shape[2]:
        raise ValueError('Expected a nonempty array of square Kraus matrices.')
    if not 0 <= s <= 1 or not np.isfinite(a).all():
        raise ValueError('Expected finite matrices and 0 <= s <= 1.')
    eye = np.eye(a.shape[1])
    if np.linalg.norm(sum(k.conj().T @ k for k in a) - eye, 2) > TOL:
        raise ValueError('Kraus list is not trace preserving.')
    if s > CUTOFF:
        return a.transpose(1, 0, 2).copy()

    left, singular, right = np.linalg.svd(a[0])
    if singular[-1]**2 < 1 - s - TOL:
        raise ValueError('First Kraus label does not meet the supplied budget.')
    undo = (left @ right).conj().T
    inverse = (right.conj().T / singular) @ right
    ratios = undo @ a @ inverse
    ratios[0] = eye
    return _small_channel(ratios, s) @ undo


def _choi(kraus):
    """Schrödinger-picture Choi matrix in output-first order."""
    rows = kraus.reshape(len(kraus), -1)
    return rows.T @ rows.conj()


def _check(a, s):
    h, d, _ = a.shape
    operators = simulator(a, s)
    J = _choi(operators)
    _positive(J)
    np.testing.assert_allclose(np.trace(J.reshape(h, d, h, d), axis1=0, axis2=2),
                               np.eye(d), atol=TOL, rtol=0)
    target = _choi(a.transpose(1, 0, 2))
    if s > CUTOFF:
        np.testing.assert_allclose(J, target, atol=TOL, rtol=0)
        return

    # Compute the full composite in the original coordinates. Compare to
    # the weighted complement on all matrix units, including coherences.
    composite = (operators[:, None] @ a[None, :]).reshape(-1, h, d)
    K, t, z = _parameters(s)
    weights = np.full((h, h), K*t*t)
    weights[0, :] = weights[:, 0] = t
    weights[0, 0] = 1
    lower = target*np.kron(weights, np.ones((d, d)))/(1+z)
    _positive(lower)
    _positive(_choi(composite) - lower)


def main():
    rng = np.random.default_rng(20261228)

    def draw(shape):
        return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    _check(np.eye(2)[None], 0)
    for s in (0.04, CUTOFF, 0.3, 1.0):
        # For a bit-flip mixture, epsilon/2 equals the flip probability.
        a = np.array([np.sqrt(1-s)*np.eye(2), np.sqrt(s)*np.eye(2)[::-1]])
        _check(a, s)

    # The random tests specify the small-channel budget directly. They
    # include nonscalar P, loose and tight budgets, and a receiver unitary.
    for d, h, s, fraction in ((2, 2, .001, 1), (3, 5, .08, .6),
                              (4, 3, .14, 1), (3, 7, CUTOFF, 1)):
        noise = draw(((h-1)*d, d))
        noise *= np.sqrt(s*fraction)/np.linalg.norm(noise, 2)
        values, vectors = np.linalg.eigh(np.eye(d) - noise.conj().T @ noise)
        if np.ptp(values) < TOL:
            raise AssertionError('Expected a nonscalar dominant block.')
        P = (vectors*np.sqrt(values)) @ vectors.conj().T
        a = np.vstack((P, noise)).reshape(h, d, d)
        _check(a, s)
        unitary, _ = np.linalg.qr(draw((d, d)))
        _check(unitary @ a, s)
    print('Global simulator passed Choi positivity, trace and CP domination checks.')


if __name__ == '__main__':
    main()
