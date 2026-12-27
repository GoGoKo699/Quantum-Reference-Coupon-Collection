# Quantum Reference Coupon Collection

**How many quantum reference copies does it take to identify missing labels when the label phases are unknown?**

The signal is a uniform quantum superposition over an unknown support. A second source supplies full-support reference copies. In the matched model both sources use the same unknown phase at each label. In the bounded-mismatch model the signal's phase can differ by at most a known width $\eta$ at each label. The receiver pays separately for copies from each source and returns all missing labels.

**When should you stop buying references?** For $m=\lfloor n^s\rfloor$ missing labels with fixed $0\lt s\lt1$, exactly matched phases and equally priced copies, the [sharp threshold for recovering the entire set](science/growing-support.md) is

```math
T+R\sim \min(4s,1)\,n\ln n.
```

Below $s=1/4$, split the budget equally. Estimate the relative phase with a small fraction of each source and use the bright output to screen single counts in the dark output. Above $1/4$, measuring only signals in the label basis achieves the optimal threshold and transition curve. At equality the best split changes within the transition window.

A two-register measurement turns each antisymmetric outcome into an edge joining a missing and a present label. For one missing label, two distinct edges identify it by their intersection. At fixed error this takes $O(n)$ copies from each source. With no reference, even an unrestricted collective measurement on the signals has classical coupon-collection performance and needs $\Theta(n\log n)$ signals for a fixed number of missing labels.

With exactly matched phases, the minimax success law at linear budgets is

```math
P^*_{n,m}(T,R)\ \longrightarrow\
  \left(1-\exp\!\left[-\frac{\alpha\beta}{\alpha+\beta}\right]\right)^m,
\qquad
\frac{T}{n}\to\alpha>0,\quad
\frac{R}{n}\to\beta>0 ,
```

for fixed $m$, the number of missing labels. A histogram followed by a conditional square-root measurement attains the limit. With equal per-copy costs, balancing the two sources maximizes the limiting success at a fixed total budget. If $n\ll T\ll n\log n$ instead, a symmetry-block receiver attains the sharper reference-only limit $(1-e^{-\beta})^m$.

These exact limits use the shared phase vector. With an unknown phase difference bounded by $\eta$ at each label, the [optimal total copy budget](science/mismatch-copy-law.md) at fixed missing-set size and fixed error is

```math
\Theta\!\left(n\max\left\{1,\frac{\log n}{1+\log(1/\eta_*)}\right\}\right),
\qquad \eta_*=\min\{\eta,1/4\}.
```

The fraction is zero at exact matching. An inverse-polynomial width preserves linear cost, a width of $1/\log n$ gives order $n\log n/\log\log n$, and any fixed positive width gives the classical $n\log n$ order. A paired degree receiver achieves the bound at small widths and the converse allows arbitrary collective measurements. State preparation and receiver hardware have their own costs.

## How many detections identify a missing label?

For linear budgets let $`u=\alpha\beta/(\alpha+\beta)`$. With a fixed count threshold $`h\ge1`$, the [exact mismatch law](science/mismatch-thresholds.md) is

```math
n\eta^{2(h-1)}\to\infty,\quad n\eta^{2h}\to0
\quad\Longrightarrow\quad
P^*\to\Pr\{\mathrm{Pois}(u)\ge h\}^m .
```

At $`h=1`$ the first condition is automatic. The receiver draws smaller random copy counts, uses part of those copies to estimate a relative phase, and interferes the two sources label by label. It keeps labels with at least $`h`$ counts at the output where a present signal would cancel a matched reference. This collective measurement uses only the supplied copies.

At width $`n^{-1/3}`$, one count is ambiguous and two suffice. With one missing label and $`u=1`$, optimal success falls from about 63% under exact matching to 26%. Balancing the two sources still maximizes success at fixed total copy rate. The exact limits in the transition windows remain open.

## Run a receiver

1. **Pair receiver.** Take one fresh signal and one reference in the same label basis. Reversibly sort their labels into a consistent order while keeping one bit for the original order. Uncompute the comparison scratch, apply a Hadamard to the order bit for distinct labels, and read the sorted pair and sign. On a minus result, record an edge between the two labels. With one missing label and at least three labels in the alphabet, report the common endpoint of two distinct edges. With several missing labels and at least twice as many present labels, count both endpoints of every minus result, including repetitions, and apply the [degree thresholds](science/paired-receiver.md#more-than-one-missing-label). Each shot uses one copy from each source and two quantum label registers.
2. **Paired receiver with phase mismatch.** Run the same pair circuit and count each label's minus incidences, including repeats. Use the known mismatch width and target error to set the [degree and copy thresholds](science/mismatch-copy-law.md#paired-receiver-with-a-degree-threshold). Return the labels at or above the threshold, using the stated fallback if the result has the wrong size. At larger widths the procedure can switch to signal-only basis sampling.
3. **Block receiver.** Reserve some signals for basis samples. Arrange each remaining block as `b` signals and one reference. Prepare a uniform control over the `b + 1` cyclic shifts, apply the controlled shift, undo the control preparation and test whether the control reads zero. Then measure the block labels and retain only their histogram. Measure any leftover signals in the label basis. In each rejected histogram, cross off labels seen in the reserved sample. A singleton remainder marks a missing label. Use the [completion rule](science/block-receiver.md#recover-observed-memberships-then-complete) to return exactly `m` labels. Each block uses one reference, `b` signals and `b + 1` quantum label registers, plus the control and work registers.
4. **Collective linear-budget receiver.** Hold all signal and reference registers and measure only their total histogram, preserving coherence among orderings of the same counts. Condition on the histogram, construct the specified Gram matrix for the missing-set hypotheses and perform the [square-root measurement](science/linear-budget.md#exact-finite-reduction) to read out the guess. This attains the linear-budget limiting success above. The construction specifies the collective measurement; its gate and compilation costs are separate from the copy law.

5. **Collective receiver with bounded mismatch.** Use the [pilot and difference-port count rule](science/mismatch-thresholds.md#a-receiver-that-estimates-its-own-relative-phase) for the width range above. The pilot uses a vanishing share of both inputs.

6. **Growing missing sets.** For exactly matched phases, choose the split by the [two transition curves](science/growing-support.md#the-transition). With balanced budgets, keep double dark counts and check single dark counts against the total brightness at the same label.

The matched linear-budget receiver uses sources with shared unknown label phases. The robust paired receiver uses only the specified mismatch bound. Charge the signal and reference copies separately, including the reserved signals. See the [implementation resource account](science/resources.md) for receiver work and storage.

| Question | Scientific account |
| --- | --- |
| What do the two sources supply? | [Source model and recovery criterion](science/model.md) |
| How does an edge locate a missing label? | [Paired receiver](science/paired-receiver.md) |
| Why do unseen labels constrain all collective receivers? | [Histogram converse](science/histogram-converse.md) |
| When can extra signals reduce the reference cost? | [Symmetry-block receiver](science/block-receiver.md) |
| What is the optimal split at linear budgets? | [Finite Gram formulation and exact limiting law](science/linear-budget.md) |
| How does success change between thresholds? | [Exact Poisson-tail limits](science/mismatch-thresholds.md) |
| What does source phase mismatch cost? | [Optimal total copy law](science/mismatch-copy-law.md) and [matched-limit and block guarantees](science/phase-mismatch.md) |
| Which physical and computational costs are counted? | [Resource accounting](science/resources.md) and [related work](references/RELATED_WORK.md) |

The [learning route](learning/README.md) connects Bartlett, Rudolph and Spekkens's review of reference frames to a four-label example, then proceeds through the receiver and converse in [30 milestones](learning/MILESTONES.md).

Run `python3 verification/check_coupon.py`, `python3 verification/check_mismatch_copy_law.py`, `python3 verification/check_thresholds.py` and `python3 verification/check_growing.py` from the repository root. See the [finite verification guide](verification/README.md) for coverage.

## Purpose and contact

This repository records the science and supports self-directed learning. For discussion or potential collaboration, contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
