"""Exact Bernstein certificate for the global upper bound. Python 3.10+, no packages.

Run with python3 verification/check_global.py from the repository root.
"""

from fractions import Fraction as F
from math import comb


C = F(2423, 1000)
LIMIT = F(171, 1000)
PIECES = 8


def numerators(s, c):
    """Return three scalar inequalities and three determinant coefficients."""
    t = 1 - 6*s*s
    ell = 1 - 2*s
    Z = s*(t*t - ell*ell)
    W = ell*ell + Z
    B = W - ell*t*t
    H = W - ell*ell*t
    M = 2*c*s*s*W

    def det(r):
        p = s*r
        return (M - (1-p)*Z)*(M - p*B) - p*(1-p)*H*H

    # In the degree-two Bernstein basis in r the endpoint coefficients
    # are the endpoint values. The midpoint weights are 1/4, 1/2, 1/4.
    left, right = det(0), det(1)
    middle = 2*det(F(1, 2)) - (left + right)/2
    return t*t - ell, M - Z, M - s*B, left, middle, right


def interpolate(values):
    """Recover ascending power coefficients from values at 0, 1, ..., n."""
    result = [F(0)] * len(values)
    basis = [F(1)]
    for k in range(len(values)):
        # Newton's expansion uses the kth forward difference times binom(s,k).
        for j, a in enumerate(basis):
            result[j] += values[0]*a
        values = [b-a for a, b in zip(values, values[1:])]
        basis = [(a-k*b)/(k+1) for a, b in zip([F(0)] + basis, basis + [F(0)])]
    return result


def bernstein(poly, start, width):
    """Bernstein coefficients on [start, start + width]."""
    n = len(poly)-1
    # First substitute s = start + width*u in the power basis.
    powers = [width**j * sum(comb(k, j)*poly[k]*start**(k-j)
                             for k in range(j, n+1)) for j in range(n+1)]
    # u^j has coefficient binom(i,j)/binom(n,j) at Bernstein index i.
    return [sum(powers[j]*F(comb(i, j), comb(n, j)) for j in range(i+1))
            for i in range(n+1)]


def certify(c):
    # Z, W, B and H have degree at most five, M at most seven. Thus
    # degree <= 14 before division makes 15 interpolation nodes exact.
    samples = [numerators(F(i), c) for i in range(15)]
    labels = ('t^2 - ell', 'M - Z', 'M - sB', 'det[0]', 'det[1]', 'det[2]')
    factors = (1, 2, 2, 4, 4, 4)
    degrees = (3, 5, 5, 10, 10, 10)
    width = LIMIT / PIECES
    for name, power, degree, values in zip(labels, factors, degrees, zip(*samples)):
        raw = interpolate(values)
        if any(raw[:power]) or any(raw[power+degree+1:]) or not raw[power+degree]:
            raise AssertionError(f'Unexpected factor or degree for {name}')
        poly = raw[power:power+degree+1]
        smallest = min((value, k, i) for k in range(PIECES)
                       for i, value in enumerate(bernstein(poly, k*width, width)))
        value, k, i = smallest
        if value <= 0:
            raise AssertionError(f'{name} on piece {k}, index {i} gives {value}')
        print(f'({name})/s^{power}   minimum coefficient {value}   piece {k}, index {i}')


if __name__ == '__main__':
    # Above LIMIT, the independent bound 1/sqrt(s) is smaller than C.
    if LIMIT*C*C <= 1:
        raise AssertionError('The two ranges do not overlap.')
    certify(C)
    print(f'All Bernstein coefficients are positive. Global bound {C}.')
