"""Finite checks of the growing-set proof. Run with Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, exp, factorial, log1p, sqrt


def sectors():
    # Decompose each missing ket into present and perpendicular coordinates.
    # Choose an exact 3-4-5 rotation, so no numerical diagonalization is needed.
    cases = 0
    for size in range(2, 10):
        for h in range(1, size // 2 + 1):
            choices = list(combinations(range(size), h))
            low = set()
            for subset in choices:
                squared = {}
                for j in range(h + 1):
                    for word in combinations(subset, j):
                        squared[word] = (F(3, 5)**(h-j)*F(4, 5)**j)**2
                        if j < h:
                            low.add(word)
                assert sum(squared.values()) == 1
                assert squared[subset] == (1-F(9, 25))**h
                cases += 1
            assert len(low) == sum(comb(size, i) for i in range(h))
            assert F(len(low), len(choices)) <= F(h, size-2*h+1)
    return cases


def local_test():
    # Keep the binary decision and the silent-label tilt independent.
    for a, b in [(2, 2), (3, 1), (1, 4)]:
        C, u, prior = a+b, a*b/(a+b), 0.001
        err = mass = first = 0.
        for l in range(60):
            x = prior*exp(-b)*b**l/factorial(l)
            y = (1-prior)*exp(-C)*C**l/factorial(l)
            ov = (b/C)**l
            assert x <= y
            # Signed 2 by 2 difference with present ket along coordinate zero.
            d0, d1 = x*ov-y, x*(1-ov)
            od = x*sqrt(ov*(1-ov))
            gap = sqrt((d0-d1)**2+4*od**2)
            err += (x+y-gap)/2
            mass += x*ov/prior
            first += l*x*ov/prior
        assert abs(mass-exp(-u)) < 1e-13
        assert abs(first/mass-b*b/C) < 1e-12
        assert err >= prior*exp(-u)/2
        # Using amplitude in place of squared overlap gives a wrong silence law.
        assert abs(mass-exp(b*(sqrt(b/C)-1))) > 0.01


def receiver():
    # Direct probability for an exactly-one count plus an independent bright count.
    for mean in [5, 10, 20, 40]:
        cutoff = int(4*mean*0.6)
        keep_single = sum(exp(-mean)*mean**k/factorial(k) for k in range(cutoff))
        m = round(exp(mean))
        miss_guard = exp(-mean)*(1+mean*(1-keep_single))
        miss_double = exp(-mean)*(1+mean)
        assert miss_guard < miss_double
    assert abs(exp(m*log1p(-miss_guard))-exp(-1)) < 1e-6
    assert exp(m*log1p(-miss_double)) < 1e-12
    for z in (-1, 1):
        balanced, signals = exp(-exp(-z/4)), exp(-exp(-z))
        assert (balanced > signals) == (z < 0)


if __name__ == "__main__":
    n = sectors()
    local_test()
    receiver()
    print(f"PASS: {n} sector vectors, 3 count laws and the two critical receiver tests.")
