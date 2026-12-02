# Deciding the sign of detector contrast

The [detector](model.md) consumes the probe and then returns a uniformly chosen Pauli label and a noisy sign. Suppose the two possible contrasts are $`+\theta`$ and $`-\theta`$, with known $`0\lt\theta\lt1`$ and equal prior. What probe minimizes the probability of choosing the wrong contrast at a fixed budget of $`N`$ calls?

A qubit already separates two design questions. With no retained qubit, a probe chosen from the first report improves the optimal two-call success probability. The best asymptotic error exponent, however, is attained by repeating one Pauli eigenstate. With a retained reference as large as the probe, every call can reveal the detector's noise sign, which determines the exact error at every budget.

## Two calls without a retained qubit

Take $`n=1`$ and $`r=1`$, so that only classical information can survive a detector call. A Bloch vector $`v`$ gives the six probabilities

```math
p_{\pm,v}(i,s)=\frac{1\pm s\theta v_i}{6},
\qquad i\in\{X,Y,Z\},\quad s\in\{-1,1\}.
```

A fixed design chooses both probes before reading either report. A causal design picks the second probe after reading the first. Both may use both reports in the terminal decision. Including every possible report gives the following exact success probabilities.

| Two-call design | Optimal success probability |
|---|---|
| Fixed probes | $`\displaystyle \frac12+\frac{\theta}{18}(3+2\sqrt3)`$ |
| Causal probe choice | $`\displaystyle \frac12+\frac{\theta}{18}(2\sqrt2+2+\sqrt3)`$ |

For the causal design, prepare a first probe with Bloch vector $`(1,1,0)/\sqrt2`$. If the detector reports $`Z`$, use $`(1,1,1)/\sqrt3`$ on the second call. If it reports $`X`$ or $`Y`$, use a Pauli eigenstate. Use the maximum-posterior decision after both calls. The best fixed design uses one Pauli eigenstate and one body-diagonal probe, in either order. The difference is $`\theta(2\sqrt2-1-\sqrt3)/18\gt0`$.

### Posterior recursion

Let $`m`$ be the posterior probability of $`+\theta`$ minus that of $`-\theta`$. Given the report $`(i,s)`$, its update and the report probability are

```math
m' = \frac{m+s\theta v_i}{1+ms\theta v_i},
\qquad p(i,s\mid m,v)=\frac{1+ms\theta v_i}{6}.
```

Write $`F_h(m)`$ for twice the optimal success probability minus one given $`h`$ calls left. The posterior is sufficient because the detector is independent across calls. Thus

```math
F_0(m)=|m|,
\qquad
F_h(m)=\max_{\|v\|_2\le1}\frac16
\sum_{i,s}(1+ms\theta v_i)
F_{h-1}\!\left(\frac{m+s\theta v_i}{1+ms\theta v_i}\right).
```

Every fixed policy and decision gives a success probability affine in the prior. Taking their supremum makes $`F_h`$ convex in $`m`$. Reversing all report signs makes it even. For a given prior, each update term is a convex perspective of $`F_{h-1}`$ in two affine arguments. Maximizing their sum over the Bloch ball permits a pure probe. Private randomization averages over deterministic policies, so a deterministic policy attains the optimum. Signs and permutations of the components can be absorbed into relabeling the reports.

With one call left, the sum becomes $`\frac13\sum_i\max\{|m|,\theta|v_i|\}`$. If $`k`$ entries use the second term, Cauchy–Schwarz bounds their sum by $`\theta\sqrt{k}`$. This value is attained by making the $`k`$ nonzero components equal in magnitude. Optimizing over the number of entries proves

```math
F_1(m)=\frac13\max_{0\le k\le3}\big[(3-k)|m|+\theta\sqrt{k}\big],
\qquad k\text{ integer}.
```

In particular, an equal prior favors a body-diagonal probe. The released [one-call comparison against zero](adaptive_calibration.md#finite-sample-scope) uses the same preference over a Pauli eigenstate. Here the one-call rule applies to every posterior and determines the best feedback design for a second call.

### Matching the two optima

At equal prior the first report is uniform, and $`|m'|=\theta|v_i|`$. Substituting the one-call formula into the recursion and interchanging the finite maximum over choices of $`k_i`$ with the maximum over the first probe gives

```math
F_2(0)=\frac{\theta}{9}
\max_{k_i\in\{0,1,2,3\}}
\left[\sqrt{\sum_i(3-k_i)^2}+\sum_i\sqrt{k_i}\right].
```

The square-root term is the maximum of a linear form over the unit ball. The 20 unordered triples have their largest value at $`(1,1,3)`$, up to permutation. The first probe is proportional to $`(3-k_i)_i`$, so it has two equal nonzero components. The formula for $`F_1`$ prescribes the two types of second probe in the stated design.

For fixed probes write $`a_i,b_j`$ for their absolute Bloch components. The difference of the two transcript likelihoods is linear in $`\theta`$, since the quadratic terms cancel. Summing its absolute value over the sign reports gives

```math
F_2^{\mathrm{fixed}}(0)=\frac{\theta}{9}
\max_{\|a\|_2,\|b\|_2\le1,\ a_i,b_j\ge0}
\sum_{i,j}\max\{a_i,b_j\}.
```

To evaluate the maximum, choose in each cell which component contributes. If $`u_i`$ counts the choices of $`a_i`$ in row $`i`$ and $`z_j`$ the choices of $`b_j`$ in column $`j`$, the optimal linear form for this pattern is $`\|u\|_2+\|z\|_2`$. One can sort $`a`$ in decreasing order and $`b`$ in increasing order before selecting the larger component in each cell. The rows then choose their $`a_i`$ in a prefix of length $`u_i`$, with $`u_1\ge u_2\ge u_3`$. Conversely, every such prefix pattern bounds the maximum from below by optimizing its linear form. Hence it suffices to exhaust the 20 sorted triples and use $`z_j=3-\#\{i:u_i\ge j\}`$. The largest value is $`3+2\sqrt3`$, attained by the pairs of probes stated above. The [verifier](../verification/README.md#finite-shot-sign-decisions) uses rational enclosures of the square roots to certify the comparisons.

## The exact benchmark with full memory

This argument applies to the original $`n`$-qubit detector. A parameter-independent procedure can realize the detector given a single independent sign $`Y`$ of mean equal to the contrast. Draw $`P`$ uniformly, measure the ideal $`P`$ sign $`T`$ on the input, and return $`(P,TY)`$. The resulting measurement effect is the original one. The procedure also gives the same conditional state of any reference, since the input is discarded and the reference block is determined by the effect. Replacing every detector call this way expresses the outcome of any adaptive protocol as a parameter-independent processing of $`N`$ independent noise signs. Observing those signs gives an upper bound on success for every probe strategy.

With $`r=d`$, prepare a fresh maximally entangled probe and reference each call. After the detector discloses $`P`$, measure $`P^{\mathsf T}`$ on the reference. This recovers $`T`$ from the correlation, so multiplying by the reported sign gives $`Y`$. The exact error for equal priors is therefore

```math
\Pr(K\lt N/2)+\tfrac12\Pr(K=N/2),
\qquad K\sim\mathrm{Binomial}\left(N,\frac{1+\theta}{2}\right).
```

One retained qubit suffices for the qubit detector. Independence of the noise signs and the complete record are essential in this accounting. The comparison charges the same $`N`$ calls at either memory dimension and uses one new Bell pair per call for the full-memory design. For many-qubit probes, intermediate memory dimensions remain a separate optimization problem for this loss.

## The asymptotic exponent without a retained qubit

For a qubit with $`r=1`$, the Bhattacharyya coefficient of one action is

```math
b(v)=\frac13\sum_i\sqrt{1-\theta^2 v_i^2},
\qquad b_* = \frac{2+\sqrt{1-\theta^2}}3.
```

Minimization over the squared components on the unit simplex gives $`b_*`$ by concavity, and Pauli eigenstates attain it. Mixed probes cannot lower it because decreasing the norm increases the coefficient for a fixed direction. Repeating a minimizing probe and using the likelihood test gives error at most $`b_*^N/2`$.

To bound a causal policy, define the tilted conditional law $`q_v(i,s)=\sqrt{p_{+,v}(i,s)p_{-,v}(i,s)}/b(v)`$ at every branch. The conditional law is even in $`s`$. Under the resulting transcript law $`Q`$, the log-likelihood ratio $`L_N`$ is a martingale starting at zero. Set $`c_\theta=\tfrac12\log[(1+\theta)/(1-\theta)]`$. Orthogonality of martingale increments, each bounded in magnitude by $`2c_\theta`$, gives $`\mathbb E_Q|L_N|\le 2c_\theta\sqrt N`$.

For each transcript, the smaller likelihood equals their geometric mean times $`e^{-|L_N|/2}`$. The geometric mean is the probability under $`Q`$ times the product of the branch coefficients. This gives a lower bound for every causal policy. Combining it with the achievable upper bound gives the following bounds on the optimal causal error $`P_N^{\mathrm{causal}}`$.

```math
\frac{b_*^N}{2}\exp\!\big[-c_\theta\sqrt N\big]
\ \le\ P_N^{\mathrm{causal}}
\ \le\ \frac{b_*^N}{2}.
```

The lower bound uses $`b(v)\ge b_*`$ and Jensen's inequality for $`e^{-x/2}`$. Thus the exact asymptotic exponent is $`-\log b_*`$ for all continuous causal Bloch controls. This detector supports a strict causal improvement at two calls and a stationary optimum for the asymptotic exponent. The [controlled-sensing comparison](../references/RELATED_WORK.md#nitinawarat2013) records the established exponent result in the finite-control setting.

The same posterior recursion gives a finite-horizon procedure for the no-reference case. To certify a numerical approximation, restrict probes to a finite Euclidean $`\varepsilon`$-net of the unit sphere and evaluate the recursion. Rounding an optimal deterministic policy to this net, using its original action at each possible report history to choose the rounded action, changes each conditional report law by total variation at most $`\theta\varepsilon/(2\sqrt3)`$ under either hypothesis. Coupling the transcripts step by step bounds the success loss by $`N\theta\varepsilon/(2\sqrt3)`$. This bound concerns statistical approximation at fixed $`N`$ and imposes no efficiency claim about evaluating the tree.
