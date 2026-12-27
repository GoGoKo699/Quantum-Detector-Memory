# Where should a limited reference go?

[Calibration model](vector_confidence.md) · [Rare settings](setting_rates.md) · [Worked comparison](../learning/WATROUS_BRIDGE.md#six-pairs-and-four-reference-blocks) · [Checks](../verification/README.md#reference-placement)

Suppose each rare Pauli setting acts on several blocks. A single placement of Bell pairs may cover many such settings at once. How well can a coherent receiver do by spreading correlations over the whole probe?

For sufficiently large blocks, **randomly choosing where to place the Bell pairs is optimal up to universal factors**. This holds for overlapping supports and different frequencies on different supports. Even the size of each support and the full list of frequencies together can miss an exponential difference in calls. The [last example](#an-exponential-gap-at-fixed-block-size) retains two thirds as many qubits as the probe.

## Experiment and design

Keep the [simultaneous confidence guarantee](vector_confidence.md#guarantee-and-query-cost). The detector consumes each probe before revealing an independently drawn Pauli label and a noisy sign. Every label has its own contrast in $`[-a_0,a_0]`$. All estimates must be within $`\epsilon`$ together with probability at least $`1-\delta`$, where $`0\lt3\epsilon\le a_0\le1/2`$ and $`0\lt\delta\le1/4`$. Every call counts. All coherent systems outside the current probe share the memory cap, even under adaptive control. Classical history is free.

Divide $`n=m\ell`$ qubits into $`m\ge3`$ blocks of dimension $`D=2^\ell`$. The reference fits $`k`$ blocks, where $`1\le k\lt m`$. On this page $`k`$ counts **blocks**, so the number of retained qubits is $`k\ell`$. Write

```math
d=D^m,\quad r=D^k,\quad
M=d^2-1,\quad c_r=\frac{dr-1}{M}.
```

The support of a Pauli is the set of blocks on which it differs from identity. Choose a nonempty family $`\mathcal H`$ of nonempty supports of sizes at most $`k`$. Put $`h=\max_{e\in\mathcal H}|e|`$. The $`L_e=(D^2-1)^{|e|}`$ settings with **exactly** support $`e\in\mathcal H`$ each have known probability $`0\lt\beta_e\le1/M`$. The remaining settings share the residual probability equally. Write $`L=\sum_{e\in\mathcal H}L_e`$.

A **placement** is a set $`U`$ of $`k`$ blocks. One distribution over placements gives all the coverage probabilities $`x_e=\Pr(e\subseteq U)`$. Put $`C=(M/c_r)\log(M/\delta)`$. Let $`A`$ be the smallest $`u\ge0`$ for which some placement distribution satisfies

```math
\sum_{e\in\mathcal H} L_e\exp(-u\beta_e x_e)\le\delta.
```

Uniform random placement covers every support with positive probability, so a finite feasible value exists. Compactness gives a minimum. Feasibility at fixed $`u`$ is convex in the placement probabilities. The number of possible placements can be large.

**Placement theorem.** Suppose $`D\ge m^2`$ and either $`h\le2`$ or $`D\ge(k+1)\binom{m}{k+1}`$. Then the optimal hard call budget is

```math
N^\star_\infty=\Theta\!\left(
\frac{\max\{C,A\}}{\epsilon^2}\right)
```

with universal constants. In particular, the pair case allows an arbitrary graph of rare pairs. The theorem gives a statistical cost. Efficient optimization for general families and arbitrary frequencies *within* each support remain open.

## The physical protocol

The following bounds on common settings and the protocol apply whenever $`L\le M/2`$. This holds under the theorem's hypotheses because every rare Pauli omits a block, so $`L\le mD^{2(m-1)}\le M/2`$.

The common setting probability lies between $`1/M`$ and $`2/M`$. Use the [balanced protocol](vector_confidence.md#protocol-and-failure-probability) for these settings. A run of $`\lceil4M\log(4M/\delta)/(c_r\epsilon^2)\rceil`$ calls suffices with failure at most $`\delta/2`$. Conversely, the [designated-label bound](vector_confidence.md#why-confidence-costs-a-logarithm) on all $`M`$ settings with total budget $`dr-1`$ and maximum frequency at most $`2/M`$ requires at least $`C/(288\epsilon^2)`$ calls.

Use a separate run for rare settings.

1. Draw $`U`$ independently on each call from an optimal design. Prepare one Bell pair per qubit on those blocks, with the partners in the reference. Initialize every other input qubit to zero.
2. For a disclosed rare label $`P`$ with support contained in $`U`$, measure the transposed Pauli on the reference. Multiply its eigenvalue by the detector sign, including the [transpose correction](attaining_protocol.md) for odd numbers of $`Y`$ factors. Ignore other reports in this run.
3. Keep the mean for each label, using zero for an empty tally and clipping to the promised interval.

A covered sign has mean $`\theta_P`$, and the chance of obtaining it on a call is $`\beta_e x_e`$. Take $`N=\lceil8A/\epsilon^2\rceil`$ in this run. By the [binomial confidence bound](vector_confidence.md#protocol-and-failure-probability), the total rare failure probability is at most

```math
2\sum_e L_e e^{-N\epsilon^2\beta_e x_e/4}
\le 2\left(\sum_e L_e e^{-A\beta_e x_e}\right)^2
\le2\delta^2\le\delta/2.
```

Both runs reuse the same memory. Only classical tallies need to persist. The design pays for every discarded call.

## A bound sensitive to the probe spectrum

Let $`t=3\epsilon`$. Use the [conditional divergence](vector_confidence.md#the-cost-of-removing-one-contrast) $`g_P`$ between contrasts $`t`$ and zero for the same incoming state, conditional on setting $`P`$. For a pure joint input, let $`\rho`$ be its **probe** marginal, $`Q=\sqrt\rho`$, $`\sigma`$ its reference marginal and $`B`$ the signed reference response to $`P`$. We claim

```math
g_P\le t^2\,\mathrm{Tr}(QPQP).
```

This inequality keeps the weights of small Schmidt components, which matter when different settings see different parts of the state.

Work on the support of $`\sigma`$, since $`-\sigma\preceq B\preceq\sigma`$. For each sign write $`X_z=\sigma\pm zB`$ and

```math
f(z)=\mathrm{Tr}\big[X_z(\log X_z-\log\sigma)-X_z+\sigma\big].
```

Averaging $`f(t)`$ over the signs gives $`g_P`$. The linear trace corrections cancel. We have $`f(0)=f'(0)=0`$. Differentiating the trace of $`X_z\log X_z-X_z`$ gives $`\mathrm{Tr}[(\pm B)\log X_z]`$. To differentiate again use the spectral identity

```math
\log X=\int_0^\infty\left[
\frac I{1+y}-(X+yI)^{-1}\right]dy.
```

The support is fixed and $`X_z\succeq\sigma/2`$ for $`0\le z\le t`$, so the differentiated integrand has an integrable uniform bound. With $`R_y=(X_z+yI)^{-1}`$ this gives

```math
f''(z)=\int_0^\infty\mathrm{Tr}(BR_yBR_y)\,dy
\le\frac{f''(0)}{1-z}.
```

Indeed, bound $`R_y`$ above by $`((1-z)\sigma+yI)^{-1}`$ and rescale $`y`$ by $`1-z`$. Replacing the two factors one at a time increases the trace because $`B R B`$ is positive for every positive $`R`$.

In a Schmidt basis with positive weights $`\lambda_a`$, the coefficient of $`|B_{ab}|^2`$ in $`f''(0)`$ is

```math
\frac{\log\lambda_a-\log\lambda_b}{\lambda_a-\lambda_b}
\le\frac1{\sqrt{\lambda_a\lambda_b}}.
```

The equal-eigenvalue limit is $`1/\lambda_a`$. Otherwise the inequality follows from $`\sinh x\ge x`$ for $`x=|\log(\lambda_a/\lambda_b)|/2`$. By the [Schmidt formula](fisher_information.md#the-upper-bound-at-zero-visibility), $`|B_{ab}|^2=\lambda_a\lambda_b|\langle u_a|P|u_b\rangle|^2`$ in terms of the probe Schmidt vectors. Summation therefore gives $`f''(0)\le\mathrm{Tr}(QPQP)`$. Integrating $`f''(z)\le2f''(0)`$ twice proves the claim.

## One random set for all supports

Vectorize $`Q`$ as $`\sum_{a,b}Q_{ab}|a\rangle|b\rangle`$, a unit vector since $`\mathrm{Tr}(Q^2)=1`$. On each block and its copy, test for the maximally entangled vector $`D^{-1/2}\sum_a|a\rangle|a\rangle`$. Denote the set of successes by $`T`$. These commuting tests define a probability law in the proof. The protocol requires no copy of the unknown incoming state.

Averaging $`PQP`$ over all Pauli strings on a block, including identity, replaces that block by $`I/D`$ times the partial trace. This follows by expanding in the Pauli basis. On vectorized operators this replacement is exactly projection onto the displayed entangled vector on the block pair. Taking the inner product with the original vector thus gives, for any set $`F`$ of blocks,

```math
\begin{aligned}
\Pr(F\subseteq T)
&=D^{-2|F|}\sum_{\mathrm{supp}\,P\subseteq F}
\mathrm{Tr}(QPQP)\\
&= D^{-|F|}\|\mathrm{Tr}_F Q\|_2^2
\le D^{k-|F|}.
\end{aligned}
```

Here the norm is Hilbert–Schmidt. The partial trace is positive, so its norm is at most its trace, and $`(\mathrm{Tr}\,Q)^2\le\mathrm{rank}(\rho)\le D^k`$. Every summand is nonnegative by the Schmidt expression above. Restricting to exact support gives

```math
\frac1{L_e}\sum_{\mathrm{supp}\,P=e}g_P
\le t^2(1-D^{-2})^{-|e|}\Pr(e\subseteq T).
```

The prefactor after $`t^2`$ is at most two when $`D\ge m^2`$, by Bernoulli's inequality. This is where the distinction between **exact** support and support contained in a set enters.

## Converting the random set into a placement

Even a rank-$`D^k`$ input can give $`|T|\gt k`$. For example, take a probe marginal maximally mixed on $`k`$ blocks and pure zero on every spectator. The former pass with certainty, and each spectator independently passes with probability $`1/D`$. Discarding large sets could lose precisely the simultaneous coverage we need.

Write $`s=|T|`$. Reweight the law of $`T`$ by $`b(s)/Z`$, where

```math
b(s)=\max\left\{1,\frac{\binom{s}{h}}{\binom{k}{h}}\right\},
\qquad Z=\mathbb E b(s).
```

When $`s\le k`$, fill the set to size $`k`$. When $`s\gt k`$, keep a uniform $`k`$-subset. In the latter case, a given $`e\subseteq T`$ survives with probability $`\binom{k}{|e|}/\binom{s}{|e|}\ge1/b(s)`$. Thus the resulting placement satisfies $`x_e\ge\Pr(e\subseteq T)/Z`$ for **every** support at once, with the probability on the right under the original law.

Two bounds control the normalization.

- For $`s\gt k`$, $`b(s)\le\binom{s}{k}\le(k+1)\binom{s}{k+1}`$. Summing the joint success bound over all $`(k+1)`$-sets gives $`Z\le1+(k+1)\binom{m}{k+1}/D`$. This is at most two under the larger dimension assumption.
- For supports of size at most two, the weaker condition $`D\ge m^2`$ suffices. For $`j\gt2k`$, a union bound gives $`\Pr(s\ge j)\le\binom{m}{j} D^{k-j}\le D^{k-j/2}\le2^{2k-j}`$. Summing the tails gives $`\mathbb E s\le2k+1`$. Summing them with weights $`j-1`$ gives $`\mathbb E\binom{s}{2}\le\binom{2k}{2}+2k+1`$. Dividing the appropriate moment by $`\binom{k}{h}`$ and adding one gives $`Z\le14`$, using $`k\ge2`$ when $`h=2`$.

Consequently a **single** placement distribution for the input satisfies

```math
\frac1{L_e}\sum_{\mathrm{supp}\,P=e}g_P
\le 28t^2 x_e \qquad(e\in\mathcal H).
```

For mixed inputs, apply joint convexity of relative entropy to one common pure-state decomposition and mix its placement distributions. The rank bound was applied to the components. The mixed marginal itself can have much larger rank. For measurable histories one may use the columns of the positive square root of the joint state, weighted by squared norm and normalized when nonzero, to select this decomposition measurably.

## Why coherent feedback cannot improve the order

Activate any subset $`S`$ of the rare labels at contrast $`t`$, setting all others to zero. Threshold estimates at $`t/2`$ to decode $`S`$. As in the [all-subsets comparison](setting_rates.md#why-classical-feedback-cannot-improve-this-order), let $`q_P`$ be the probability of decoding exactly $`S\cup\{P\}`$, averaged uniformly over sources missing $`P`$. These errors are disjoint for a fixed source. Hence $`q_P\le\delta`$ and $`\sum_P q_P\le2\delta`$.

Take the uniform mixture over **all** source subsets and all $`N`$ call indices, averaging the conditional inputs under the actual histories generated by each source. Use discarded calls to pad early stops. The [one-label replacement inequality](vector_confidence.md#different-incoming-states-in-an-adaptive-comparison) applies even when the two compared histories carry different states. Comparing sources containing $`P`$ to those with $`P`$ deleted and using data processing for the exact decoding event gives

```math
\frac14\log(1/q_P)
\le\mathrm{kl}(1-\delta\Vert q_P)
\le2N\beta_e\,\mathbb E g_P
\qquad(\mathrm{supp}\,P=e).
```

The first inequality uses $`\delta,q_P\le1/4`$. The second uses joint convexity of binary divergence, followed by dropping the membership condition in a nonnegative average, at cost two. Finite divergence forces $`q_P\gt0`$.

Average the placement laws over this same mixture, giving common coordinates $`x_e`$. Let $`\bar q_e`$ be the mean of $`q_P`$ on support $`e`$. Jensen's inequality and the preceding placement bound give

```math
\log(1/\bar q_e)\le224N\beta_e t^2 x_e.
```

Therefore $`\sum_e L_e\exp(-448N\beta_e t^2 x_e)\le\sum_e L_e\bar q_e^2\le2\delta^2\le\delta`$. This proves $`A\le4032N\epsilon^2`$ and completes the theorem. The mixture is an existence argument for a fixed design, so the receiver never needs the true contrasts to choose it.

## Same frequencies and support sizes

In the following comparisons all rare labels have $`\beta=M^{-2}`$. Then $`C\le\beta^{-1}\log(1/\delta)`$ since $`\log(M/\delta)\le(dr-1)\log(1/\delta)`$ for $`d\ge8`$. Thus the rare call scale dominates.

Suppose there are $`q`$ rare supports of the same size. If a placement covers at most $`b`$ of them and some distribution covers each with probability $`b/q`$, then

```math
A=\frac q{b\beta}\log\frac L\delta.
```

Indeed, the average coverage is at most $`b/q`$, so convexity of the exponential proves the lower bound and the equal-coverage law attains it.

**Pairs.** Put $`q=\binom{k}{2}`$ rare pairs on the same $`k`$ blocks, or use $`q`$ disjoint pairs if $`m\ge2q`$. In the first case $`b=q`$. In the second $`b=\lfloor k/2\rfloor`$, attainable uniformly by drawing that many pairs and filling the remaining slots. For $`D\ge m^2`$ the optimal call counts differ by a factor of order $`k`$.

**Triples of blocks.** For $`h\ge5`$ take $`m=3h`$, $`k=2h`$, and $`q=3^h`$ supports of size $`h`$. One detector concentrates them inside the same $`2h`$ blocks. This is possible since $`\binom{2h}{h}\ge3^h`$ at $`h=5`$ and the ratio of consecutive binomial coefficients exceeds three thereafter. The other detector partitions the blocks into $`h`$ triples and uses every support choosing one block from each triple.

If a placement takes $`u_i`$ blocks from triple $`i`$, it covers $`\prod_i u_i\le2^h`$ such supports by the arithmetic–geometric mean inequality. Independently choosing two blocks per triple covers each with probability $`(2/3)^h`$. The design ratio is exactly $`(3/2)^h`$. With $`D=2^{4h}`$ the placement theorem applies since $`(2h+1)\binom{3h}{2h+1}\le(2h+1)2^{3h}\le D`$. The optimal call ratio is then $`\Theta((3/2)^h)`$.

## An exponential gap at fixed block size

Keep the concentrated and triple-based families above and set $`D=2^{12}`$. Now $`n=36h`$ and the reference retains $`24h`$ qubits. The large-block condition need not hold. For some universal positive constants $`a,b`$ we still have

```math
a(7/6)^h
\ \le\ \frac{N^\star_{\rm triples}}{N^\star_{\rm concentrated}}
\ \le\ b(3/2)^h.
```

Here $`L=3^h(D^2-1)^h\le M/2`$, since $`M=D^{6h}-1`$. The protocol above still gives both upper bounds. In the concentrated family, $`g_P\le h_{\rm coin}(t)\le t^2`$ by the [single-label entropy bound](vector_confidence.md#the-cost-of-removing-one-contrast), where $`h_{\rm coin}`$ denotes the biased-sign divergence. Averaging the directed comparison over all rare labels gives the matching lower bound of order $`\log(L/\delta)/(\beta\epsilon^2)`$.

For the family spread over triples, condition on the random Bell success set $`T`$ from the proof. With $`s=|T|`$ and $`v_i`$ successes in triple $`i`$, the fraction of supports contained in $`T`$ is at most

```math
\prod_{i=1}^h\frac{v_i}{3}\le\left(\frac{s}{3h}\right)^h.
```

For $`s\gt5h/2`$, some set of $`\lfloor5h/2\rfloor+1`$ blocks passes. By the joint success bound and a union bound the probability is at most $`2^{3h}D^{-h/2}=8^{-h}`$. Thus for **every** conditional input, by convexity for mixtures,

```math
\frac1L\sum_{P\ {\rm rare}}g_P
\le t^2\frac{(5/6)^h+8^{-h}}{(1-D^{-2})^h}
\le 2t^2(6/7)^h.
```

Averaging the directed comparison over rare labels now gives $`\log(L/(2\delta))\le16 N\beta t^2(6/7)^h`$. Since $`\log(L/(2\delta))\ge\frac12\log(L/\delta)`$, this proves the lower bound. The list of label frequencies and the sizes of the rare supports agree across the two families. The precise exponential rate at this fixed block size remains open.

[Related methods](../references/RELATED_WORK.md#placing-a-reference-across-overlapping-supports) · [Physical interpretation](interpretation.md)
