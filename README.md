# Quantum Detector Memory

**How much quantum memory is needed to calibrate a detector that destroys the probe and returns only a classical record?**

This project determines an exact adaptive retained-memory information frontier and matching global estimation laws, for either one common unknown contrast or distinct unknown contrasts for every setting. The detector privately selects a fresh random Pauli measurement on each use and reveals the setting only after consuming the probe. If every setting must be accurate at once, the optimal cost includes a logarithm of the number of settings. When settings have unequal frequencies, **which observables are rare** can change that cost exponentially.

Let $`d=2^n`$ be the probe dimension and $`r\leq d`$ the dimension of all retained quantum systems during a call. The effects are

```math
E_{P,s}(\theta)=\frac{I+s\theta P}{2(d^2-1)},
\qquad P\ne I,\quad s\in\{-1,+1\},\quad |\theta|\lt1,
```

where $`P`$ ranges over Hermitian $`n`$-qubit Paulis. Define $`c_r=(dr-1)/(d^2-1)`$. For any hard budget of $`N`$ calls, the exact optimal Fisher information, including arbitrary coherent adaptation, is

```math
F_{N,r}^\star(\theta)=\frac{Nc_r}{1-\theta^2}.
```

For each integer $`r`$, one fixed input and a setting-conditioned reference measurement attain this simultaneously for every interior contrast. The resulting experiment is an observed erasure with probability $`1-c_r`$, followed on success by a Bernoulli sign of mean $`\theta`$.


**[Learning the setting distribution](science/learning-rates.md)** — A single round of feedback from a label-only pilot matches the known-frequency call scale. At a common budget a blind fixed probe schedule can require a factor of order d more calls.

## Principal results

| Question | Result | Read |
|---|---|---|
| How much one-use information can a reference retain? | Exact Fisher coefficient $`c_r`$ for all $`r`$ and interior contrasts | [Fisher frontier](science/fisher_information.md) |
| Is the frontier physically attainable? | Uniform entanglement over a computational subset; $`k`$ Bell pairs suffice when $`r=2^k`$ | [Construction and resources](science/attaining_protocol.md) |
| Can coherent adaptive reuse improve local information per call? | No: the bound adds exactly at every interior contrast | [Adaptive Fisher frontier](science/fisher_information.md#t2-exact-adaptive-fisher-information) |
| Can coherent adaptive reuse improve distinguishability from zero? | Exact maximum relative entropy $`Nc_rh(\theta)`$ after $`N`$ calls | [Entropy](science/relative_entropy.md) and [adaptive calibration](science/adaptive_calibration.md) |
| What is the global estimation cost? | Minimax mean-square error within a factor 32 of $`\min\{a^2,1/(Nc_r)\}`$ on $`[-a,a]`$ | [Finite-sample guarantees](science/adaptive_calibration.md) |
| What if all Pauli settings have independent unknown contrasts? | Exact weighted Fisher budget $`Nc_r`$ and minimax average per-coordinate MSE $`\Theta(\min\{a_0^2,M/(Nc_r)\})`$ | [Simultaneous calibration](science/vector_calibration.md) |
| Can every setting be accurate at once? | A matching logarithmic cost even against adaptive coherent strategies | [Simultaneous confidence](science/vector_confidence.md) |
| Do the frequencies alone determine the cost? | Identical frequencies can give exponentially different query counts without a reference | [Rare settings](science/setting_rates.md) |
| Where should a limited reference go? | Random Bell-pair placement is optimal in order for overlapping supports under explicit block-size conditions | [Placement theorem](science/reference_placement.md) |
| Can a first report improve the choice of a second probe? | Exact causal advantage for two-call contrast-sign testing with no retained qubit | [Finite-shot decisions](science/finite_shot_decisions.md) |
| Can one scalar detector parameter benefit from an ancilla? | A six-outcome qubit detector has an exact factor-three Fisher advantage | [Qubit counterexample](science/single_parameter_counterexample.md) |

Here $`h(\theta)=[(1+\theta)\log(1+\theta)+(1-\theta)\log(1-\theta)]/2`$ and logarithms are natural. The adaptive converses allow arbitrary parameter-independent controls, free classical history, mixed states, intermediate measurements and reference reuse.

With $`k`$ retained qubits, root-mean-square accuracy $`\epsilon`$ on a fixed interval containing zero requires and admits

```math
N_\epsilon
=\Theta\!\left(\frac{2^{2n}-1}{(2^{n+k}-1)\epsilon^2}\right)
=\Theta\!\left(\frac{2^{n-k}}{\epsilon^2}\right)
```

in the nontrivial small-error regime. Uniform high-confidence estimation adds a factor $`\log(1/\delta)`$; [explicit constants and ranges](science/adaptive_calibration.md) are provided.

## Calibrate every setting at once

With $`M=d^2-1`$ distinct contrasts $`\theta_P`$, every admissible adaptive strategy has

```math
\sum_P(1-\theta_P^2)J_{PP}^{(N)}\leq Nc_r.
```

Randomizing the existing probe with a known Clifford distributes this budget equally across the coordinates and attains the bound. To reach average per-coordinate root-mean-square error $`\epsilon`$ on a fixed cube containing zero, the optimal query order is

```math
N=\Theta\left(\frac{M}{c_r\epsilon^2}\right)
=\Theta\left(\frac{2^{3n-k}}{\epsilon^2}\right),
\qquad r=2^k.
```

The nontrivial small-error regime and the fixed cube $`[-a_0,a_0]^M`$, $`0\lt a_0\leq1/2`$, are specified in the [vector theorem and proof](science/vector_calibration.md).

### When every estimate must be accurate

For $`0\lt3\epsilon\le a_0\le1/2`$ and $`0\lt\delta\le1/4`$, require **every** error to be at most $`\epsilon`$ with probability at least $`1-\delta`$, uniformly on that cube. Under uniform labels the optimal hard call budget is

```math
N^\star_\infty=\Theta\!\left(
\frac{M}{c_r\epsilon^2}\log\frac M\delta\right).
```

Prepare the balanced probe on each call, keep useful signs under the disclosed label and return one mean per label, using zero for an empty tally. The [confidence proof](science/vector_confidence.md) shows why joint quantum processing cannot remove the logarithm. Every call counts, including erasures.

For a [nonuniform example](science/setting_rates.md), take even $`n`$ and give $`d-1`$ labels probability $`M^{-2}`$ each. Distribute the remaining mass equally. If the rare settings are the nonidentity $`Z`$ strings, an all-zero probe is informative for all of them. Assign those same frequencies to the full nonidentity Pauli family on the first half of the probe instead. Without a retained qubit, the optimal call count increases by a factor of order $`2^{n/2}`$. Retaining half as many qubits as the probe removes the gap in order. For arbitrary known positive rates, a [probe design formula](science/setting_rates.md#arbitrary-positive-rates-without-retained-qubits) gives the cost without retained qubits.

### When rare observables share blocks

Can the same memory serve several rare settings? Divide a 96-qubit probe into twelve blocks of eight qubits each and retain four blocks. If all six rare pairs lie among the same four blocks, one placement of Bell pairs covers all six. If the six pairs are disjoint, one placement covers at most two. Randomly selecting two of those pairs gives each the same chance of coverage.

The [placement theorem](science/reference_placement.md) turns this counting problem into a call bound even against coherent feedback. It allows any graph of rare pairs when the block dimension is at least the square of the block count. Each rare support can have its own known per-label rate up to $`1/M`$, equal across the Paulis on that support. The remaining labels split the residual probability equally. Larger supports admit a related bound with a stronger dimension condition.

At a fixed block size of twelve qubits, two detectors with the **same list of label frequencies and the same rare support sizes** can still have [exponentially different optimal call counts](science/reference_placement.md#an-exponential-gap-at-fixed-block-size). Both retain two thirds as many qubits as the probe. The exact exponent remains open.

## Two calls can favor feedback

For a qubit detector with equally likely contrasts $`+\theta`$ and $`-\theta`$, $`0\lt\theta\lt1`$, a causal choice of the second probe improves the best fixed two-call success probability by $`\theta(2\sqrt2-1-\sqrt3)/18`$ without retaining a qubit. Repeating a Pauli eigenstate reaches the optimal asymptotic error exponent. With a full retained reference, each call reveals one independent detector noise sign, and majority voting attains the exact error at any budget. See the [proof and probe choices](science/finite_shot_decisions.md).

## Read the science

Start with the [model, assumptions and exact claims](science/model.md), then the [attaining protocol](science/attaining_protocol.md). Specialists can go directly to the [Fisher proof](science/fisher_information.md), [relative-entropy proof](science/relative_entropy.md), [adaptive minimax argument](science/adaptive_calibration.md), or [simultaneous contrast calibration](science/vector_calibration.md).

The [interpretation](science/interpretation.md) explains why disclosure timing matters and compares the result with depolarizing-channel estimation. The [related-work account](references/RELATED_WORK.md) and [structured bibliography](references/references.bib) credit the inherited local Schmidt form, ancillary calibration, Pauli-learning memory tradeoffs and channel-estimation and replacer-amortization methods. The [LLM reading guide](llms.txt) maps questions to their authoritative files.

The detector-specific results rely on the order of disclosure and the dimension of the entire retained reference. Generic ancillary advantage, the zero-contrast rank numerator and exponential memory tradeoffs have established precedents.

## Learn the project

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [learning entrypoint](learning/README.md) connects its foundations to this detector model without assigning additional textbooks.

| Route | What it provides |
|---|---|
| [Two-qubit worked experiment](learning/WORKED_EXAMPLE.md) | Probe preparation, all fifteen settings, observed erasures, the Y-sign correction and a complete estimator |
| [Watrous-to-project bridge](learning/WATROUS_BRIDGE.md) | Verified source sections, notation and log conventions, and the locally supplied Fisher, entropy and statistical arguments |
| [Thirty-milestone map](learning/MILESTONES.md) | Twelve background milestones and eighteen narrative milestones, with understanding targets, dependencies and canonical proof pointers |

The map is learner independent. It separates local Fisher information, global relative-entropy bounds and minimax rates; the scientific pages above remain the authoritative proofs.

## Reproduce the finite checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
python3 verification/run_all.py --placement-only  # focused check
```

The [verification guide](verification/README.md) documents the actual matrix checks, deterministic cases, expected tolerances and scope. These corroborate finite-dimensional calculations; the universal adaptive and minimax statements rest on the written proofs.

## Scope that matters

The setting is disclosed after preparation. Every accessible retained coherent register, future entangled probe and purification counts in $`r`$. Preparation and reference readout are trusted; detector calls are independent. Query budgets count failures and are worst-case budgets. The explicit powers-of-two implementation uses local gates and measurements; efficient arbitrary-$`r`$ encoding is not asserted.

The exact adaptive Fisher optimum holds at interior scalar contrasts. The global scalar and vector minimax laws concern intervals and cubes containing zero. The vector guarantees distinguish average squared error from a single confidence event for all settings. The nonuniform analysis assumes known positive rates and independent draws. The exact two-call no-reference result concerns a one-qubit detector and a known contrast magnitude. Returning the quantum probe or revealing the setting before preparation changes the resource model.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
