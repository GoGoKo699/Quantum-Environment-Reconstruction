"""Numerical checks of the relative law using explicit joint states (NumPy).

Run with python3 verification/check_relative.py from the repository root.
These tests use full matrix units or entangled inputs, without a diamond SDP.
"""

from math import sqrt

import numpy as np

TOL = 3e-11
RNG = np.random.default_rng(20261227)


def close(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=TOL)


def norm(a):
    return np.linalg.norm(a, 2)


def adj(a):
    return a.conj().T


def square(a):
    return adj(a) @ a


def gram(blocks):
    return sum(square(block) for block in blocks)


def power(a, exponent):
    close(a, adj(a))
    vals, vecs = np.linalg.eigh(a)
    assert vals[0] > 0
    return (vecs * vals**exponent) @ adj(vecs)


def complex_draw(rows, cols):
    return (RNG.standard_normal((rows, cols))
            + 1j * RNG.standard_normal((rows, cols)))


def unit(n, i, j):
    return np.outer(np.eye(n)[i], np.eye(n)[j])


def metrics(T):
    """Column norms, finite lower bound and trace repair from the theorem."""
    y = norm(gram(T[1:]))
    c = norm(np.vstack([i @ j - j @ i for i in T for j in T]))
    assert y < 1 and c <= 2 * y + TOL
    a = c + 2 * sqrt(y) * (1 + sqrt(y))
    b = (1 + y) * (1 + sqrt(y))
    ell = 2 * (1 - y) * c / (b + sqrt(b*b + 4*a*(1-y)*c))
    lower = 2 * ell**2 / (1 + y)
    factor = y / (1-y)**3 + (1 + y / (1-y)**1.5)**2
    z = factor * c**2 / (1 - y*y)
    assert lower <= 2 * z / (1+z) + TOL
    return y, c, lower, z


def preliminary(T):
    """Solve L(H)=I and L(Y0* Yi)=Ti in row-major coordinates."""
    n = T[0].shape[0]
    L = sum(np.kron(adj(t), t.T) for t in T)
    solutions = np.linalg.solve(L, np.array(T).reshape(len(T), -1).T)
    H, *other = solutions.T.reshape(len(T), n, n)
    inv = power(H, -0.5)
    return [power(H, 0.5)] + [inv @ block for block in other]


def environment_kraus(blocks):
    """Regroup the dilation by residual index, leaving the label as output."""
    return np.array(blocks).transpose(1, 0, 2)


def compose(outer, inner):
    return [a @ b for a in outer for b in inner]


def joint_output(kraus, vector):
    """Input coefficients have axes (system, reference)."""
    out = (np.array(kraus) @ vector).reshape(len(kraus), -1)
    return out.T @ out.conj()


def check_upper(T):
    n, h = T[0].shape[0], len(T)
    I = np.eye(n)
    P = power(gram(T), -0.5)
    K = [t @ P for t in T]
    close(gram(K), I)
    y, c, _, z = metrics(T)
    Y = preliminary(T)
    R = [[v @ t - Y[0] @ t @ ti for t in T] for ti, v in zip(T, Y)]
    assert norm(np.vstack([v for row in R for v in row]))**2 <= z*(1-y*y) + TOL

    # Unnormalized Choi input tests all matrix units in one call.
    target = joint_output(environment_kraus(K), I)
    composed = compose(environment_kraus(Y), K)
    error = joint_output(composed, I) - target
    residual = [np.vstack(row) @ P for row in R]
    close(error, joint_output(environment_kraus(residual), I))
    close(error[:n], 0)

    deficit = (1 + z) * I - gram(Y)
    assert np.linalg.eigvalsh(deficit)[0] >= -TOL
    # Preparing label zero after the receiver contributes this Choi block.
    filler = sum(adj(k) @ deficit @ k for k in K)
    W = error + np.kron(unit(h, 0, 0), filler.T)
    assert np.linalg.eigvalsh(W)[0] >= -TOL
    close(np.trace(W.reshape(h, n, h, n), axis1=0, axis2=2), z * I)
    if c < TOL:
        close(error, 0)
        close(deficit, 0)


def check_reference(T):
    """Directly implement the reference test, including a wrong-sign control."""
    n, h = T[0].shape[0], len(T)
    P = power(gram(T), -0.5)
    K = [t @ P for t in T]
    y = metrics(T)[0]
    alpha = y**(-0.25)
    # A generic trace-preserving simulator with a rectangular residual space.
    V = np.linalg.qr(complex_draw(h * (n+1), n))[0]
    Y = V.reshape(h, n+1, n)
    u = complex_draw(n, 1)
    u /= np.linalg.norm(u)
    w = np.linalg.solve(P, np.hstack([u] + [alpha*t @ u for t in T[1:]]))
    assert np.linalg.norm(w)**2 <= (1+y)*(1+sqrt(y)) + TOL
    target = joint_output(environment_kraus(K), w)
    simulated = joint_output(compose(environment_kraus(Y), K), w)
    residual = sum(np.linalg.norm((Y[i] @ t - Y[0] @ t @ T[i]) @ u)**2
                   for t in T for i in range(1, h))
    for sign in (-1, 1):
        vectors = [(unit(h, i, 0) + sign * unit(h, 0, i) / alpha).ravel()
                   for i in range(1, h)]
        projector = square(np.array(vectors)) / (1 + alpha**-2)
        close(square(projector), projector)
        weight = np.trace(target @ projector)
        if sign == -1:
            close(weight, 0)
            close(np.trace(simulated @ projector), residual / (1 + alpha**-2))
        else:
            assert weight.real > 1e-6


def check_four_levels(t):
    def e(i, j):
        return unit(4, i, j)

    T = [np.eye(4), t*(e(1, 0)+e(3, 2)), t*(e(2, 0)-e(3, 1))]
    y, c, lower, _ = metrics(T)
    close(y, 2*t*t)
    close(c*c, 8*t**4)
    a = 1 - t*t + 2*sqrt(2)*t*(1+t*t)
    q = 16*t**4 / (a + sqrt(a*a - 32*t**4))
    assert lower <= 2*q < 2*c*c
    h, b = sqrt(t*t - t**4 + q/2), sqrt(1 - t*t)
    Y = [np.diag([sqrt(1-2*t*t+2*t**4-q), b, b, 1]),
         h*e(1, 0) + t*e(3, 2), h*e(2, 0) - t*e(3, 1)]
    G = [-e(1, 1) - e(2, 2) + e(3, 3), e(1, 0)/sqrt(2), e(2, 0)/sqrt(2)]
    close(gram(Y), np.eye(4))
    close(gram(G), np.eye(4))
    P = power(gram(T), -0.5)
    K = [op @ P for op in T]
    target = joint_output(environment_kraus(K), np.eye(4))
    predicted = q * (joint_output(environment_kraus(G), P)
                     - np.kron(unit(3, 0, 0), square(P).T))
    actual = joint_output(compose(environment_kraus(Y), K), np.eye(4)) - target
    close(actual, predicted)
    # Reversing the path sign leaves trace preservation intact.
    Y[2] += 2 * t * e(3, 1)
    close(gram(Y), np.eye(4))
    bad = joint_output(compose(environment_kraus(Y), K), np.eye(4)) - target
    assert norm(bad - predicted) > t
    return (1 - q / c**2) / sqrt(y)


def check_ratios(s):
    I = np.eye(2)
    B = [s * unit(2, 0, 1), s * I]
    close(B[0] @ B[1], B[1] @ B[0])
    T = [I] + [b @ power(I - gram(B), -0.5) for b in B]
    a, b = (1-s*s)**-0.5, (1-2*s*s)**-0.5
    _, c, lower, _ = metrics(T)
    close(c*c, 2*s**4*b*b*(b-a)**2)
    assert lower > 0
    check_upper(T)
    reverse = [I] + B
    P = power(gram(reverse), -0.5)
    K1, K2 = (op @ P for op in B)
    assert norm(K1 @ K2 - K2 @ K1) > 1e-6
    check_upper(reverse)


if __name__ == "__main__":
    for n, k, y in ((2, 1, .08), (3, 4, .17), (4, 2, .4), (2, 6, .73)):
        noise = [complex_draw(n, n) for _ in range(k)]
        scale = sqrt(y / norm(gram(noise)))
        ratios = [np.eye(n)] + [scale * op for op in noise]
        check_upper(ratios)
        check_reference(ratios)
    slopes = [check_four_levels(t) for t in (.1, .05, .01, .001)]
    assert abs(slopes[-1] - 2) < .01
    check_ratios(.15)
    print("Relative law: Choi, reference, ratio and sign checks passed.")
    print("Four-level correction / sqrt(y):", [round(float(v), 6) for v in slopes])
