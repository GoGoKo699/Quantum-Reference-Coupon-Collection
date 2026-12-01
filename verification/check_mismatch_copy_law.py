#!/usr/bin/env python3
"""Finite checks for the paired receiver and the quantitative mismatch converse."""

from cmath import exp as complex_exp
from decimal import Decimal, localcontext
from itertools import combinations
from math import ceil, cos, e, exp, log, pi, sqrt


def check_pair_incidences():
    """Calculate each antisymmetric edge by applying the basis vector directly."""
    cases = 0
    width = 0.23
    for size in range(2, 9):
        reference = [
            complex_exp(1j * (label + 0.2) ** 2 / 5) / sqrt(size)
            for label in range(size)
        ]
        mismatch = [width * cos(3 * label + 0.7) for label in range(size)]
        for count in range(1, size):
            for present_labels in combinations(range(size), count):
                present = set(present_labels)
                signal = [
                    sqrt(size / count) * reference[label] * complex_exp(1j * mismatch[label])
                    if label in present else 0.0
                    for label in range(size)
                ]
                incidences = [0.0] * size
                for left, right in combinations(range(size), 2):
                    amplitude = (
                        signal[left] * reference[right] - signal[right] * reference[left]
                    ) / sqrt(2)
                    edge = abs(amplitude) ** 2
                    incidences[left] += edge
                    incidences[right] += edge
                    if left in present and right in present:
                        predicted = (1 - cos(mismatch[left] - mismatch[right])) / (size * count)
                    elif left in present or right in present:
                        predicted = 1 / (2 * size * count)
                    else:
                        predicted = 0.0
                    assert abs(edge - predicted) < 2e-15
                for label, incidence in enumerate(incidences):
                    if label in present:
                        upper = ((size - count) / (2 * count) + 2 * width**2) / size
                        assert incidence <= upper + 2e-15
                    else:
                        assert abs(incidence - 1 / (2 * size)) < 2e-15
                cases += 1
    return cases


def sinc(value):
    """High-precision sinc for the uniform-angle moment matrix."""
    term = total = Decimal(1)
    index = 1
    while True:
        term *= -(value * value) / ((2 * index) * (2 * index + 1))
        updated = total + term
        if updated == total:
            return total
        total = updated
        index += 1


def minimum_arc_mass(width, degree):
    """Minimize a*Ha over polynomial coefficients with a[0] fixed to one."""
    moments = [sinc(width * index) for index in range(degree + 1)]
    matrix = [
        [moments[abs(row - col)] for col in range(degree + 1)]
        + [Decimal(int(row == 0))]
        for row in range(degree + 1)
    ]
    for col in range(degree + 1):
        pivot = max(range(col, degree + 1), key=lambda row: abs(matrix[row][col]))
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        denominator = matrix[col][col]
        assert denominator
        matrix[col] = [entry / denominator for entry in matrix[col]]
        for row in range(degree + 1):
            if row != col:
                coefficient = matrix[row][col]
                matrix[row] = [
                    entry - coefficient * pivot_entry
                    for entry, pivot_entry in zip(matrix[row], matrix[col])
                ]
    # The first solution entry is (H^{-1})_{00}.
    return Decimal(1) / matrix[0][-1]


def check_arc_mass():
    cases = 0
    with localcontext() as context:
        context.prec = 220
        for width_text in ("0.25", "0.05", "0.005", "0.00002", "0.000001"):
            width = Decimal(width_text)
            for degree in range(13):
                # 35 > 4*pi*e makes this a conservative version of the analytic bound.
                bound = (width / 35) ** (2 * degree)
                minimum = minimum_arc_mass(width, degree)
                assert bound <= minimum <= 1
                cases += 1
    return cases


def check_decoder_budgets():
    cases = 0
    target = 0.05
    for missing in (1, 3, 7):
        constant = ceil(max(8, 16 * log(2 * missing / target)))
        for size in (10**4, 10**6, 10**9, 10**12, 10**18):
            for width in (0.0, 1e-3, 1e-5, size**(-0.15), 1 / log(size)):
                bound = missing / (2 * (size - missing)) + 2 * width**2
                factor = e * (constant + 1) * bound
                if factor > 0.5:
                    continue
                degree = ceil(log(2 * size / target) / log(1 / factor))
                false_inclusions = size * factor**degree
                missed_labels = missing * exp(-constant * degree / 16)
                assert false_inclusions <= target / 2 + 1e-14
                assert missed_labels <= target / 2 + 1e-14
                cases += 1
    return cases


def main():
    assert 4 * pi * e < 35
    print(f"Pair amplitudes and degree bounds: {check_pair_incidences()} supports")
    print(f"Uniform-arc moment minimizers: {check_arc_mass()} cases")
    print(f"Finite receiver error allocations: {check_decoder_budgets()} budgets")


if __name__ == "__main__":
    main()
