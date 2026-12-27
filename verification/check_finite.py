"""Exact rational certificates for science/finite-noise.md. Python 3.10+, no packages."""

from fractions import Fraction as F
from math import comb, isqrt


def bracket(x):
    """Enclose a nonnegative square root by rational endpoints."""
    x = F(x)
    scale = 10**36
    a = isqrt(x.numerator * scale**2 // x.denominator)
    return F(a, scale), F(a + 1, scale)


def check_signs(m):
    # A Pauli string is a pair of bit masks for X and Z support.
    strings = [(0, 0)]
    for j in range(m):
        strings.extend([(1 << j, (1 << j) - 1), (1 << j, (2 << j) - 1)])
    strings.append((0, (1 << m) - 1))
    n = 2 * m + 1
    for i, (x, z) in enumerate(strings):
        for j, (a, b) in enumerate(strings):
            odd = sum((((x ^ a) & d) ^ ((z ^ b) & c)).bit_count() % 2
                      for c, d in strings[1:])
            expected = 0 if i == j else (n - 1 if min(i, j) == 0 else 2)
            assert odd == expected


def witness(n, x, z, b):
    """Lower bound on eta/epsilon^2 by a two-dimensional support function."""
    p = F(2, 25)
    k = 1 - 2*p + 2*p/n
    d = (b-z)*2*p*(n-1)/n**2
    assert z <= b and b*b <= x*x + z*z
    s = 2*bracket(p*(1-p))[0]
    numerator = x*s + z*(1-2*p) + d - bracket((z+d)**2 + (x*k)**2)[1]
    assert numerator > 0
    return numerator / (bracket(x*x + z*z)[1] * (2*p)**2)


def candidate(n):
    """Physical simulator with an error probability of 1/10."""
    p, a = F(2, 25), F(9, 10)
    k = 1 - 2*p + 2*p/n
    ell = 4*p*(n-1)*(1-a)/n**2
    d = max(abs(v - k*F(3, 10)) for v in bracket(p*(1-p)))
    return (ell + bracket((2*(1-p-a)-ell)**2 + 4*d*d)[1]) / (2*p)**2


def sextic(r):
    return 5*r**6 + 40*r**5 + 109*r**4 + 108*r**3 - 21*r**2 - 96*r - 45


def determinant(rows):
    """Exact Gaussian elimination."""
    a = [list(map(F, row)) for row in rows]
    result = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result *= -1
        result *= a[j][j]
        for i in range(j+1, len(a)):
            scale = a[i][j] / a[j][j]
            a[i] = [u-scale*v for u, v in zip(a[i], a[j])]
    return result


def check_elimination():
    # Sylvester determinant has degree <= 3*4 + 4*2 = 20 in r.
    # Check its identity at 21 distinct integers.
    for r in range(-10, 11):
        h = 1-r*r
        f = [h*h, 2*h*h, h*h-r*r*h-r*r, -2*r*r*h, -r*r*h]
        g = [-2*h, 2*r*r, 2-2*r, r*r-r]
        rows = [[0]*i + f + [0]*(2-i) for i in range(3)]
        rows += [[0]*i + g + [0]*(3-i) for i in range(4)]
        assert determinant(rows) == r**4*(r-1)**7*(r+1)**3*sextic(r)


def check_peak():
    step = F(1, 10**24)
    r = F('0.847764344791917356998259')
    t = F('1.169067767371525982175430')
    R, T = r+step, t+22*step
    assert sextic(r) < 0 < sextic(R)
    # The t stationarity function increases in r, decreases in t.
    s, S = bracket(1-R*R)[0], bracket(1-r*r)[1]
    a, A = bracket(r*r+t*t)[0], bracket(R*R+T*T)[1]
    assert r-S*t-(1-r*r)*t/a > 0
    assert R-s*T-(1-R*R)*T/A < 0
    low = (s+r*t-A) / (bracket(1+T*T)[1]*(1-r)**2)
    high = (S+R*T-a) / (bracket(1+t*t)[0]*(1-R)**2)
    assert F('2.16996062906626') < low < high < F('2.16996062906627')
    print('Limiting peak is strictly between 2.16996062906626 and 2.16996062906627.')


def check_comparison():
    r, y = F(8, 15), F(3, 7)
    assert bracket((1-r*r)/(1-y*y))[1]*y + (1-r*r)*y/r < 1
    assert r*r*y*y/(1-y*y) > F(1, 16)
    assert (bracket(17)[1]-1)**2 / 16 < F(5, 8)
    # Positivity and identity for the auxiliary polynomial H.
    coeff = [-3, -6, 46, -62, -129, 200, 224]
    for i in range(7):
        assert sum(coeff[j]*comb(j, i)*r**(j-i) for j in range(i, 7)) > 0
    # Clear (r+2)^4 on each side. Both degrees are at most eight.
    for r in range(9):
        Y = F(4*r-1, 2+r)
        h = 1-r*r
        value = h*r*r*Y*Y - (r-h*Y)**2*(1-Y*Y)
        poly = sum(c*r**i for i, c in enumerate(coeff))
        assert (r+2)**4*value == (1-r)**2*poly
    assert F(15, 7) < F('2.16996062906626')


def main():
    for m in range(1, 8):
        check_signs(m)
    for n in range(3, 12, 2):
        assert candidate(n) < F('1.972')
    assert witness(13, 45, 51, 68) > F('2.00019')
    assert witness(15, 25, 28, 28) > F('2.00222')
    print('At p = 2/25, five qubits stay below 2 and six qubits exceed 2.')
    check_elimination()
    check_peak()
    check_comparison()


if __name__ == '__main__':
    main()
