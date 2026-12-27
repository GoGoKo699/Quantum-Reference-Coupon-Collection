# When to spend the whole budget on signals

A reference helps a missing label stand out. Buying it also leaves fewer copies of the signal. When many labels are missing, simply recording the present ones can win this tradeoff.

## The transition

Use the [matched model](model.md). Of $n$ labels, $m=\lfloor n^s\rfloor$ are missing, with fixed $0\lt s\lt1$. Both sources share each unknown label phase. The receiver chooses a split into $T$ signals and $R$ full-support references before acquisition. Each copy costs one. It must identify **all** missing labels. Let $P_n(N)$ be the best worst-case probability over splits $T+R=N$ and joint measurements.

Put $c=\min(4s,1)$. For fixed real $z$, take $N=n(c\ln n+z+o(1))$. Then

```math
\lim P_n(N)=
\begin{cases}
G(z/4) & s\lt 1/4,\\
\max\{G(z/4),G(z)\} & s=1/4,\\
G(z) & s\gt 1/4,
\end{cases}
\qquad G(x)=\exp(-e^{-x}).
```

Equal budgets up to rounding attain the first curve. Signal-only sampling attains the second. At the boundary, use equal budgets for negative $z$ and only signals for positive $z$. Both work at zero. Monotonicity and the tails of $G$ give a sharp leading threshold at $c n\ln n$.

For $s=1/5$, buying references reduces the leading total cost by 20% relative to signal-only sampling. At $s=1/4$ and $z=-1$ the two limiting successes are about 0.277 and 0.066. At $z=1$ they are 0.459 and 0.692. The [fixed-number law](linear-budget.md) alone cannot justify extrapolation. Here the number of simultaneous detections required grows.

## A receiver that can use a single count

Suppose $s\le1/4$ and split equally. Use the [two-phase experiment](mismatch-thresholds.md#why-coherent-modes-are-allowed) with exactly matched label phases. Draw independent Poisson copy counts of means $T-n^{4/5}$ and $R-n^{4/5}$. On exceeding either budget give an arbitrary allowed answer, at probability cost $o(1)$ by Chebyshev. Symmetric-mode isometries pull the measurement in each number sector back to a joint measurement on the supplied copies. The two latent global angles are independent.

Let $a,b$ be these means divided respectively by $n-m,n$. Write $C=a+b$, $u=ab/C$. Tap fraction $f=(\ln n)^{-2}$ from both sources for the [two quadrature measurements](mismatch-thresholds.md#a-receiver-that-estimates-its-own-relative-phase). The complex pilot signal has magnitude $f(n-m)\sqrt{ab}$ and total variance of order $nfC$. Thus the circular error in the estimated relative angle is $\Delta=O_{\mathrm P}((nfC)^{-1/2})$ uniformly in the unknown profiles.

Count both outputs of the calibrated interference measurement. Call the nominally cancelling output dark and the other bright. Conditional on the angles and pilot, counts are independent over labels and outputs. A present label has dark mean

```math
w=(1-f)u|e^{i\Delta}-1|^2=O_{\mathrm P}(1/(nf))
```

and bright mean $C'-w$, where $C'=(1-f)C$. A missing label has respective means

```math
u'=(1-f)u=s\ln n+z/4+o(1),
\qquad v'=(1-f)b^2/C\sim C'/4.
```

These follow by rotating the two amplitudes into the dark and bright directions. Rounding, the Poisson margins and replacing $n-m$ by $n$ change each mean by $o(1)$ because $n^{s-1}\ln n\to0$. The tap also costs $o(1)$ per label.

**Decision.** Mark a label if it has at least two dark counts, or one dark count with total count at most $3C'/5$. If exactly $m$ labels are marked, return them. Otherwise return any fixed set of the required size.

* For present labels the probability of any double dark count is bounded conditionally by $\min(1,nw^2/2)=o_{\mathrm P}(1)$. For a single count also require an unusually low bright count. With probability tending to one, $w\le C'/10$. On this event a Poisson lower tail gives a conditional union bound $nw\exp(-\kappa C')$ for some constant $\kappa\gt0$. This tends to zero in probability since $nw=O_{\mathrm P}((\ln n)^2)$. Truncating the bounds at one gives vanishing unconditional error.
* For a missing label with exactly one dark count, the bright count exceeds the allowed cutoff with probability at most $\exp(-\kappa' C')$ for some $\kappa'\gt0$, by the Poisson upper tail. The total rejection cost is at most $m u'e^{-u'}\exp(-\kappa' C')=o(1)$.

It remains to see every missing label at least once in the dark port. This has probability $(1-e^{-u'})^m\to G(z/4)$, independent of the pilot. Simply requiring two dark counts would instead miss a diverging expected number of labels. The procedure counts copies. Storage and implementation carry [separate costs](resources.md).

## Why other splits cannot beat the two curves

Take a subsequence on which the split fractions converge. For an upper bound increase both Poisson means by $n^{4/5}$ above the fixed budgets and grant the global angles. Measuring the two totals and discarding any surplus simulates the original problem up to a vanishing shortage probability, even for zero initial budget on one side. Average the common label phases independently and uniformly. Minimax success cannot exceed the average optimum for any chosen prior on the missing set.

Use $a,b,C,u$ as above with the increased means. Write $A,B,U$ for the limits of $a,b,u$ divided by $\ln n$, respectively. Then

```math
C=c\ln n+z+o(1),\qquad
A+B=c,\qquad U=AB/c,\qquad u\le C/4.
```

The state factors over labels conditional on the missing set. Averaging each label phase makes its total count $\ell$ classical. The present and missing laws are respectively Poisson with means $C$ and $b$. In that count block the present direction is the symmetric power of $(\sqrt a,\sqrt b)/\sqrt C$ and the missing direction is all reference. Their squared overlap is $w_0^\ell$, where $w_0=b/C$. The likelihood ratio of missing to present at that count is $e^a w_0^\ell$.

### Excluding intermediate splits

Suppose $A\lt1$ and $U\lt s$. Choose $t$ with $U\lt t\lt\min(s,1-A)$. This is possible since $U\lt B\le1-A$ when $B\gt0$, and $U=0$ when $B=0$. Fix all but $h=\lfloor n^t\rfloor$ missing positions and disclose the fixed ones. In the remaining $n'=n-m+h$ positions use a uniform unknown $h$-subset.

Compare with independent missing indicators of probability $\pi=h/n'$ on these positions, keeping the same $a,b$ even at other subset sizes. Conditioning this auxiliary ensemble on size $h$ gives precisely the desired prior and states. Since $\pi e^a\to0$, the weighted missing probability $x$ at any count is at most the corresponding weighted present probability $y$. Diagonalizing the difference of the two weighted rank-one states gives minimum error in this block

```math
\frac{x+y-\sqrt{(x+y)^2-4xy w_0^\ell}}2
\ \ge\ \frac{x}{2}w_0^\ell .
```

Summing gives single-label error at least $\pi e^{-u}/2$ by the Poisson generating function. For the independent prior the optimal probability of guessing the entire binary word is the product of the single-label optima. Indeed, tensor the positive dual majorants of the two weighted states from the [minimum-error program](linear-budget.md#exact-finite-reduction) within each count record, then sum the independent count weights. Positivity preserves the order under tensor products, and separate optimal tests attain the bound.

Success is at most $\exp(-h e^{-u}/2)$, smaller than any inverse power. Conditioning costs only the reciprocal of a binomial point probability of order $h^{-1/2}$ by Stirling's formula. Even the restricted problem has vanishing success.

Thus positive limiting success requires either $A=1$ or $U\ge s$. The first implies $c=1$ and $B=0$. The second forces $c=4s$ and $A=B=c/2$. Both are possible only at $s=1/4$.

### The signal-dominated split

If $A=1$, return to the original fixed budgets. Use the [unseen-label bound](histogram-converse.md#reveal-the-observed-memberships) with the uniform prior on all missing sets. The unseen missing count has mean $m(1-1/n)^R=n^{s-o(1)}$ and variance at most that mean. It diverges in probability. For the unseen present count the factorial moment of any fixed order $j$ is

```math
(n-m)_j(1-j/n)^R(1-j/(n-m))^T\ \longrightarrow\ e^{-jz},
```

where the subscript denotes a falling factorial. The count converges to a Poisson variable with mean $e^{-z}$. With at least one unseen present label the conditional completion probability is at most one divided by one plus the unseen missing count. Hence the upper limit is $G(z)$. A basis measurement with $T=N$ sees all present labels with this limiting probability.

### The balanced split

Let $A=B=2s$ and $s\le1/4$. Keep the enlarged Poisson experiment with a uniform missing set. Reveal every total count and group labels by that count. In the band

```math
(s-\epsilon)\ln n\le\ell\le(s+\epsilon)\ln n
```

reveal the number of missing labels in each group. Outside it reveal every membership. In a group of size $L$ with $h$ missing, the posterior is uniform over $D=\binom Lh$ choices. The groups are conditionally independent since the revealed numbers of missing labels already fix their sum.

For sufficiently small fixed $\epsilon\gt0$, all retained groups have many more than $m$ members with probability tending to one. Indeed the expected present population at $\ell$ near $s\ln n$ has central exponent

```math
\frac{\ln\big((n-m)e^{-C} C^\ell/\ell!\big)}{\ln n}
\ \longrightarrow\ 1-(3-\ln 4)s\ \gt\ s
\quad\text{when }\ell/\ln n\to s .
```

By Stirling and continuity the exponent exceeds $s$ by a fixed margin throughout a sufficiently narrow band. Conditional on the missing set, binomial concentration and a union bound over $O(\ln n)$ groups suffice.

In each group use the present ket as the first basis vector and the perpendicular part of the missing ket, normalized, as the second. The component with $h$ second vectors has squared norm $(1-w_0^\ell)^h$. All other components lie in the common span of basis words with fewer than $h$ second vectors. Its dimension divided by $D$ is at most

```math
\frac{1}{D}\sum_{j=0}^{h-1}\binom Lj
\le \frac{h}{L-2h+1}
```

for $L\ge2h$, by a geometric sum. Across groups, the dimension below the joint top component divided by the total number of hypotheses is at most the product of one plus these ratios minus one. This is $o(1)$ on the concentration event because $h\le m$ and every $L/m$ grows polynomially.

For any joint measurement the mean correct score of the lower components alone is at most that dimension fraction. Each subnormalized outer product is bounded by the projector onto the common lower span and the effects sum to identity. Apply the square root of each correct effect to its hypothesis vector and take the direct sum with square-root prior weights. The triangle inequality bounds the square root of success by the top component norm plus $o(1)$. This accounts for coherence between the components.

Before the extra information is revealed, missing-label totals are independent Poisson variables of mean $b$. Averaging the product of the top weights gives

```math
\left(1-e^{-u}\Pr\{\mathrm{Pois}(b^2/C)\text{ lies in the band}\}\right)^m.
```

Indeed, weighting the missing count law by $w_0^\ell$ changes its mean to $b^2/C$ and its total mass to $e^{-u}$. The new mean is asymptotic to $s\ln n$, so the band probability tends to one. Since $u\le C/4$, the upper limit is $G(z/4)$ even if the split approaches balance slowly. The two possible subsequential bounds and their attaining receivers prove the claim.

[Scientific account](README.md) · [Finite checks](../verification/README.md) · [Prior work](../references/RELATED_WORK.md)
