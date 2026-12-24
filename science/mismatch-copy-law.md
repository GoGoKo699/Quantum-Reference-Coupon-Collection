# Optimal copy scaling under phase mismatch

Keep the [two-source model](model.md), but let the signal phases be $\phi_j+\theta_j$ on the present set $S$. The full-support reference has phases $\phi_j$. The unknown mismatches are fixed across all copies and satisfy $|\theta_j|\le\eta$. The receiver knows the bound $\eta$, the alphabet size $n$, and the number $m$ of missing labels. Both sources supply independent pure specimens conditional on their fixed parameters.

## The total copy law

Let $B_\delta(n,m,\eta)$ be the smallest total $T+R$ for which a receiver using $T$ signal and $R$ reference copies returns the whole missing set with worst-case error at most $\delta$. The minimization allows arbitrary collective measurements and any split between the sources. Fix $m\ge1$ and $0\lt\delta\lt1$. Set $`\eta_* = \min\{\eta,1/4\}`$. With natural logarithms,

```math
B_\delta(n,m,\eta)
=\Theta_{m,\delta}\!\left(
    n\max\left\{1,\frac{\log n}{1+\log(1/\eta_*)}\right\}
    \right).
```

At $\eta=0$, interpret the fraction as zero. The constants and the minimum $n$ in the scaling can be chosen uniformly in $\eta$, including when $\eta$ depends on $n$. The bounded-mismatch receiver balances the two copy budgets and holds two label registers at a time. Basis sampling supplies the upper bound for larger widths.

For any fixed positive width the total cost is $\Theta(n\log n)$, the order of the zero-reference benchmark. Width $\eta=1/\log n$ gives $\Theta(n\log n/\log\log n)$, and width $\eta\le n^{-a}$ for fixed $a\gt0$ gives $\Theta(n)$. The law determines total copies up to constants at fixed error. The [matched-phase theorem](linear-budget.md) separately gives the exact limiting success at every fixed positive linear split.

## Paired receiver with a degree threshold

Write $k=n-m$. Measure $L$ independent signal–reference pairs in the [paired basis](paired-receiver.md). For each antisymmetric outcome, increase the degree of both reported labels by one. A missing label has single-pair incidence probability $1/(2n)$, since each of its $k$ edges to a present label has probability $1/(2nk)$. A present label has incidence probability at most

```math
\frac{1}{n}\left(\frac{m}{2k}+2\eta^2\right)=\frac{p}{n}.
```

Indeed, its edges to missing labels each have probability $1/(2nk)$, and a present–present edge joining $i$ and $j$ has probability $(1-\cos(\theta_i-\theta_j))/(nk)$. The bound uses $1-\cos x\le x^2/2$. Incidences of a given label are independent across pairs. Degrees of different labels may be correlated.

Choose an integer $`C\ge\max\{8,16\log(2m/\delta)\}`$ and write $q=e(C+1)p$. When $q\le1/2$, set

```math
h=\left\lceil\frac{\log(2n/\delta)}{\log(1/q)}\right\rceil,
\qquad L=\lceil Cnh\rceil.
```

Return the labels with degree at least $h$, using a fixed $m$-set if the count is wrong. For each present label $i$, having degree at least $h$ requires an incidence in a subset of $`h`$ of the $`L`$ trials. Therefore

```math
\Pr(D_i\ge h)\le {L\choose h}(p/n)^h\le q^h .
```

There are at most $n$ present labels, so the total probability of any false inclusion is at most $\delta/2$. For each missing label the degree is binomial with mean $\mu=L/(2n)\ge Ch/2$. Since $h\le\mu/2$, the lower-tail bound is $\Pr(D_i\lt h)\le e^{-\mu/8}\le e^{-Ch/16}$. A union bound over $m$ labels gives at most $\delta/2$ probability of any missed label.

For all sufficiently small $\eta$ and sufficiently large $n$, $q\le1/2$. Uniformly in this range, $q$ is within fixed positive factors of $\eta^2+1/n$, so $\log(1/q)$ is within fixed factors of $`\min\{1+\log(1/\eta),\log n\}`$. Thus $2L$ has the order in the theorem. For widths above this small constant, the theorem's expression has order $n\log n$. Basis measurements on $\lceil k\log(k/\delta)\rceil$ signal copies see every present label except with probability at most $\delta$. Both receiver budgets count all specimens consumed. The paired implementation uses $O(\log n)$ elementary quantum gates per pair and classical degree counters.

## An arc estimate with a growing degree cutoff

Let $0\lt b\le1/4$ and let $P$ be a complex polynomial of degree at most $K$. For a uniform angle $\Theta$ in $[-b,b]$,

```math
\mathbb E\left|P(e^{i\Theta})\right|^2
\ge
\left(\frac{b}{4\pi e}\right)^{2K}|P(0)|^2 .
```

For $K=0$ this is equality. For $K\ge1$, put $s=b/(K+1)$. Choose one angle $u_j$ in each interval $[-b+2js,-b+(2j+1)s]$, where $j=0,\ldots,K$. Every pair obeys $|u_j-u_l|\ge |j-l|s$. The chord length is at least $2|u_j-u_l|/\pi$. Write $z_j=e^{iu_j}$. Interpolation at zero gives $P(0)=\sum_j w_j P(z_j)$, with

```math
|w_j|
\le d_j :=\frac{(\pi/(2s))^K}{j!(K-j)!},
\qquad
\sum_{j=0}^K d_j
=\frac{(\pi/s)^K}{K!}\le (2\pi e/b)^K .
```

The numerator of each interpolation weight at zero has modulus one. The last bound uses $K!\ge(K/e)^K$ and $(K+1)/K\le2$. Weighted Cauchy–Schwarz bounds $|P(0)|^2$ by $(\sum_j d_j)\sum_j d_j|P(z_j)|^2$. Now average each $u_j$ uniformly over its interval. The intervals are disjoint and each covers a fraction $1/[2(K+1)]$ of the full arc. Hence

```math
|P(0)|^2
\le 2(K+1)(2\pi e/b)^{2K}
\mathbb E\left|P(e^{i\Theta})\right|^2 .
```

Since $2(K+1)\le 4^K$ for $K\ge1$, this implies the stated estimate. The exponential dependence on $K$ is needed because the useful histogram cutoff may grow with $n$.

## Lower bound for arbitrary collective receivers

First, $\Omega_{m,\delta}(n)$ copies are necessary at every width. This follows already in the exactly matched model. For a uniform missing set and uniform independent common phases, the [histogram converse](histogram-converse.md) allows a receiver to read the total label histogram first and upper-bounds its success by giving it the membership of observed labels. The probability that any missing label appears in the histogram is at most $mR/n$. If none appears, every $m$-subset of the unseen labels is equally likely and gives the same conditional state. Thus when $T+R\le cn$ for a constant $c\lt1/2$, the averaged success is at most $mc+1/{\lfloor n/2\rfloor\choose m}$. Taking $c$ small enough gives the claimed lower bound at target success $1-\delta$.

For $\eta\gt0$ put $b=\eta_*$. Average the unknown common phases independently and uniformly on the circle and the mismatch phases independently and uniformly on $[-b,b]$. Use a uniform prior over the missing sets. The common-phase average dephases the total histogram. As in the [fixed-width argument](phase-mismatch.md#a-reference-state-for-the-converse), let $\rho_0$ be the averaged state with a full-support signal of amplitude modulus $1/\sqrt n$. Let $\rho_M$ be the averaged state with missing set $M$ and amplitude modulus $1/\sqrt k$ on the surviving labels.

In a histogram sector with counts $c_j$, test the full-support vector against any fixed vector in the sector. For each $j\in M$, the resulting polynomial in $z_j=e^{i\theta_j}$ has degree at most $c_j$. Its simultaneous constant coefficient in these $m$ variables deletes every word in which a signal register carries a missing label. It equals the corresponding test amplitude of the missing-set vector times $(k/n)^{T/2}$. Hold all other mismatch phases fixed and apply the arc estimate in each of the missing-label variables in turn. On a sector with $c_j\le K$ for all $j\in M$, the averaged squared amplitude is at least $(b/(4\pi e))^{2Km}(k/n)^T$ times the corresponding missing-set value. This holds for every test vector. After averaging the other phases and taking the direct sum over retained sectors, it gives

```math
\rho_M^{\le K}\preceq (n/k)^T(4\pi e/b)^{2Km}\rho_0 .
```

For an arbitrary missing-set POVM, bound its success on this retained part using the operator inequality and the fact that all missing-set effects sum to identity. Each missing label can occur only in reference registers, so its total count has binomial law with $R$ trials and probability $1/n$. The remaining success is at most the union probability of a count above $K$. Consequently the minimum success over inputs is bounded above by the averaged success, which is at most

```math
\frac{(n/k)^T(4\pi e/b)^{2Km}}{\binom{n}{m}}
+\frac{mR}{n(K+1)} .
```

The last term uses Markov's inequality on the integer count. Let $A=\log(4\pi e)$ and $X=\log n/[1+\log(1/b)]$. For $X\ge1$, take $K=\lfloor X/(8A)\rfloor$ and suppose $T+R\le cnX$. The arc factor is at most $n^{m/4}$ because $\log(4\pi e/b)\le A[1+\log(1/b)]$. For $n\ge2m$, the factor $(n/k)^T\le e^{2mT/n}\le n^{2mc}$. If $c\le1/8$, the first term is at most $2^m m!n^{-m/2}$. The second is at most $8Amc$. Choosing $c$ sufficiently small in terms of $m$ and $\delta$ rules out success $1-\delta$ for all sufficiently large $n$. Together with the linear lower bound when $X\lt1$, this proves the order uniformly in the mismatch width.

## Scope

The same mismatch vector is used throughout the acquisition. The guarantees charge signal and reference copies separately and optimize their sum. The matching orders allow constants depending on $m$ and $\delta$, and apply even in transition windows. At linear budgets, the [fixed-threshold theorem](mismatch-thresholds.md) determines the optimal split and exact success between those windows. The accuracy of the supplied phase relationship and the cost of preparing each specimen are distinct from the receiver's copy count. [Implementation resources](resources.md) · [Finite checks](../verification/README.md)
