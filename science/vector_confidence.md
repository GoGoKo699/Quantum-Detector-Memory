# Calibrating every setting with one confidence guarantee

[Detector model](model.md) · [Average squared error](vector_calibration.md) · [Rare settings](setting_rates.md)

A small average error can conceal a badly calibrated setting. Suppose the detector must be ready for **any** subsequent choice of setting, including one chosen after inspecting the calibration record. How many calls suffice to make every estimate accurate together?

## Guarantee and query cost

Index the nonidentity Hermitian Paulis by $`j=1,\ldots,M`$, where $`d=2^n`$, $`n\ge1`$ and $`M=d^2-1`$. A fresh independent setting has known probability $`\pi_j\gt0`$ on each call. The detector consumes the probe and announces the label and a sign with effects

```math
E_{j,s}=\frac{\pi_j}{2}(I+s\theta_j P_j),
\qquad s\in\{-1,+1\}.
```

Uniform settings recover the [original vector experiment](vector_calibration.md). The retained quantum dimension is at most $`r`$ during each call, with $`1\le r\le d`$. The [same controls and accounting](model.md#the-charged-resource) apply, including arbitrary coherent adaptation, free classical history, trusted preparations and readout, and a hard cap on **all** calls.

Write $`N^\star_\infty`$ for the least cap allowing an estimator with

```math
\Pr_{\boldsymbol\theta}
\left\{\max_j|\widehat\theta_j-\theta_j|\gt\epsilon\right\}
\le\delta
```

for every $`\boldsymbol\theta\in[-a_0,a_0]^M`$. Throughout this page and the [setting-rate analysis](setting_rates.md), take

```math
0\lt3\epsilon\le a_0\le\tfrac12,
\qquad 0\lt\delta\le\tfrac14.
```

**Uniform-setting theorem.** With $`\pi_j=1/M`$ and $`c_r=(dr-1)/M`$,

```math
N^\star_\infty
=\Theta\!\left(\frac{M}{c_r\epsilon^2}\log\frac M\delta\right).
```

The constants are universal. Compared with [average per-coordinate squared error](vector_calibration.md#global-squared-error-construction) at root-mean-square tolerance $`\epsilon`$, the extra logarithm is unavoidable even if the receiver keeps quantum information and redesigns later probes after every report.

## Protocol and failure probability

Run the [balanced reference experiment](vector_calibration.md#attainment-with-randomized-reference-correlations) independently on every call. Prepare the uniform entangled state on an $`r`$-element computational subset, rotate the probe by a fresh recorded random Clifford, and measure the reference in the eigenbasis of the transposed compression of the disclosed Pauli after undoing the basis change algebraically. A zero eigenvalue gives an erasure. Multiply each nonzero eigenvalue by the detector sign and add the resulting sign to the tally for the **original** label.

For each label, report the mean of its useful signs, or zero if there are none. Clip to the promised interval. Only the sums and counts need to persist between shots. With $`r=2^k`$, use $`k`$ Bell pairs and $`n-k`$ fixed input qubits, a known probe Clifford and local reference measurements with the transpose sign correction. Probe preparation, the random Clifford and classical bookkeeping cost work on each shot. This is a detector-call bound. It does not provide an efficient arbitrary-dimension encoder.

More generally, suppose a particular coordinate supplies a useful sign of mean $`\theta_j`$ with probability $`v_j`$ per independent call. Its count $`C_j`$ is binomial. Conditional on the count, the signs are independent. The two-sided Hoeffding bound for the error probability is $`2\exp(-C_j\epsilon^2/2)`$, valid as a loose bound even at count zero. Averaging gives

```math
\begin{aligned}
\Pr\{|\widehat\theta_j-\theta_j|\gt\epsilon\}
&\le 2(1-v_j+v_j e^{-\epsilon^2/2})^N\\
&\le 2e^{-Nv_j\epsilon^2/4}.
\end{aligned}
```

Here $`1-e^{-x}\ge x/2`$ for $`0\le x\le1`$. The protocol has $`v_j=\pi_j c_r`$ by Clifford transitivity. Under uniform settings a union bound therefore suffices with

```math
N=\left\lceil
\frac{4M}{c_r\epsilon^2}\log\frac{2M}{\delta}
\right\rceil.
```

The counts for different coordinates need not be independent.

## The cost of removing one contrast

For the converse let $`t=3\epsilon`$. The source indexed by a subset $`S`$ has contrast $`t`$ on its members and zero elsewhere. Write $`\mathbb P_S`$ for the final classical law of the estimator, including any randomization. Compare this source with $`S\setminus\{j\}`$ for each $`j\in S`$. Every comparison starts at the **same** source $`S`$, so the upper bounds can share a single probe budget.

For an incoming probe and memory state $`\rho`$, put $`\sigma=\mathrm{Tr}_{\rm probe}\rho`$ and $`B_j=\mathrm{Tr}_{\rm probe}[(P_j\otimes I)\rho]`$. Conditional on label $`j`$, the normalized joint output of sign and memory is

```math
T_{j,z}(\rho)=\bigoplus_{s=\pm1}\frac{\sigma+s z B_j}{2}.
```

Define the same-input divergence and the biased-sign entropy cost by

```math
\begin{aligned}
g_j(\rho)&=D(T_{j,t}(\rho)\Vert T_{j,0}(\rho)),\\
h(t)&=\tfrac12(1+t)\log(1+t)\\
&\quad+\tfrac12(1-t)\log(1-t).
\end{aligned}
```

All logarithms are natural. Two useful bounds are

```math
g_j(\rho)\le h(t),\qquad
\sum_{j=1}^M g_j(\rho)\le(dr-1)h(t).
```

For a pure input, work in its memory Schmidt basis. With Schmidt isometry $`U`$ of rank $`q\le r`$, write $`Q_j=(U^\dagger P_j U)^{\mathsf T}`$. The [reverse test](relative_entropy.md#pure-inputs-and-pauli-compression) on the two sign blocks gives

```math
g_j(\rho)
\le\mathrm{Tr}[\sigma h(tQ_j)]
\le h(t)\mathrm{Tr}(\sigma Q_j^2).
```

The positive even series for $`h`$ gives the second inequality for contractions. Use $`Q_j^2\preceq I`$ and $`\sum_j Q_j^2=(dq-1)I`$. Joint convexity applied to one common pure-state decomposition gives both bounds for mixed inputs, with no extra coherent register.

### Different incoming states in an adaptive comparison

The two source hypotheses can induce different conditional states $`\rho,\eta`$ at the same recorded history. At the removed label the second detector emits a fair sign independent of its memory. Because summing out the sign leaves the first memory unchanged, the [replacer identity](adaptive_calibration.md#exact-amortization-against-zero) gives

```math
\begin{aligned}
D(T_{j,t}(\rho)\Vert T_{j,0}(\eta))
&=g_j(\rho)+D(\sigma\Vert\eta_R)\\
&\le g_j(\rho)+D(\rho\Vert\eta).
\end{aligned}
```

Here $`\eta_R`$ is the second memory marginal. At every other label the two states undergo the same channel, so their output divergence is at most their input divergence. Both label laws are $`\pi`$. Taking the direct sum over labels charges the input divergence **once** and adds at most $`\pi_j g_j(\rho)`$.

The direct sum over previous histories averages this increment under source $`S`$, with an integral for continuous records as in the [adaptive proof](adaptive_calibration.md#unlimited-classical-history-and-sequential-control). Intervening controls obey data processing. Starting at divergence zero, all increments are finite by the preceding bounds, so support inclusion holds at each step. Padding early stops and writing $`\rho_i`$ for the random conditional input at call $`i`$ gives

```math
D(\mathbb P_S\Vert\mathbb P_{S\setminus\{j\}})
\le\pi_j\sum_{i=1}^N \mathbb E_S g_j(\rho_i).
```

This direction matters. The fair-sign replacement is the second argument. The input law on the right is independent of which active coordinate is removed.

## Why confidence costs a logarithm

Choose any odd number $`L`$ of designated labels, with largest probability $`\pi_{\max}`$ among them. Suppose every allowed input obeys

```math
\sum_{j\ {\rm designated}}g_j(\rho)\le B h(t).
```

All other contrasts can be fixed at zero. Put $`k=(L+1)/2`$. Take every size-$`k`$ support among the designated labels and direct one edge from it to each size-$`k-1`$ support obtained by deletion. Every upper support has $`k`$ outgoing edges and every lower support has $`k`$ incoming edges. Summing the last divergence inequality over outgoing edges at any upper support gives at most $`N\pi_{\max}B h(t)`$.

Decode membership by thresholding each estimate at $`t/2`$. Simultaneous accuracy implies correct decoding because $`t/2\gt\epsilon`$. On an edge $`S\to T`$, consider the event that the decoder outputs exactly $`S`$. It has probability at least $`1-\delta`$ under $`S`$. Under any fixed lower source $`T`$, the events for its different incoming edges are disjoint errors, so their probabilities sum to at most $`\delta`$.

Apply data processing to each event and then joint convexity of binary relative entropy $`\mathrm{kl}`$ over uniformly sampled edges. The first probability averages at least $`1-\delta`$, the second at most $`\delta/k`$. Binary divergence increases as these ordered probabilities move farther apart. Hence

```math
\begin{aligned}
N\pi_{\max} B h(t)
&\ge k\,\mathrm{kl}(1-\delta\Vert\delta/k)\\
&\ge \tfrac{k}{4}\log(k/\delta).
\end{aligned}
```

Indeed $`\mathrm{kl}(1-\delta\Vert q)\ge(1-\delta)\log(1/q)-\log2`$, which is at least $`\tfrac14\log(1/q)`$ for $`q,\delta\le1/4`$. The [same series](relative_entropy.md#pure-inputs-and-pauli-compression) gives $`h(t)\le t^2`$ here. Using $`k\ge L/2`$ and $`\log(k/\delta)\ge\tfrac12\log(L/\delta)`$ yields the reusable bound

```math
N\ge \frac{L\log(L/\delta)}
{144\,\pi_{\max} B\epsilon^2}.
```

With all $`M`$ labels, $`B=dr-1`$ and $`\pi_{\max}=1/M`$, this proves the uniform-setting theorem. The [rare-setting comparison](setting_rates.md) uses smaller designated families where the same dimension of memory can buy very different amounts of information.

[Attribution](../references/RELATED_WORK.md#simultaneous-confidence-and-setting-geometry) · [Reproduction](../verification/README.md)
