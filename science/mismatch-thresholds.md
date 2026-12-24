# Exact recovery between phase-error thresholds

At fixed linear budgets, a vanishingly small error at each label can still change the answer. For one missing label and a phase tolerance $`n^{-1/3}`$, a single count in the difference output is too common among present labels to identify the missing one reliably. Two counts at the same label suffice. The loss of the single-count contribution applies even to unrestricted collective measurements.

## The limiting law

Use the [two-source model](model.md). Let $`m\ge1`$ be fixed. All $`T`$ signals share the same unknown phases $`\phi_j+\theta_j`$ on the present labels, with $`|\theta_j|\le\eta`$. All $`R`$ references have phases $`\phi_j`$ on the whole alphabet. Both profiles are fixed during acquisition. Write $`P^*(T,R;\eta)`$ for the optimal worst-case probability of identifying the entire missing set. Suppose

```math
T/n\to\alpha\gt0,\qquad R/n\to\beta\gt0,
\qquad u=\frac{\alpha\beta}{\alpha+\beta}.
```

For a fixed integer $`h\ge1`$, assume

```math
n\eta^{2(h-1)}\to\infty,\qquad n\eta^{2h}\to0.
```

For $`h=1`$ the first condition is automatic, including at zero mismatch. Then

```math
\lim_{n\to\infty}P^*(T,R;\eta)
=\left(1-e^{-u}\sum_{j=0}^{h-1}\frac{u^j}{j!}\right)^m.
```

In particular, for $`\eta=n^{-a}`$ with $`a\gt0`$ and $`1/(2a)`$ nonintegral, the threshold is $`h=1+\lfloor1/(2a)\rfloor`$. At fixed total copy rate the best split is balanced because the tail increases strictly with $`u`$. For a target success $`p`$ strictly between zero and one, let $`u_p`$ solve the displayed equation with left side $`p`$. The least total copies divided by $`n`$ tend to $`4u_p`$. Indeed, rates just above this value suffice. Any bounded sequence of smaller rates has a subsequence with convergent split. A zero limiting component gives vanishing success by granting arbitrarily small positive additional linear budgets and using monotonicity.

For example, at $`\alpha=3/2`$, $`\beta=3`$ and $`m=1`$, the mean is one.

| Width | Required count | Limiting success |
|---|---|---|
| $`n^{-2/3}`$ | 1 | 0.632121 |
| $`n^{-1/3}`$ | 2 | 0.264241 |
| $`n^{-1/5}`$ | 3 | 0.080301 |

The [copy-order theorem](mismatch-copy-law.md) applies at all widths. Here the exact constants exclude critical windows where $`n\eta^{2j}`$ stays of order one for some positive integer $`j`$. The proof also keeps $`h`$ fixed. For $`h=1`$ the [matched limit](linear-budget.md) is an upper bound, and the product trace distance from the matched signal is at most $`\sqrt T\,\eta`$ by the overlap bound $`\cos\eta`$ per copy for small $`\eta`$. This proves the first case. Take $`h\ge2`$ below.

## Why coherent modes are allowed

For a normalized vector $`v`$, identify the symmetric tensor $`v^{\otimes k}`$ with the state of $`k`$ particles occupying mode $`v`$. A multimode coherent state of amplitude $`\sqrt\lambda\,e^{i\gamma}v`$ has expansion

```math
e^{-\lambda/2}\sum_{k\ge0}
\frac{\lambda^{k/2}e^{ik\gamma}}{\sqrt{k!}}\,|k:v\rangle .
```

Averaging $`\gamma`$ uniformly leaves a Poisson mixture of these number sectors. The signal and reference require **two independent** global phases. Within each pair of sectors a measurement on modes pulls back by the symmetric isometries to a POVM on ordinary copies. Off-diagonal number blocks of its effects have no influence on the mixture.

For achievability, draw independent Poisson counts with means $`T-n^{4/5}`$ and $`R-n^{4/5}`$ for large $`n`$. On excess, output any allowed set. Otherwise use that many copies of each type and discard the rest. The excess probability is $`o(1)`$ by Chebyshev, so the two-phase mixture predicts the success up to $`o(1)`$ uniformly. This argument prices the measurement in copies. It gives no optical implementation cost for the isometries.

For the converse, give a stronger experiment with means $`T+n^{4/5}`$ and $`R+n^{4/5}`$ and **known** global phases. Measuring each total count, undoing its isometry and discarding surplus produces the original experiment except with probability $`o(1)`$. Conditioning on one exact pair of totals would not justify either comparison.

## A receiver that estimates its own relative phase

Let $`a,b`$ be the two Poisson means divided by $`n-m,n`$, respectively, using the minus signs for this receiver. Given the latent global phases, drop their common rotation and call their difference $`\delta`$. At a present label the two mode amplitudes are

```math
e^{i\phi_j}
\left(\sqrt a\,e^{i(\delta+\theta_j)},\sqrt b\right).
```

At a missing label the first amplitude is zero. Tap a fraction $`f=n^{-1/4}`$ of both intensities. Split the tap equally between two balanced interference measurements, using relative phases zero and $`\pi/2`$. In each setting sum the two output count differences over labels. With the sign chosen to measure the positive imaginary part, their means are the real and imaginary parts of

```math
f\sqrt{ab}\sum_{j\notin M} e^{i(\delta+\theta_j)}.
```

Each variance equals the total tapped mean in that setting, of order $`nf`$, by independent Poisson counting. Divide the complex estimate by $`f\sqrt{ab}(n-m)`$ and take its argument $`\widehat\delta`$, choosing zero for a vanishing estimate. The average phase factor differs from $`e^{i\delta}`$ by at most $`\eta`$. Chebyshev and continuity of the argument near the unit circle give circular error $`O(\eta)+O_{\mathrm P}(n^{-3/8})`$ uniformly in the unknown profiles.

For every remaining signal mode $`s`$ and reference mode $`r`$, count particles in the difference output

```math
D=\frac{\sqrt b\,e^{-i\widehat\delta}s-\sqrt a\,r}{\sqrt{a+b}}.
```

At a missing label the count is Poisson with mean $`u_n=(1-f)ab/(a+b)\to u`$. These counts are independent, with the same distribution for every pilot outcome. At a present label the conditional mean is

```math
u_n\left|e^{i(\delta+\theta_j-\widehat\delta)}-1\right|^2.
```

Condition here on the latent phases and the pilot. Coherent products remain products under splitting. The maximum present mean $`w`$ satisfies $`nw^h\to0`$ in probability by the width assumption and $`h\ge2`$. A factorial moment bound gives conditional probability at most $`\min(1,nw^h/h!)`$ of any false inclusion. This bounded quantity tends to zero also in expectation. Report the labels with counts at least $`h`$ if there are exactly $`m`$, and a fixed allowed set otherwise. The probability that all missing labels cross the threshold tends to the stated power of a Poisson tail.

## Which components can an arbitrary receiver use?

For the stronger experiment use the plus signs in $`a,b`$. Average the missing set uniformly and the $`\phi_j`$ independently uniformly on the circle. At each present label choose the mismatch independently from $`h`$ equally spaced nodes in $`[-\eta,\eta]`$, with equal weights. Each such draw is fixed over all copies. Worst-case success cannot exceed this average.

Given the set, the averaged state factors over labels. Call the present and missing local density matrices $`\rho`$ and $`\sigma`$. The average over $`\phi_j`$ makes each block diagonal in the local total count $`\ell`$. These totals have laws $`\mathrm{Pois}(a+b)`$ and $`\mathrm{Pois}(b)`$, respectively. In a block, the missing ket is all reference. The present mixture has columns given by symmetric powers of the one-particle direction

```math
v(t)=\frac{(\sqrt a\,e^{it},\sqrt b)}{\sqrt{a+b}} .
```

Fix a finite count cutoff $`K`$. In blocks $`\ell\le K`$ project onto the span of the present columns, and set the projector to zero above $`K`$. Denote the resulting local projection by $`P`$. We need both the size and the limit of this span.

**Domination.** For all large $`n`$ there is a constant independent of $`n`$ such that

```math
P\sigma P\ \preceq\ C_K\eta^{-2(h-1)}\rho .
```

Indeed, row $`j`$ of the column matrix, in the signal occupation basis, has entries

```math
\sqrt{\binom{\ell}{j}\frac{a^j b^{\ell-j}}{(a+b)^\ell}}\,e^{ijt}.
```

Take the first $`d=\min(\ell+1,h)`$ rows and first $`d`$ columns. The row factors remain bounded away from zero for fixed $`K`$. After removing them we have a Vandermonde matrix on nodes $`e^{it}`$. Each Lagrange denominator has $`d-1`$ factors of magnitude at least a constant times $`\eta`$, and numerator coefficients are bounded. Thus the inverse norm is $`O_K(\eta^{1-d})`$. Adding the omitted rows or columns on the longer side can only increase the smallest of the $`d`$ singular values. Squaring, dividing by $`h`$ and including the Poisson weights gives a lower bound of order $`\eta^{2(h-1)}`$ on the present eigenvalues inside $`P`$. This proves domination.

**Limiting span.** Replace the first $`d`$ columns by their successive divided differences. They span the same space and converge to derivatives of orders zero through $`d-1`$ at zero, divided by the corresponding factorials, with $`a,b`$ tending to $`\alpha,\beta`$. In the basis consisting of the bright direction $`v(0)`$ and its orthogonal difference direction, the latter component of $`v(t)`$ has a simple zero at zero. In the symmetric power the component with $`j`$ difference particles therefore starts at order $`t^j`$ with nonzero coefficient. The derivative matrix is triangular with nonzero diagonal. The limiting projection retains exactly the occupations with fewer than $`h`$ difference particles in each retained block.

## Controlling coherence between the components

Purify each local state for analysis and insert $`P+(I-P)`$ on the physical part of each missing factor. This expands the input vector into $`2^m`$ unnormalized vectors. For any fixed POVM, apply the square root of the correct effect to each vector, with the identity on the purifying registers. Take the direct sum over uniformly ordered missing tuples with square-root prior weights. The norm of the resulting full vector is the square root of average success. The triangle inequality bounds it by the sum of the branch norms. No preliminary projection of the actual input is assumed.

For a branch containing a $`P`$, distinguish one such position in the tuple. Fix the other $`m-1`$ entries. The remaining missing location is uniform among $`n-m+1`$ labels. By domination, replacing its projected state by the present state costs a factor $`C_K\eta^{-2(h-1)}`$ in squared norm. After replacement the subnormalized product is independent of the remaining location. The correct effects for its possible locations sum to at most the identity. Hence that branch contributes squared norm at most

```math
\frac{C_K}{(n-m+1)\eta^{2(h-1)}}\longrightarrow0.
```

There are only finitely many branches. The sole remaining squared norm is at most the weight $`\bigl(\mathrm{Tr}[(I-P)\sigma]\bigr)^m`$. At fixed $`K`$ take $`n`$ to infinity first. In the limiting all-reference ket each of the $`\ell`$ particles has difference-port probability $`\alpha/(\alpha+\beta)`$. The corresponding occupation is binomial. Now send $`K`$ to infinity, removing a vanishing Poisson tail. Thinning a Poisson count of mean $`\beta`$ by this probability gives a Poisson count of mean $`u`$. The surviving weight is exactly the power of the tail claimed above. This bounds even the stronger experiment and completes the converse.

[Finite checks](../verification/README.md) · [Resources](resources.md) · [Related work](../references/RELATED_WORK.md)
