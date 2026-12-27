# Why the choice of rare settings matters

[Confidence theorem](vector_confidence.md) · [Balanced probe](vector_calibration.md#attainment-with-randomized-reference-correlations) · [Physical interpretation](interpretation.md)

Two detectors can choose settings with the same list of probabilities and still require exponentially different numbers of calibration calls. The difference is whether a single preparation can recover the detector noise sign on **every** rare visit. A quantum reference can remove this difference.

## Two assignments of the same probabilities

Keep the [simultaneous accuracy criterion and memory budget](vector_confidence.md#guarantee-and-query-cost), including $`0\lt3\epsilon\le a_0\le1/2`$ and $`0\lt\delta\le1/4`$. Let $`n=2m`$ with $`m\ge1`$, put $`T=2^m`$, and write $`d=T^2`$, $`M=d^2-1`$. Give $`L=d-1`$ settings a known probability $`\beta`$ each, and the rest probability $`\gamma`$ each, where

```math
0\lt\beta\le1/M,\qquad
\gamma=\frac{1-L\beta}{M-L}.
```

The detector discloses the setting only after consuming the probe. Its probability assignment is known before the experiment. The useful fraction below is the chance that the specified protocol recovers a sign with the true contrast as its mean, given a particular rare label.

| Assignment | The rare family | Useful fraction $`b`$ |
|---|---|---|
| A | All nonidentity strings of $`I`$ and $`Z`$ on the full probe | $`1`$ |
| B | All nonidentity Paulis on the first $`m`$ qubits, tensored with identity on the last $`m`$ | $`(T\min(T,r)-1)/L`$ |

**Two-rate theorem.** Define the call scales without their common accuracy factor by

```math
C=\frac M{c_r}\log\frac M\delta,\qquad
R=\frac{1}{\beta b}\log\frac L\delta.
```

For either assignment and every integer $`1\le r\le d`$,

```math
N^\star_\infty=\Theta\!\left(
\frac{\max\{C,R\}}{\epsilon^2}\right).
```

### Converse

Apply the [designated-label bound](vector_confidence.md#why-confidence-costs-a-logarithm) first to all settings. The largest rate satisfies $`1/M\le\gamma\le2/M`$ because $`L\le M/2`$. The collective divergence budget in units of $`h(3\epsilon)`$ is at most $`dr-1`$, giving the lower bound $`C/(288\epsilon^2)`$.

Apply that bound again using just the $`L`$ rare settings. In A, each conditional divergence is at most $`h(3\epsilon)`$, so the budget is at most $`L`$ units. In B the spectator qubits do not appear in the rare-label effects. Tracing them out gives a possibly mixed state of a $`T`$-dimensional probe and the same retained memory. This reduction preserves every conditional sign-and-memory output for a rare label. Each pure component of the reduced state has Schmidt rank at most $`\min(T,r)`$. The [compression bound](vector_confidence.md#the-cost-of-removing-one-contrast) on that factor therefore gives at most $`T\min(T,r)-1`$ units, even when the original probe entangles both halves. In both assignments the bound is $`Lb`$ units and each rare probability is $`\beta`$. This proves the lower bound $`R/(144\epsilon^2)`$.

### Protocol

Split a predetermined budget into two independent runs. Count every call, including a common label during the rare-setting run and a rare label during the common-setting run.

1. For common labels, use the [balanced protocol](vector_confidence.md#protocol-and-failure-probability) on the full space. Each common coordinate produces a useful sign with probability $`\gamma c_r\ge c_r/M`$ per call.
2. For the rare labels in A, prepare the all-zero computational state. Every rare observable has that state as a positive eigenstate. Keep the detector sign directly.
3. For the rare labels in B, use the balanced protocol on the first half with reference dimension $`\min(T,r)`$ and fixed zeros on the remaining inputs. Each rare label now yields an informative sign with conditional probability $`b`$. At $`r\ge T`$, one Bell pair per active qubit suffices to reach one.

Only one of steps 2 and 3 is used. Each rare coordinate is informative with probability $`\beta b`$ per call of that run. Use the mean of each coordinate's useful signs, report zero when the count vanishes and clip to the promised interval. By the [binomial confidence bound](vector_confidence.md#protocol-and-failure-probability), the following run lengths each give failure at most $`\delta/2`$ on their own family.

```math
\begin{aligned}
N_{\rm common}&=\left\lceil
 \frac{4M}{c_r\epsilon^2}\log\frac{4M}{\delta}
 \right\rceil,\\
N_{\rm rare}&=\left\lceil
 \frac{4}{\beta b\epsilon^2}\log\frac{4L}{\delta}
 \right\rceil.
\end{aligned}
```

Their sum has the stated order. Both preparations can reuse the same memory. The reference requirement peaks at $`r`$, and the [implementation qualifications](attaining_protocol.md) of the balanced experiment still apply.

### The separation

Choose $`\beta=M^{-2}`$. Since $`M c_r=dr-1\ge L`$ and $`\log(M/\delta)\le2\log(L/\delta)`$, the rare term dominates in both assignments. Thus

```math
\frac{N^\star_{\infty,B}}{N^\star_{\infty,A}}
=\Theta\!\left(\max\{1,T/r\}\right).
```

With no retained qubit, assignment B costs a factor of order $`2^{n/2}`$ more. With $`m`$ retained qubits, the costs agree in order. Both assignments allow the same contrast cube, the same probabilities up to relabeling and the same hard-call convention. The theorem compares optimal query orders. Exact finite-sample constants may differ.

## Arbitrary positive rates without retained qubits

For $`r=1`$, a single design optimization gives the query order for **every** known probability vector with positive entries. Let $`\mu`$ range over distributions of probe states, recording which state was prepared. Its sensitivity on coordinate $`j`$ is

```math
w_j(\mu)=\mathbb E_{\rho\sim\mu}
   \bigl(\mathrm{Tr}(\rho P_j)\bigr)^2.
```

Let $`A_\delta(\pi)`$ be the infimum of $`u\ge0`$ for which some design $`\mu`$ satisfies

```math
\sum_j e^{-u\pi_j w_j(\mu)}\le\delta.
```

Then $`N^\star_\infty=\Theta(A_\delta(\pi)/\epsilon^2)`$ with universal constants. The design can put weight on a separate eigenstate for each label, so the infimum is finite. Its attainable vectors form the convex hull of a compact subset of $`\mathbb R^M`$. By Carathéodory's theorem, at most $`M+1`$ preparation choices suffice to represent any such vector. The estimator needs the chosen preparation and its expectation for the disclosed label on each call. Finding an optimal design efficiently and implementing these computations are separate questions.

### A fixed design suffices

Draw probes independently from a feasible design and record each state $`\rho_i`$, label $`J_i`$ and sign $`s_i`$. Set

```math
m_{ij}=\mathbf 1_{\{J_i=j\}}\mathrm{Tr}(\rho_i P_j),
\qquad H_j=\sum_i m_{ij}^2.
```

Estimate $`\theta_j`$ by $`\sum_i m_{ij}s_i/H_j`$ for $`H_j\gt0`$ and zero otherwise, then clip. Conditional on the probes and labels, the terms $`m_{ij}s_i`$ are independent with means $`\theta_j m_{ij}^2`$ and ranges of length $`2|m_{ij}|`$. Hoeffding's inequality bounds failure at coordinate $`j`$ by $`2e^{-\epsilon^2 H_j/2}`$, also a valid bound when $`H_j=0`$.

For $`0\le z\le1`$, convexity gives $`e^{-\epsilon^2 z/2}\le1-z(1-e^{-\epsilon^2/2})`$. Average each factor with $`z=m_{ij}^2`$, whose mean is $`\pi_j w_j(\mu)`$. The unconditional bound becomes $`2e^{-N\epsilon^2\pi_j w_j(\mu)/4}`$. Taking $`N=\lceil8u/\epsilon^2\rceil`$ makes the sum at most $`2\delta^2\le\delta`$.

### Why classical feedback cannot improve this order

Use the [same directed comparisons](vector_confidence.md#the-cost-of-removing-one-contrast) with $`t=3\epsilon`$, now over **all** subsets. Let $`\widehat S`$ be the threshold decoder. For each coordinate define

```math
q_j=\mathbb E_{S:\,j\notin S}
  \mathbb P_S\{\widehat S=S\cup\{j\}\},
```

averaging uniformly over subsets without $`j`$. Each $`q_j\le\delta`$. The sum is at most $`2\delta`$, because averaging over all subsets first incurs a factor two to condition on absence, and the erroneous additions from any one source are disjoint.

Build a single design $`\mu`$ from the adaptive procedure by choosing uniformly a source subset and a call index, then drawing the actual probe at that time under the selected source's histories. Include any internal classical randomization. This design is a mathematical mixture used to prove existence. With no retained quantum memory,

```math
g_j(\rho)=h(t\,\mathrm{Tr}(\rho P_j))
\le h(t)\bigl(\mathrm{Tr}(\rho P_j)\bigr)^2.
```

Average each directed comparison over sources containing $`j`$. Conditioning on membership costs at most a factor two for a nonnegative quantity. Data processing for correct support decoding and joint convexity as in the [confidence proof](vector_confidence.md#why-confidence-costs-a-logarithm) give

```math
\begin{aligned}
2N\pi_j w_j(\mu) h(t)
&\ge\mathrm{kl}(1-\delta\Vert q_j)\\
&\ge\tfrac14\log(1/q_j).
\end{aligned}
```

Finite divergence forces $`q_j\gt0`$. Taking $`u=16Nh(t)`$ gives $`\sum_j e^{-u\pi_j w_j(\mu)}\le\sum_j q_j^2\le2\delta^2`$. Since $`h(t)\le9\epsilon^2`$, this proves the converse.

At full memory $`r=d`$, replace all the weights by one in the feasibility condition and omit the probe design optimization. The resulting infimum again gives the query order after dividing by $`\epsilon^2`$. The converse uses $`g_j\le h(t)`$ in the last argument. A full Bell reference supplies a useful sign whenever its label appears. For intermediate memory, [reference placement](reference_placement.md) gives a design law when the frequencies are specified by overlapping block supports under dimension conditions. A general characterization for arbitrary label rates and intermediate retained dimension remains open.
