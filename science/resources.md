# Copies, gates, storage and interpretation

The unknown support is physically encoded in a supplied state. A reference copy has full support, with the same phase profile in the matched model and a labelwise mismatch bound in the robust model. We count its cost as one emitted $n$-dimensional state, just as for a signal copy. The number of reference copies does not depend on a particular state-loading circuit. A laboratory assessment must separately account for how the source establishes common phases and prepares and transfers each copy.

| Receiver | Quantum data stored at once | Work after copies arrive |
| --- | --- | --- |
| Basis sampling | One $\lceil\log_2 n\rceil$-qubit label register | A basis measurement, classical label accounting and completion. |
| Paired | Two label registers | A reversible comparison, controlled swaps and an orientation Hadamard for each pair, with $O(\log n)$ basic quantum gates and work bits per pair. |
| Block | $b+1$ label registers | A controlled cyclic rotation, its preparation and unpreparation, then basis measurements and classical filtering. |
| Fully collective | $T+R$ label registers in a direct implementation | A total histogram measurement, then the conditional Gram-based POVM. No efficient compile-time or gate-count bound is established for this POVM. |

A block rotation by a control value can be implemented by applying binary powers of a register shift. Each fixed shift permutes $b+1$ registers and decomposes into at most $b$ swaps. With binary controls this gives $O(b\log(b+1)\log n)$ controlled bit swaps per block. An ideal uniform control over $b+1$ options can be prepared by a tree of controlled rotations with $O(b)$ rotations before elementary decomposition. This count separates finite-precision compilation from exact ideal probabilities.

Classical processing need not materialize an $n$ by $n$ table. The pair receiver tracks endpoint counts. The block receiver indexes the reserved labels and filters observed histograms. Outputting the missing list costs reporting $m$ labels. Outputting the entire present set adds the cost of listing $n-m$ labels.

The exact collective law optimizes **copies**. With equal copy prices and both counts linear, the [limiting law](linear-budget.md) is largest at balanced budgets. The paired receiver uses less coherent memory and achieves the same linear scaling at fixed error for fixed $m$. Its explicit finite probability bounds remain useful without implementing the collective POVM.

One measurement in the computational basis per specimen yields the same classical baseline with or without reference specimens, because reference label outcomes are uniform and independent of the hidden support. The established gap concerns useful relational coherence in the specified copy interface. Preparation, communication, memory, and latency can change an implementation comparison. The [mismatch copy law](mismatch-copy-law.md) optimizes the total $T+R$ at fixed error and missing-set size. Its small-width upper bound spends one specimen of each kind per comparison and uses the same two-register hardware. Acquiring and keeping the stated phase accuracy is a separate source cost. The [block mismatch guarantees](phase-mismatch.md) also account for signal copies reserved for validation.

## Collective counting with bounded mismatch

The [threshold receiver](mismatch-thresholds.md) can retain all $`T+R`$ registers. Independent random thinning discards surplus copies. The two pilot settings together use a fraction $`n^{-1/4}`$ of the retained intensity from each source. Their outputs set one common relative rotation for the remaining modes. The conceptual mode implementation uses two input modes per label, additional vacuum ports and number-resolving measurements. Each reported set comes from one trial, including pilot errors and defaults. Pulling this measurement back to the fixed-size copy spaces establishes a POVM without assuming supplied coherent beams, a known global phase or free pilot copies. The cost of compiling it on digital hardware remains separate.

## Counting both sources at the transition

The [growing-set receiver](growing-support.md) uses a predetermined purchase of signals and references. Both the calibration tap and any unused copies count. Implementing the symmetric tensor isometries and the measurements within each pair of total-number sectors may require joint coherent storage of the whole block. The all-signal alternative uses one label register at a time and a classical list of observed labels. The crossover compares copies at equal price. It gives no bound on the ratio of gate counts or laboratory time.
