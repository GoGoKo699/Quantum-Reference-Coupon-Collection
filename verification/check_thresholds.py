"""Finite checks for the count threshold, using only the standard library."""
from cmath import exp as cexp
from fractions import Fraction as F
from math import comb, exp, factorial, isclose, sqrt


def present_span(ell, h, width, p):
    """Orthonormalize the actual symmetric-power columns, with two passes."""
    basis = []
    for k in range(min(h, ell + 1)):
        angle = width * (2*k/(h-1) - 1)
        v = [sqrt(comb(ell, j)*p**j*(1-p)**(ell-j))*cexp(1j*j*angle)
             for j in range(ell+1)]
        for _ in range(2):
            for b in basis:
                z = sum(t.conjugate()*s for t, s in zip(b, v))
                v = [s-z*t for s, t in zip(v, b)]
        norm = sqrt(sum(abs(x)**2 for x in v))
        assert norm > 1e-12
        basis.append([x/norm for x in v])
    return 1 - sum(abs(b[0])**2 for b in basis)


def binomial_tail(ell, h, p):
    return sum(comb(ell, j)*p**j*(1-p)**(ell-j) for j in range(h, ell+1))


def check():
    # Count every way of choosing h or more dark particles from ell.
    for ell in range(9):
        for h in range(1, 5):
            p = F(1, 3)
            weight = sum(p**bits.count("1") * (1-p)**bits.count("0")
                         for bits in (format(i, "0%db" % ell) if ell else ""
                                      for i in range(2**ell))
                         if bits.count("1") >= h)
            assert weight == binomial_tail(ell, h, p)
    for a, b in [(1.5, 3), (2, 2), (3, 1.5)]:
        p = a/(a+b)
        for h in range(2, 5):
            mean = p*b
            tail = 1 - exp(-mean)*sum(mean**k/factorial(k) for k in range(h))
            probabilities = [exp(-b)*b**l/factorial(l) for l in range(40)]
            assert isclose(sum(probabilities), 1., abs_tol=1e-14, rel_tol=0)
            mixed = sum(w*binomial_tail(l, h, p) for l, w in enumerate(probabilities))
            raw = sum(w*present_span(l, h, .003, p) for l, w in enumerate(probabilities))
            assert abs(mixed-tail) < 1e-13
            assert abs(raw-tail) < 1e-5
            print(f"a={a} b={b} h={h}   finite span={raw:.9f}   tail={tail:.9f}")
    print("Passed label occupation and present-span checks.")


if __name__ == "__main__":
    check()
