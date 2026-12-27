# From Watrous to the detector-memory law

[Learning route](README.md) · [Milestones](MILESTONES.md) · [Worked experiment](WORKED_EXAMPLE.md) · [Scientific model](../science/model.md)

## One source, with a specific bridge

The sole educational anchor is **John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018)**. The [author's page](https://cs.uwaterloo.ca/~watrous/TQI/) provides the personal-use manuscript and errata. The section numbering below follows its January 2018 pre-publication version, as checked against the [front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf). Link to that source rather than redistributing it.

The necessary foundations are finite-dimensional operators, states, channels, measurements, discrimination and relative entropy. The book supplies that language. This repository supplies the SLD calculation, the rank-constrained Pauli evaluation, the exact erasure experiment and the resource-constrained adaptive/statistical deductions. None of those project theorems is attributed to Watrous merely because it is our educational anchor.

| Preparation in Watrous | Purpose here | Project destination |
|---|---|---|
| Sections 1.1.2–1.1.3 | Positive operators, adjoints, spectral decompositions, norms and Schmidt structure | [Fisher quadratic form](../science/fisher_information.md) |
| Sections 1.2.1–1.2.2 | Convex mixtures, expectations and probabilities | [Estimator and concentration argument](../science/adaptive_calibration.md) |
| Sections 2.1.1–2.1.3 | Classical registers, quantum states, reductions and purifications | [Memory and classical history](../science/model.md) |
| Sections 2.2.1–2.2.3 | Completely positive trace-preserving maps and their representations | [Destructive detector as a channel](../science/model.md) |
| Sections 2.3.1–2.3.2 | POVMs, probabilities and classical-output measurements | [Detector and reference readout](../science/attaining_protocol.md) |
| Section 3.1.1 | Binary discrimination and trace-distance interpretation | [Estimation-to-testing reduction](../science/adaptive_calibration.md) |
| Section 3.3.1 | What ancillary access changes in a channel experiment | [Resource assumptions](../science/interpretation.md) |
| Sections 5.1–5.2, especially 5.2.3 | Classical/quantum relative entropy, convexity and data processing | [Reverse test and adaptive divergence](../science/relative_entropy.md) |

This is a selective route, not an assignment to read the entire book. The manuscript's section headings are navigation aids; the local derivations below identify what must be added.

## Notation and conventions

A column vector $`u`$ in the anchor becomes $`|u\rangle`$ here, and $`uv^*`$ becomes $`|u\rangle\langle v|`$. The adjoint $`A^*`$ is written $`A^\dagger`$. A state is a positive operator of trace one. The trace over the probe is $`\mathrm{Tr}_S`$, leaving the retained reference $`R`$.

The input space has dimension $`d=2^n`$, with integer $`n\geq1`$. Throughout, $`r`$ is an integer satisfying $`1\leq r\leq d`$, the contrast obeys $`|\theta|\lt1`$, and a statistical experiment uses a positive integer $`N`$ of charged detector calls. The integer $`r`$ is a Hilbert-space dimension, not a qubit count: $`r=2^k`$ corresponds to $`k`$ retained qubits. A Schmidt rank $`q`$ of a pure input satisfies $`q\leq r`$. All accessible retained coherent systems outside the current probe count jointly toward $`r`$, conditional on the classical history. An accessible purification is part of that memory budget, not an extra free register used to justify a proof.

We use the natural-log relative entropy

```math
D(\rho\Vert\sigma)
=\mathrm{Tr}[\rho(\ln\rho-\ln\sigma)].
```

When an entropic quantity in the anchor is expressed using base-two logarithms, multiply it by $`\ln2`$ to obtain this convention. It is finite only when the numerator's support is contained in the denominator's support. The classical convention is $`D(p\Vert q)=\sum_{x}p_x\ln(p_x/q_x)`$. Total variation is half the classical one-norm; quantum trace distance is half the trace norm. These factors matter in the testing proof.

## Bridge 1: a POVM is the complete accessible interface

For a known Pauli observable $`P`$, the two noisy effects would be $`(I\pm\theta P)/2`$. Here the apparatus also selects $`P`$ uniformly from all $`M=d^2-1`$ nonidentity Pauli strings. Its complete outcomes are pairs $`(P,s)`$, with

```math
E_{P,s}(\theta)=\frac{I+s\theta P}{2M}.
```

Positivity follows from the eigenvalues $`\pm1`$ of $`P`$. Summing the two signs gives $`I/M`$, so the label is uniform independently of the input. Summing every outcome gives $`I`$. The input is consumed, and the label is disclosed only afterward.

With a reference, the appropriate output is not just the probability of each label. It is a classical-quantum state whose blocks are unnormalized conditional reference states:

```math
\tau_\theta(\rho_{SR})
=\bigoplus_{P,s}\frac{\sigma_R+s\theta B_P}{2M},
```

```math
\sigma_R=\mathrm{Tr}_S\,\rho_{SR},
\qquad
B_P=\mathrm{Tr}_S[(P\otimes I_R)\rho_{SR}].
```

A block's trace is its outcome probability. The complete block-diagonal operator has trace one. Discarding the detector outcome leaves $`\sigma_R`$, independent of the detector action. At zero contrast the output is a uniform classical record tensored with that same marginal. These facts connect the measurement definitions in Chapter 2 to the eventual adaptive proof.

## Bridge 2: add the local Fisher-information language

For differentiable classical probabilities, Fisher information is

```math
F(\theta)=\sum_{x:p_x(\theta)>0}
\frac{[\partial_\theta p_x(\theta)]^2}{p_x(\theta)}.
```

It measures local sensitivity, not the error of an arbitrary finite-data estimator. A sign of mean $`\theta`$ has probabilities $`(1\pm\theta)/2`$ and Fisher information $`1/(1-\theta^2)`$.

For a differentiable state family, the symmetric logarithmic derivative $`L`$ solves $`(\rho L+L\rho)/2=\dot\rho`$. Its information is $`F_Q=\mathrm{Tr}(\rho L^2)`$. The canonical [Fisher page](../science/fisher_information.md) develops the equivalent quadratic form

```math
g_A(T,T)=
\sum_{a,b:\lambda_a+\lambda_b>0}
\frac{2|T_{ab}|^2}{\lambda_a+\lambda_b}.
```

Here the entries of the tangent $`T`$ are in an eigenbasis of $`A`$. This expression works for unnormalized blocks and includes support–kernel terms. For a fixed probe the detector tangent stays within the reference support; a parameter-dependent incoming state in an adaptive experiment can have additional off-diagonal tangent terms. The proof must retain them.

Convexity allows a pure-state calculation to bound mixed inputs without adding a physical purification. Pauli completeness then gives

```math
F(0)\leq\frac{dr-1}{d^2-1}=:c_r.
```

The finite-contrast extension uses an operator resolvent bound, not an assumption that the output blocks commute for arbitrary probes. It yields $`F(\theta)\leq c_r/(1-\theta^2)`$. A concrete construction, rather than the upper bound alone, establishes exact attainability.

## Bridge 3: compress a Pauli and obtain an erased sign

Choose $`r`$ computational strings and entangle their equally weighted superposition with an $`r`$-dimensional reference. After the detector announces $`P`$, measure the transposed compression $`Q_P`$ on the reference. In this construction its eigenvalues are only $`-1,0,+1`$: a Pauli pairs basis strings, and restricting the pairs either keeps an involution or leaves a zero block.

A zero outcome is an observed erasure. A nonzero outcome $`t`$ gives the corrected sign $`y=st`$. Summing the full output probabilities gives

```math
\Pr(Z=0)=1-c_r,
\qquad
\Pr(Z=\pm1)=\frac{c_r}{2}(1\pm\theta).
```

The probability of an informative call is $`c_r`$, independent of $`\theta`$. Every erased call is still charged. The compression transpose is operational: $`Y^{\mathsf T}=-Y`$, so an odd number of measured $`Y`$ factors needs a classical sign correction. The [worked example](WORKED_EXAMPLE.md) follows the experiment with two input qubits and one reference qubit.

For $`r=2^k`$, the preparation is just $`k`$ Bell pairs and $`n-k`$ fixed input qubits. The general integer-$`r`$ construction proves existence but does not supply an efficient arbitrary-subset encoder.

## Bridge 4: move from an entropy inequality to an adaptive converse

Define the natural-log divergence of a biased sign from a fair sign:

```math
h(\theta)=
\frac{(1+\theta)\ln(1+\theta)+(1-\theta)\ln(1-\theta)}2.
```

The erased-sign experiment has divergence $`c_rh(\theta)`$ against zero. To prove that no allowed probe does better, the [entropy page](../science/relative_entropy.md) adds a reverse-test argument to Chapter 5's data processing: a suitable classical preparation channel reproduces both states, so their quantum divergence cannot exceed that of the preparing distributions. Pauli compression and a positive-coefficient scalar expansion evaluate the resulting bound. The reverse-test method is an attributed research ingredient, not a new general entropy principle.

Later query inputs can differ between the two parameter hypotheses. One cannot reapply a same-input bound to those states without accounting for that difference. At zero, the detector has the product output $`u_X\otimes\eta_R`$. Its unchanged reference marginal gives

```math
D(\tau_\theta(\rho)\Vert\tau_0(\eta))
=D(\tau_\theta(\rho)\Vert\tau_0(\rho))
 +D(\rho_R\Vert\eta_R).
```

Partial-trace data processing bounds the second term by the incoming divergence. A query adds at most $`c_rh(\theta)`$. Conditioning on each classical history, averaging and telescoping proves the $`Nc_rh(\theta)`$ bound for arbitrary adaptive strategies. Independent erased-sign trials attain equality. The [adaptive page](../science/adaptive_calibration.md) attributes the inherited replacer-channel method and supplies the full support argument.

## Bridge 5: derive a global statistical statement

With $`N`$ independent trials, $`\mathbb E Z=c_r\theta`$ and $`\mathbb E Z^2=c_r`$. Therefore

```math
\widetilde\theta=\frac1{Nc_r}\sum_{i=1}^N Z_i,
\qquad
\mathrm{Var}(\widetilde\theta)
=\frac1{Nc_r}-\frac{\theta^2}{N}.
```

Clipping to a promised interval cannot increase squared error. The converse uses a different idea: accurate estimation at both zero and a small nonzero contrast would distinguish those hypotheses. Chapter 3 supplies the testing perspective; the local [Pinsker and two-point argument](../science/adaptive_calibration.md) combines it with the adaptive divergence bound. This yields matching minimax rates without assuming unbiasedness.

On $`[-a,a]`$, with $`0\lt a\lt1`$, the minimax mean-square error lies between $`1/32`$ and $`1`$ times $`\min\{a^2,1/(Nc_r)\}`$. Uniform high-confidence accuracy adds the factor $`\log(1/\delta)`$ in the stated nontrivial regime. An exact Fisher formula is not, by itself, a proof of either global assertion.

### Allocate information over distinct contrasts

The same input Fisher functional gives an all-contrast chain bound. In the output variational formula, group the two test operators for each setting as $`A_P+sC_P`$. The input-side mean test operator is $`V=\mathbb E_P V_P`$, where $`V_P=I\otimes A_P+\theta_P P\otimes C_P`$. The quadratic cost exceeds $`V^2`$ by the operator variance and by $`\mathbb E_P(1-\theta_P^2)I\otimes C_P^2`$. The nonnegative variance is what prevents an inherited parameter-dependent input from creating an extra Fisher increment. With one common contrast this yields exactly $`Nc_r/(1-\theta^2)`$ after $`N`$ calls. The same directional argument yields [the vector budget](../science/vector_calibration.md#information-budget-for-coherent-adaptive-reuse).

For a one-qubit probe and no memory, randomly select one of the three Pauli eigenbases before the detector acts. The informative setting matches with probability $`1/3`$, and the probability of an informative sign for any individual setting is $`1/9`$. A Bell pair instead makes every setting informative. For larger probes, a known random Clifford balances the computational-subset probe in precisely this way, attaining the normalized Fisher trace budget. For a fixed coordinate, the score is zero unless a useful sign for that label occurs; multiplying the sign by $`M/c_r`$ makes the unconditional score unbiased. This accounts for all trials. A uniform random sign prior in the vector model then turns the divergence against zero into a bound on how many independent coordinate signs can be learned, yielding the sharp average squared-error order. Watrous supplies the entropy and classical-record perspective; the [vector proof](../science/vector_calibration.md) supplies the detector-specific arguments.

### Protect every setting

Suppose three settings have separate unknown contrasts. Imagine each is either zero or $`3\epsilon`$. If every error is at most $`\epsilon`$, thresholding at $`3\epsilon/2`$ recovers the set of nonzero coordinates. Take the source with active set $`\{X,Y\}`$. Comparing it with $`\{X\}`$ removes the contrast on $`Y`$. Comparing it with $`\{Y\}`$ removes the contrast on $`X`$. Both comparisons use the same probe under $`\{X,Y\}`$, even if earlier reports influenced how we prepared it.

Now stand at the source $`\{X\}`$. Decoding $`\{X,Y\}`$ and decoding $`\{X,Z\}`$ are mutually exclusive mistakes. They share a combined probability of at most $`\delta`$. In a larger family there are many more such mistakes competing for the same allowance. The [confidence theorem](../science/vector_confidence.md#why-confidence-costs-a-logarithm) combines the two observations. Watrous [Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), Corollary 5.33 and Theorem 5.35, supplies joint convexity and data processing for relative entropy. The directed comparisons and the detector's common memory budget supply the logarithmic price.

For a physical example take a two-qubit probe with fifteen possible settings. Give three of them a small probability $`\beta`$ each and split the remaining mass equally over the other twelve.

- If the rare settings are $`ZI,IZ,ZZ`$, the state $`|00\rangle`$ is a positive eigenstate for all three. Every rare sign is useful.
- If the rare settings are $`XI,YI,ZI`$, their action is confined to the first qubit. With no reference, its Bloch coordinates have squared sum at most one, even if the two input qubits are entangled. Choosing a random Pauli eigenbasis makes one third of the visits to each rare label informative.
- Retain a qubit entangled with the first input qubit. Measure the transposed disclosed Pauli on the reference. The ideal sign can now be recovered for every rare label.

These are useful fractions for concrete probes. The [two-rate proof](../science/setting_rates.md) turns the corresponding information budgets into a bound on **all** adaptive procedures. It also accounts for every common label and every call spent waiting for a rare one.

### Six pairs and four reference blocks

Think of twelve blocks of eight input qubits each. The memory can hold the partners of all qubits on four blocks. A rare pair means every Pauli that acts nontrivially on exactly those two blocks. Each such label has its own unknown contrast and the same probability $`M^{-2}`$. The other settings share the remaining mass equally.

On blocks 1 through 4 there are six possible pairs. A placement on these four blocks covers all six. Now move the six pairs to disjoint locations, one pair on blocks 1 and 2, the next on 3 and 4, and so forth. Four blocks cover at most two pairs. Choosing two pairs uniformly makes each useful on one third of its visits. This triples the rare design cost. The optimal **query** cost is characterized up to universal factors, so the finite query ratio need not be three.

What if a receiver entangles the probe across all twelve blocks? Watrous [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), Section 1.1.2, Eqs. (1.127)–(1.134), lets us view a matrix as a vector with the same Hilbert–Schmidt length. Apply this to the square root of the probe state. Projecting a block and its mathematical copy onto the maximally entangled vector keeps exactly the identity component on that block. This is how the proof reads an average over Pauli settings from one random set of successes.

A pure zero block still has squared overlap $`1/D`$ with this test on its two copies. The set of successes can therefore be larger than the physical reference. The [conversion argument](../science/reference_placement.md#converting-the-random-set-into-a-placement) gives larger sets extra weight before reducing them to the permitted size. This pays for the chance of losing a complete pair in the reduction. Only the protocol's actual Bell partners count against the receiver's budget.

## Bridge 6: take a second shot

Watrous Section 3.1.1 connects equal-prior binary success to trace distance. For the detector with no retained reference, the two transcript states are diagonal, so this becomes total variation between two classical distributions. If the contrast is $`\pm\theta`$ with equal prior, prepare a qubit with Bloch vector $`(1,1,0)/\sqrt2`$ and consider the setting in the first report.

When the first report names $`Z`$, its sign is equally likely under the two contrasts. The posterior stays balanced. A probe with coordinates $`(1,1,1)/\sqrt3`$ then gives the same nonzero visibility under every second setting, which is optimal for that posterior. When the first setting is $`X`$ or $`Y`$, the first sign makes the posterior bias magnitude $`\theta/\sqrt2`$. An eigenstate then gives the strongest possible contrast on one setting. On the other settings the first sign still determines the guess. The [one-call posterior formula](../science/finite_shot_decisions.md#posterior-recursion) explains both choices and the [two-call calculation](../science/finite_shot_decisions.md#matching-the-two-optima) compares them with every fixed two-probe design.

With one retained qubit, measure the transposed Pauli on half of a Bell pair after the detector report. This recovers the ideal sign. Multiplying it by the reported sign gives the noise sign, from which the exact majority-vote error follows. Watrous supplies the discrimination and measurement language. The detector-specific proof supplies the physical noise-sign reduction.

## Integrate the scientific meaning

The memory law combines an interface restriction, a constructive experiment and a converse valid for arbitrary adaptive controls. Announcing the Pauli before preparation removes the memory penalty. Returning the probe, revealing internal detector records, or granting uncounted coherent storage also changes the model.

The [source comparison](../references/RELATED_WORK.md) credits prior depolarizing information formulas, ancillary detector calibration, Pauli-learning resource laws and replacer amortization. The contribution is their evaluated consequence in the stated destructive detector model, including its all-contrast adaptive frontier and charged-memory scalar and vector calibration guarantees. The [one-qubit counterexample](../science/single_parameter_counterexample.md) addresses a specific universal equality, not every claim in the cited detector-estimation work.

The final [milestones](MILESTONES.md) combine these ingredients and their boundaries. Understanding the project means being able to state the experiment, explain why retained memory helps, locate the proof steps and distinguish exact information frontiers from rate-optimal statistical performance.
