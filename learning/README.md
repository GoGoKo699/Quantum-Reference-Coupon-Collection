# Learning route

Suppose the labels are 1, 2, 3, and 4. One source gives a uniform quantum superposition over the present labels. A second source gives a uniform superposition over all four. In the starting example the sources use the same unknown phase for each label. The last two milestones quantify how much mismatch the receiver can tolerate as the number of labels grows. The task is to identify which labels are missing from the first source, while counting every copy taken from either source.

Start with the [worked pair and block](BRS_BRIDGE.md#one-missing-label-two-ways-to-compare). Then follow the [30-milestone map](MILESTONES.md), which builds from the source model to the optimal copy tradeoffs. The [Bartlett–Rudolph–Spekkens bridge](BRS_BRIDGE.md) connects the review's treatment of incomplete phase references to the histogram and comparison measurements used here.

The [scientific account](../science/README.md) gives exact assumptions, bounds, and proofs. The [bounded-mismatch decoder and converse](../science/mismatch-copy-law.md) build on the same pair measurement and histogram sectors. The [verification route](../verification/README.md) provides small checks of the measurement and inference formulas.

For the final two milestones, work through [two independent phase averages](BRS_BRIDGE.md#why-the-two-sources-need-two-random-phases). Compare the matched success with the [two-count example](../science/mismatch-thresholds.md) at the same copy rates.

Finish by [varying the number of missing labels](BRS_BRIDGE.md#when-the-number-missing-grows). Keep the phases matched. Identify which output can distinguish a single genuine detection from a calibration error, then compare the purchase rules on both sides of the transition.
