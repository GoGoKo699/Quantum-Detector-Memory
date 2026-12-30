# Learning the setting distribution

A single round of feedback from a label-only pilot matches the known-frequency call scale. At a common budget a blind fixed probe schedule can require a factor of order d more calls.

Use the [simultaneous contrast criterion](setting_rates.md) with no retained quantum reference, d a power of two, M = d²−1 and iid positive setting probabilities π unknown to the experimenter. Each label is revealed after that input is consumed. Write A = Aδ(π) for the known-law optimum defined there and wⱼ for mean squared Pauli expectation in a design. This is a statement at a fixed hard budget. Neither an oracle stopping rule nor a uniform guarantee at finite cost over arbitrarily small probabilities is assumed.

## Spend half the calls on labels

Take 2m calls. Send any probes on the first m and record the empirical label frequencies f. If a label never occurred, default to the balanced design. Otherwise minimize Aδ(f) and use an attaining design on the remaining fresh m calls. Estimate with the [weighted sign decoder](setting_rates.md). No pilot sign is needed. This optimization is a statistical prescription, with no claim of efficient design computation.

Assume m ≥ 128 A/ε². The probability that any fⱼ differs relatively by more than one half is at most

    2 Σ exp(−mπⱼ/12) ≤ 2δ⁴ ≤ δ/2.

Indeed wⱼ ≤ 1, and summing fourth powers gives at most the fourth power of the sum in the definition of A. On the good event Aδ(f) ≤ 2A. The fitted design then satisfies Σ exp(−3Aπⱼwⱼ) ≤ δ. Conditional on the pilot, the fresh decoder fails with probability at most 2 Σ exp(−mε²πⱼwⱼ/4) ≤ 2δ⁴. This proves the upper bound. Giving the law in advance can only help, so the known-rate converse gives the matching order.

## What feedback buys

A balanced pure-state design gives every coordinate wⱼ = 1/(d+1) by Pauli orthogonality and unitary invariance. Hence it needs at most order (d+1)A/ε² calls even without a pilot. For sharpness fix confidence, say δ = 1/10. Consider all assignments of probability d^(−5) to one exceptional label with the others equal. At a common budget, any preselected schedule, possibly randomized and correlated across calls, has a coordinate with expected average wⱼ ≤ (d−1)/M by purity. Make that coordinate rare. Comparing contrast zero there to 3ε with all others zero, the conditional sign divergence is at most 18ε² times the squared expectation there by the binary chi-square bound. Sum over probes, exposing the independent schedule seed, to get divergence at most 18Nε² d^(−5)/(d+1). The disjoint accuracy intervals require constant divergence by Pinsker. Thus uniform blind cost is Ω(d⁶/ε²).

In contrast, assign half the known design to an eigenstate of the exceptional Pauli and split the remainder equally among eigenstates of the other labels. The exceptional exponent per unit budget is at least d^(−5)/2. All other rates times sensitivities are at least c/d⁴. Thus A = O(d⁵) since d dominates log M. The pilot achieves this order without knowing the exception. For d = 4, a uniform design gives sensitivity 1/5 for each of fifteen Paulis. The half-weight design guarantees at least 1/2 for the rare setting before crediting any other probe. This finite illustration concerns sensitivity, not an exact call saving.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_learning_rates.py)

Run `python3 -B verification/check_learning_rates.py` from the root.
