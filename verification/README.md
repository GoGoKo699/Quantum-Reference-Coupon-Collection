# Finite verification

From the repository root, run the following with Python 3.9 or newer.

```sh
python3 verification/check_coupon.py
python3 verification/check_mismatch_copy_law.py
python3 verification/check_thresholds.py
python3 verification/check_growing.py
```

All four scripts use the Python standard library. The original coupon script enumerates finite computational words and evaluates real probabilities with exact rational arithmetic. The phase tests use fourth roots of unity, for which real and imaginary parts are exact integers. A failed check raises `AssertionError`.

| Check | Finite coverage | Identity checked |
|---|---|---|
| Pair receiver | All proper nonempty supports for 2–6 labels and three common phase profiles | Outcome probabilities, normalization and minus-edge incidences |
| Histogram Gram | All proper nonempty supports for 2–5 labels, up to four total copies and every split between the two sources | Phase factors depend only on the histogram. Exact word overlaps match the closed-form Gram entries. Supports with the same observed membership have identical word vectors. The class size gives the uniform-posterior completion probability. |
| Block receiver | 2–4 labels and up to four signals per reference | The cyclic-shift average coincides with the full symmetric projection on the promised input in each supported histogram. A histogram with a missing label is rejected with probability $`b/(b+1)`$. All-present histograms are accepted. |
| Block decoder | 2–4 labels, up to two references, up to two signals per block and up to two raw signals | The decoder achieves the oracle completion probability on the good event. The exact bad-event mass is bounded by the analytic union bound. At zero references, decoder and oracle probabilities agree. |

The mismatch script applies antisymmetric basis vectors directly for 494 small supports, minimizes 65 uniform-arc quadratic forms with 220-digit decimal arithmetic, and checks the finite paired receiver error allocations at representative budgets. The moment minimizer checks the dependence on width and degree independently of the proof's choice of interpolation nodes.

The occupancy limits and the general bounds follow from the analytic proofs. The finite checks exercise their combinatorial and measurement identities in small cases.

The [count threshold check](check_thresholds.py) enumerates binary occupations through eight particles using rational arithmetic. It then orthonormalizes symmetric powers of phase-shifted present kets at width 0.003 for three rate splits and thresholds two through four. The missing ket's weight outside their span, mixed over total counts 0 through 39, agrees with the [limiting tail](../science/mismatch-thresholds.md) to within $`10^{-5}`$ in these examples. The positive-width comparison is a convergence check. It does not test a finite-size minimax formula.

The [growing-set checks](check_growing.py) enumerate 551 subset vectors, verify the lower-sector dimension bound, evaluate three weighted binary tests by diagonalizing their two-state differences and check both purchase curves. Using amplitude in place of squared overlap fails the silence test. A separate finite Poisson example distinguishes guarded single counts from an unconditional two-count threshold. These checks support the [asymptotic proof](../science/growing-support.md).
