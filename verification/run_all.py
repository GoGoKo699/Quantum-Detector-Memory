#!/usr/bin/env python3
"""Finite numerical checks of the Pauli detector memory frontiers.

The detector outputs and their tangents are built from POVM effects and partial
traces. SLD information and Umegaki relative entropy are evaluated by matrix
diagonalization. These checks corroborate the analytical proofs; they do not
establish an untested dimension, asymptotic limit, or universal theorem.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
from pathlib import Path

import numpy as np


SEED = 20261030
THETAS = (0.0, 0.2, -0.6, 0.9)
ATOL = 3e-9
RTOL = 3e-9
MATRIX_TOL = 2e-11
EIGENVALUE_TOL = 1e-12
FD_STEP = 1e-5
FD_TOL = 3e-8

SINGLE_PAULIS = (
    np.eye(2, dtype=complex),
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.diag([1, -1]).astype(complex),
)


class Checks:
    def __init__(self) -> None:
        self.maxima: dict[str, float] = {}
        self.counts: dict[str, int] = {}

    def count(self, name: str, increment: int = 1) -> None:
        self.counts[name] = self.counts.get(name, 0) + increment

    def maximum(self, name: str, value: float) -> None:
        self.maxima[name] = max(self.maxima.get(name, -float("inf")), float(value))

    def close(self, name: str, actual, expected, *, tolerance: float | None = None) -> None:
        a, b = np.asarray(actual), np.asarray(expected)
        error = float(np.max(np.abs(a - b)))
        scale = max(float(np.max(np.abs(a))), float(np.max(np.abs(b))))
        limit = ATOL + RTOL * scale if tolerance is None else tolerance
        self.maximum(name, error)
        if not np.isfinite(error) or error > limit:
            raise AssertionError(f"{name}: error {error:.6g} exceeds {limit:.6g}")

    def bounded(self, name: str, actual: float, upper: float) -> None:
        excess = float(actual - upper)
        self.maximum(name, excess)
        if not np.isfinite(actual) or excess > ATOL + RTOL * abs(upper):
            raise AssertionError(f"{name}: {actual:.12g} exceeds {upper:.12g}")


def hermitian(a: np.ndarray) -> np.ndarray:
    if np.max(np.abs(a - a.conj().T)) > MATRIX_TOL:
        raise AssertionError("Non-Hermitian matrix in a state or tangent")
    return (a + a.conj().T) / 2


def positive_eigh(a: np.ndarray):
    values, vectors = np.linalg.eigh(hermitian(a))
    if values.min(initial=0.0) < -MATRIX_TOL:
        raise AssertionError("A purported positive operator has a negative eigenvalue")
    return np.maximum(values, 0.0), vectors


def sld(a: np.ndarray, tangent: np.ndarray) -> float:
    """Unnormalized SLD form, including support--kernel cross terms."""
    values, vectors = positive_eigh(a)
    t = vectors.conj().T @ hermitian(tangent) @ vectors
    denominators = values[:, None] + values[None, :]
    keep = denominators > EIGENVALUE_TOL
    if np.max(np.abs(t[~keep]), initial=0.0) > MATRIX_TOL:
        raise AssertionError("Tangent has an incompatible kernel--kernel component")
    return float(np.sum(2 * np.abs(t[keep]) ** 2 / denominators[keep]).real)


def relative_entropy(a: np.ndarray, b: np.ndarray) -> float:
    """Tr A(log A-log B), with a checked support condition."""
    av, _ = positive_eigh(a)
    bv, bu = positive_eigh(b)
    support = bv > EIGENVALUE_TOL
    projection = bu[:, support] @ bu[:, support].conj().T
    if np.max(np.abs(a - projection @ a @ projection)) > MATRIX_TOL:
        raise AssertionError("Relative-entropy numerator leaves the reference support")
    logb = (bu[:, support] * np.log(bv[support])) @ bu[:, support].conj().T
    nonzero = av > EIGENVALUE_TOL
    first = np.sum(av[nonzero] * np.log(av[nonzero]))
    return float((first - np.trace(a @ logb)).real)


def pauli_family(n: int):
    labels, matrices = [], []
    for label in itertools.product(range(4), repeat=n):
        if not any(label):
            continue
        p = np.ones((1, 1), dtype=complex)
        for symbol in label:
            p = np.kron(p, SINGLE_PAULIS[symbol])
        labels.append(label)
        matrices.append(p)
    return labels, np.stack(matrices)


def effects(paulis: np.ndarray, theta: float):
    """Outcome order: P first, then sign -1, +1."""
    m, d, _ = paulis.shape
    signs = np.array([-1.0, 1.0])
    derivatives = (paulis[:, None] * signs[None, :, None, None] / (2 * m)).reshape(
        2 * m, d, d
    )
    operators = np.eye(d)[None] / (2 * m) + theta * derivatives
    return operators, derivatives


def apply_effects(operators: np.ndarray, state: np.ndarray, d: int, r: int):
    """Tr_S[(E_x tensor I) state] from the matrix entries of E_x."""
    tensor = state.reshape(d, r, d, r)
    return np.einsum("xba,arbs->xrs", operators, tensor, optimize=True)


def memory_marginal(state: np.ndarray, d: int, r: int):
    return np.trace(state.reshape(d, r, d, r), axis1=0, axis2=2)


def pure_state(rng: np.random.Generator, dimension: int):
    vector = rng.normal(size=dimension) + 1j * rng.normal(size=dimension)
    vector /= np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def mixed_state(rng: np.random.Generator, dimension: int):
    a = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension))
    state = a @ a.conj().T
    return state / np.trace(state)


def subset_state(d: int, subset: np.ndarray):
    r = len(subset)
    v = np.zeros((d, r), dtype=complex)
    v[subset, np.arange(r)] = 1 / np.sqrt(r)
    vector = v.reshape(-1)
    return np.outer(vector, vector.conj())


def random_unitary(rng: np.random.Generator, dimension: int):
    a = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension))
    q, triangular = np.linalg.qr(a)
    diagonal = np.diag(triangular)
    phases = diagonal / np.abs(diagonal)
    return q * phases.conj()


def h(theta: float) -> float:
    return float(((1 + theta) * np.log1p(theta) + (1 - theta) * np.log1p(-theta)) / 2)


def c_value(d: int, r: int) -> float:
    return (d * r - 1) / (d * d - 1)


def block_diagonal(blocks: np.ndarray):
    number, r, _ = blocks.shape
    result = np.zeros((number * r, number * r), dtype=complex)
    for index, block in enumerate(blocks):
        result[index * r : (index + 1) * r, index * r : (index + 1) * r] = block
    return result


def metrics(state: np.ndarray, d: int, r: int, paulis: np.ndarray, theta: float):
    operators, derivatives = effects(paulis, theta)
    zero_operators, _ = effects(paulis, 0.0)
    outputs = apply_effects(operators, state, d, r)
    tangents = apply_effects(derivatives, state, d, r)
    references = apply_effects(zero_operators, state, d, r)
    fisher = sum(sld(a, t) for a, t in zip(outputs, tangents))
    divergence = sum(relative_entropy(a, b) for a, b in zip(outputs, references))
    return float(fisher), float(divergence), outputs, tangents, references


def check_primitives(checks: Checks, rng: np.random.Generator):
    d = r = 2
    _, ps = pauli_family(1)
    state = pure_state(rng, d * r)
    operators, _ = effects(ps, 0.37)
    outputs = apply_effects(operators, state, d, r)
    brute = []
    for operator in operators:
        product = np.kron(operator, np.eye(r)) @ state
        brute.append(np.trace(product.reshape(d, r, d, r), axis1=0, axis2=2))
    checks.close("partial_trace_vs_kronecker_error", outputs, np.stack(brute))
    f, divergence, outputs, tangents, references = metrics(state, d, r, ps, 0.37)
    checks.close("block_sld_vs_full_matrix_error", f, sld(block_diagonal(outputs), block_diagonal(tangents)))
    checks.close("block_entropy_vs_full_matrix_error", divergence,
                 relative_entropy(block_diagonal(outputs), block_diagonal(references)))
    # |psi(theta)> proportional to |0>+theta|1>: off-support first derivative.
    checks.close("sld_support_kernel_tangent_error", sld(np.diag([1.0, 0.0]), SINGLE_PAULIS[1]), 4.0)
    checks.count("independent_matrix_diagnostics", 4)


def check_readout(checks: Checks, subset, outputs, paulis, theta, d, r):
    probabilities = np.zeros(3)  # erasure, y=+1, y=-1
    for index, p in enumerate(paulis):
        compression = p[np.ix_(subset, subset)].T
        eigenvalues, eigenvectors = np.linalg.eigh(compression)
        rounded = np.rint(eigenvalues)
        checks.close("compressed_pauli_three_point_spectrum_error", eigenvalues, rounded)
        if np.max(np.abs(rounded)) > 1:
            raise AssertionError("Compressed Pauli left {-1,0,1}")
        for sign_index, sign in enumerate((-1, 1)):
            block = outputs[2 * index + sign_index]
            weights = np.diag(eigenvectors.conj().T @ block @ eigenvectors).real
            for t, weight in zip(rounded.astype(int), weights):
                target = 0 if t == 0 else (1 if sign * t == 1 else 2)
                probabilities[target] += weight
    c = c_value(d, r)
    checks.close("erasure_coin_distribution_error", probabilities,
                 [1 - c, c * (1 + theta) / 2, c * (1 - theta) / 2])
    checks.count("explicit_ancilla_readouts")


def check_fixed_inputs(checks: Checks, rng: np.random.Generator):
    for n in (1, 2, 3):
        d = 2**n
        _, ps = pauli_family(n)
        permutation = (3 * np.arange(d) + 1) % d
        for r in range(1, d + 1):
            c = c_value(d, r)
            for subset in (np.arange(r), permutation[:r]):
                state = subset_state(d, subset)
                checks.count("subset_state_families")
                for theta in THETAS:
                    f, divergence, outputs, _, _ = metrics(state, d, r, ps, theta)
                    checks.close("subset_sld_frontier_error", f, c / (1 - theta * theta))
                    checks.close("subset_entropy_frontier_error", divergence, c * h(theta))
                    checks.close("complete_output_trace_error", np.trace(outputs, axis1=1, axis2=2).sum(), 1)
                    checks.close("retained_marginal_error", outputs.sum(axis=0), memory_marginal(state, d, r))
                    check_readout(checks, subset, outputs, ps, theta, d, r)
                    checks.count("subset_parameter_points")
            for _ in range(3):
                families = [
                    ("random_pure_families", pure_state(rng, d * r)),
                    ("random_mixed_families", mixed_state(rng, d * r)),
                ]
                if r > 1:
                    q = r - 1
                    small = mixed_state(rng, d * q)
                    embedded = np.zeros((d, r, d, r), dtype=complex)
                    embedded[:, :q, :, :q] = small.reshape(d, q, d, q)
                    families.append(("rank_deficient_memory_families", embedded.reshape(d * r, d * r)))
                for category, state in families:
                    checks.count(category)
                    f0 = metrics(state, d, r, ps, 0.0)[0]
                    for theta in THETAS:
                        f, divergence, _, _, _ = metrics(state, d, r, ps, theta)
                        checks.bounded("random_sld_bound_excess", f, c / (1 - theta * theta))
                        checks.bounded("random_entropy_bound_excess", divergence, c * h(theta))
                        checks.bounded("nonzero_parameter_sld_bound_excess", f, f0 / (1 - theta * theta))
                        checks.bounded("relative_entropy_negativity", -divergence, 0.0)
                        checks.count("random_parameter_points")


def check_transpose_and_qubit_caveat(checks: Checks):
    for n, target in ((1, (2,)), (2, (2, 3)), (2, (2, 2))):
        d = 2**n
        labels, ps = pauli_family(n)
        state = subset_state(d, np.arange(d))
        theta = 0.43
        outputs = metrics(state, d, d, ps, theta)[2]
        index = labels.index(target)
        p = ps[index]
        correct = sum(sign * np.trace(p.T @ outputs[2 * index + j]).real
                      for j, sign in enumerate((-1, 1))) * len(ps)
        uncorrected = sum(sign * np.trace(p @ outputs[2 * index + j]).real
                          for j, sign in enumerate((-1, 1))) * len(ps)
        transpose_sign = (-1) ** target.count(2)
        checks.close("y_transpose_corrected_correlation_error", correct, theta)
        checks.close("y_transpose_uncorrected_sign_error", uncorrected, transpose_sign * theta)
        checks.count("explicit_y_transpose_cases")
    _, ps = pauli_family(1)
    balanced = (SINGLE_PAULIS[0] + sum(SINGLE_PAULIS[1:]) / np.sqrt(3)) / 2
    stabilizer = np.diag([1.0, 0.0])
    theta = 0.4
    tvs = []
    for state, expected_f, expected_tv in (
        (balanced, 1 / (3 * (1 - theta * theta / 3)), abs(theta) / (2 * np.sqrt(3))),
        (stabilizer, 1 / (3 * (1 - theta * theta)), abs(theta) / 6),
    ):
        f, _, outputs, _, references = metrics(state, 2, 1, ps, theta)
        tv = float(np.sum(np.abs(outputs[:, 0, 0] - references[:, 0, 0])) / 2)
        checks.close("qubit_caveat_sld_error", f, expected_f)
        checks.close("qubit_caveat_total_variation_error", tv, expected_tv)
        tvs.append(tv)
    if not tvs[0] > tvs[1] + 1e-3:
        raise AssertionError("The stated finite-sample decision caveat was not reproduced")
    checks.count("qubit_decision_caveat_inputs", 2)


def check_increment(checks, state, tangent, d, r, ps, category):
    zero_effects, derivatives = effects(ps, 0.0)
    outputs = apply_effects(zero_effects, state, d, r)
    intrinsic_tangents = apply_effects(derivatives, state, d, r)
    output_tangents = intrinsic_tangents + apply_effects(zero_effects, tangent, d, r)
    actual = sum(sld(a, t) for a, t in zip(outputs, output_tangents))
    sigma = memory_marginal(state, d, r)
    sigma_dot = memory_marginal(tangent, d, r)
    intrinsic = sum(sld(a, t) for a, t in zip(outputs, intrinsic_tangents))
    expected = sld(sigma, sigma_dot) + intrinsic
    checks.close("adaptive_zero_point_cancellation_error", actual, expected)
    checks.bounded("adaptive_single_query_increment_excess", actual - sld(state, tangent), c_value(d, r))
    checks.count(category)


def check_physical_incoming_families(checks: Checks, rng: np.random.Generator):
    for n in (1, 2, 3):
        d = 2**n
        _, ps = pauli_family(n)
        zero_effects, derivatives = effects(ps, 0.0)
        # A real preceding detector call on |0>, followed by a fixed
        # measure-and-prepare channel. Its classical outcome is then discarded.
        previous_input = np.zeros((d, d), dtype=complex)
        previous_input[0, 0] = 1
        weights = apply_effects(zero_effects, previous_input, d, 1)[:, 0, 0].real
        weight_dots = apply_effects(derivatives, previous_input, d, 1)[:, 0, 0].real
        for r in range(1, d + 1):
            prepared = [pure_state(rng, d * r) for _ in range(min(5, d * r))]
            state = np.zeros((d * r, d * r), dtype=complex)
            tangent = np.zeros_like(state)
            for j, (weight, weight_dot) in enumerate(zip(weights, weight_dots)):
                state += weight * prepared[j % len(prepared)]
                tangent += weight_dot * prepared[j % len(prepared)]
            check_increment(checks, state, tangent, d, r, ps, "physical_measure_prepare_families")
            # A preceding entangled query, a specified recorded outcome, then
            # append a fresh |0> probe and apply a fixed joint unitary.
            subset = ((3 * np.arange(d) + 1) % d)[:r]
            previous = subset_state(d, subset)
            unitary = random_unitary(rng, d * r)
            outcome = 1  # P=I...IX, s=+1 in the Pauli enumeration.

            def incoming(theta):
                es, _ = effects(ps, theta)
                block = apply_effects(es, previous, d, r)[outcome]
                conditional = block / np.trace(block)
                return unitary @ np.kron(previous_input, conditional) @ unitary.conj().T

            first = apply_effects(zero_effects, previous, d, r)[outcome]
            first_dot = apply_effects(derivatives, previous, d, r)[outcome]
            probability = np.trace(first).real
            probability_dot = np.trace(first_dot).real
            conditional_dot = first_dot / probability - first * probability_dot / probability**2
            state = incoming(0.0)
            tangent = unitary @ np.kron(previous_input, conditional_dot) @ unitary.conj().T
            finite_difference = (incoming(FD_STEP) - incoming(-FD_STEP)) / (2 * FD_STEP)
            checks.close("physical_family_derivative_error", tangent, finite_difference, tolerance=FD_TOL)
            check_increment(checks, state, tangent, d, r, ps, "physical_retained_memory_families")


def check_two_query_protocols(checks: Checks, rng: np.random.Generator):
    for n, r in ((1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (2, 4)):
        d = 2**n
        _, ps = pauli_family(n)
        es, ds = effects(ps, 0.0)
        initial = subset_state(d, ((3 * np.arange(d) + 1) % d)[:r])
        first = apply_effects(es, initial, d, r)
        first_dot = apply_effects(ds, initial, d, r)
        units = [random_unitary(rng, d * r) for _ in range(3)]
        fresh = np.zeros((d, d), dtype=complex)
        fresh[0, 0] = 1
        total_f, total_trace, derivative_trace = 0.0, 0.0, 0.0
        for history, (memory, memory_dot) in enumerate(zip(first, first_dot)):
            unitary = units[history % len(units)]
            state = unitary @ np.kron(fresh, memory) @ unitary.conj().T
            tangent = unitary @ np.kron(fresh, memory_dot) @ unitary.conj().T
            outputs = apply_effects(es, state, d, r)
            tangents = apply_effects(ds, state, d, r) + apply_effects(es, tangent, d, r)
            total_f += sum(sld(a, t) for a, t in zip(outputs, tangents))
            total_trace += np.trace(outputs, axis1=1, axis2=2).sum().real
            derivative_trace += np.trace(tangents, axis1=1, axis2=2).sum().real
        checks.close("two_query_complete_trace_error", total_trace, 1.0)
        checks.close("two_query_derivative_trace_error", derivative_trace, 0.0)
        checks.bounded("two_query_adaptive_fisher_excess", total_f, 2 * c_value(d, r))
        checks.count("complete_two_query_adaptive_protocols")


def check_radical_maximum(checks: Checks, name: str, candidates, target):
    """Compare sums of square roots using integer upper and lower bounds."""
    scale = 10**12

    def lower(n):
        return math.isqrt(n * scale**2)

    target = sorted(target)
    target_lower = sum(lower(n) for n in target)
    found_target = False
    for terms in candidates:
        terms = sorted(n for n in terms if n)
        if terms == target:
            found_target = True
        elif sum(lower(n) + 1 for n in terms) >= target_lower:
            raise AssertionError(f"{name}: uncertified radical comparison {terms}")
        checks.count(name)
    if not found_target:
        raise AssertionError(f"{name}: target pattern is absent")


def check_sign_decisions(checks: Checks):
    adaptive_candidates = (
        (sum((3 - k) ** 2 for k in modes), *modes)
        for modes in itertools.combinations_with_replacement(range(4), 3)
    )
    check_radical_maximum(checks, "adaptive_decision_patterns", adaptive_candidates, (8, 1, 1, 3))

    fixed_candidates = []
    for choices in itertools.product((0, 1), repeat=9):
        matrix = np.array(choices).reshape(3, 3)
        row_counts = matrix.sum(axis=1)
        column_counts = (1 - matrix).sum(axis=0)
        fixed_candidates.append((int(row_counts @ row_counts), int(column_counts @ column_counts)))
    check_radical_maximum(checks, "fixed_decision_patterns", fixed_candidates, (9, 12))

    _, paulis = pauli_family(1)
    axis_probe = (1, 0, 0)
    first_adaptive = np.array([1, 1, 0]) / np.sqrt(2)
    diagonal_probe = np.ones(3) / np.sqrt(3)
    bell = subset_state(2, np.arange(2))

    for theta in (0.2, 0.5, 0.9):
        tables = []
        bell_sign_laws = []
        for contrast in (theta, -theta):
            operators, _ = effects(paulis, contrast)

            def report_probabilities(bloch):
                state = (np.eye(2) + np.einsum("i,iab->ab", bloch, paulis)) / 2
                return apply_effects(operators, state, 2, 1)[:, 0, 0].real

            axis = report_probabilities(axis_probe)
            first = report_probabilities(first_adaptive)
            diagonal = report_probabilities(diagonal_probe)
            fixed_trace = np.outer(axis, diagonal)
            adaptive_second = np.vstack([axis, axis, axis, axis, diagonal, diagonal])
            adaptive_trace = first[:, None] * adaptive_second
            checks.close("decision_transcript_normalization_error", [fixed_trace.sum(), adaptive_trace.sum()], 1.0)
            tables.append((fixed_trace, adaptive_trace))

            recovered = np.zeros(2)
            output_blocks = apply_effects(operators, bell, 2, 2)
            for index, block in enumerate(output_blocks):
                pauli = paulis[index // 2]
                reported_sign = (-1, 1)[index % 2]
                for reference_sign in (-1, 1):
                    projector = (np.eye(2) + reference_sign * pauli.T) / 2
                    noise_sign = reported_sign * reference_sign
                    recovered[(noise_sign + 1) // 2] += np.trace(projector @ block).real
            checks.close("full_memory_noise_sign_error", recovered, [(1 - contrast) / 2, (1 + contrast) / 2])
            bell_sign_laws.append(recovered)

        fixed_tv, adaptive_tv = (
            np.abs(plus - minus).sum() / 2 for plus, minus in zip(*tables)
        )
        checks.close("fixed_decision_tv_error", fixed_tv, theta * (3 + 2 * np.sqrt(3)) / 9)
        checks.close("adaptive_decision_tv_error", adaptive_tv, theta * (2 * np.sqrt(2) + 2 + np.sqrt(3)) / 9)
        if adaptive_tv <= fixed_tv:
            raise AssertionError("The causal probe must improve two-call success")
        checks.count("decision_contrasts")

        for calls in range(1, 7):
            transcript_likelihoods = [
                [math.prod(law[s] for s in signs) for signs in itertools.product((0, 1), repeat=calls)]
                for law in bell_sign_laws
            ]
            bayes_error = np.minimum(*transcript_likelihoods).sum() / 2
            p = (1 + theta) / 2
            majority_error = sum(
                (1 if 2 * k < calls else 0.5) * math.comb(calls, k) * p**k * (1 - p) ** (calls - k)
                for k in range(calls // 2 + 1)
            )
            checks.close("full_memory_majority_error", bayes_error, majority_error)
            checks.count("full_memory_decision_horizons")

        for bloch in (axis_probe, first_adaptive, diagonal_probe):
            plus = (1 + theta * np.outer(bloch, [-1, 1])) / 6
            minus = (1 - theta * np.outer(bloch, [-1, 1])) / 6
            tilted = np.sqrt(plus * minus)
            coefficient = tilted.sum()
            checks.close("tilted_likelihood_mean_error", ((tilted / coefficient) * np.log(plus / minus)).sum(), 0.0)
            checks.bounded("tilted_coefficient_lower_bound_excess", (2 + np.sqrt(1 - theta**2)) / 3, coefficient)
            checks.count("tilted_decision_actions")


def vector_effects(paulis, theta, direction):
    m, d, _ = paulis.shape
    _, signed = effects(paulis, 0.0)
    coefficients = np.repeat(np.asarray(theta), 2)[:, None, None]
    weights = np.repeat(np.asarray(direction), 2)[:, None, None]
    return np.eye(d)[None] / (2 * m) + coefficients * signed, weights * signed


def check_all_contrast_increments(checks, rng):
    for n in (1, 2, 3):
        d = 2**n
        _, ps = pauli_family(n)
        m = len(ps)
        for r in range(1, d + 1):
            for state in (pure_state(rng, d*r), mixed_state(rng, d*r)):
                # A differentiable physical unitary trajectory; pure inputs
                # deliberately include support-kernel tangents.
                generator = mixed_state(rng, d*r) * (d*r)
                tangent = -1j * (generator @ state - state @ generator)
                marginal = memory_marginal(state, d, r)
                moments = apply_effects(ps, state, d, r)
                budget = np.array([sld(marginal, b)/m for b in moments])
                checks.bounded("vector_fixed_input_budget_excess", budget.sum(), c_value(d,r))
                incoming = sld(state, tangent)
                for theta, u in ((np.full(m, 0.71), np.ones(m)),
                                 (rng.uniform(-0.9, 0.9, m), rng.normal(size=m))):
                    es, ds = vector_effects(ps, theta, u)
                    out = apply_effects(es, state, d, r)
                    dot = apply_effects(ds, state, d, r) + apply_effects(es, tangent, d, r)
                    f = sum(sld(a,t) for a,t in zip(out,dot))
                    checks.bounded("all_contrast_directional_increment_excess",
                                   f-incoming, np.sum(budget*u*u/(1-theta*theta)))
                    checks.count("all_contrast_physical_input_directions")
                # Explicit variance decomposition on arbitrary Hermitian tests.
                theta = rng.uniform(-0.9, 0.9, m)
                es, _ = vector_effects(ps, theta, np.ones(m))
                tests = [rng.normal(size=(m,r,r))+1j*rng.normal(size=(m,r,r)) for _ in range(2)]
                aa, cc = [(x+x.conj().transpose(0,2,1))/2 for x in tests]
                vs = np.stack([np.kron(np.eye(d), a)+t*np.kron(p,c)
                               for a,c,t,p in zip(aa,cc,theta,ps)])
                v = vs.mean(axis=0)
                lhs = sum(np.kron(e, l@l) for j,e in enumerate(es)
                          for l in [aa[j//2]+(-1,1)[j%2]*cc[j//2]])
                residue = sum(np.kron(np.eye(d),(1-t*t)*(c@c)) for t,c in zip(theta,cc))/m
                variance = sum((x-v)@(x-v) for x in vs)/m
                checks.close("operator_variance_decomposition_error", lhs, v@v+variance+residue)
                checks.bounded("operator_variance_psd_excess", -np.linalg.eigvalsh(variance)[0], 0.)
                checks.count("operator_variance_identities")


def check_nonzero_two_query_budgets(checks, rng):
    for n,r in ((1,1),(1,2),(2,1),(2,3),(2,4)):
        d = 2**n
        _, ps = pauli_family(n)
        m = len(ps)
        initial = subset_state(d, np.arange(r))
        units = [random_unitary(rng, d*r) for _ in range(3)]
        fresh = np.diag([1.]+[0.]*(d-1))
        for vector in (False, True):
            theta = rng.uniform(-0.8,0.8,m) if vector else np.full(m,0.63)
            total = 0.
            directions = np.eye(m) if vector else [np.ones(m)]
            for u in directions:
                es,ds = vector_effects(ps,theta,u)
                first, first_dot = (apply_effects(x,initial,d,r) for x in (es,ds))
                f = trace = trace_dot = 0.
                for j,(memory,memory_dot) in enumerate(zip(first,first_dot)):
                    unitary = units[j%len(units)]
                    state = unitary @ np.kron(fresh,memory) @ unitary.conj().T
                    tangent = unitary @ np.kron(fresh,memory_dot) @ unitary.conj().T
                    out = apply_effects(es,state,d,r)
                    dot = apply_effects(ds,state,d,r)+apply_effects(es,tangent,d,r)
                    f += sum(sld(a,t) for a,t in zip(out,dot))
                    trace += np.trace(out,axis1=1,axis2=2).sum().real
                    trace_dot += np.trace(dot,axis1=1,axis2=2).sum().real
                checks.close("nonzero_two_query_trace_error",trace,1.)
                checks.close("nonzero_two_query_derivative_trace_error",trace_dot,0.)
                total += f * (np.sum((1-theta*theta)*u) if vector else 1-theta[0]**2)
            checks.bounded("nonzero_two_query_weighted_budget_excess",total,2*c_value(d,r))
            checks.count("complete_nonzero_two_query_vector_protocols" if vector
                         else "complete_nonzero_two_query_scalar_protocols")


def check_balanced_vector_experiment(checks, rng):
    for n in (1,2,3):
        d = 2**n
        _, ps = pauli_family(n)
        m = len(ps)
        theta = rng.uniform(-0.85,0.85,m)
        a = 0.38
        alternative = a*rng.choice((-1.,1.),size=m)
        for r in range(1,d+1):
            c = c_value(d,r)
            subset = ((3*np.arange(d)+1)%d)[:r]
            state = subset_state(d,subset)
            # Clifford transitivity permits exhaustive averaging over the
            # conjugated Pauli (including both conjugation signs).
            probs = np.zeros((m,3))
            prob_dots = np.zeros_like(probs)
            for p in ps:
                for orientation in (-1,1):
                    conjugated = orientation*p
                    evals, basis = np.linalg.eigh(conjugated[np.ix_(subset,subset)].T)
                    es, ds = vector_effects(np.repeat(conjugated[None],m,axis=0),
                                           theta,np.ones(m))
                    out = apply_effects(es,state,d,r).reshape(m,2,r,r)
                    dot = apply_effects(ds,state,d,r).reshape(m,2,r,r)
                    weights = np.einsum("ai,msab,bi->msi",basis.conj(),out,basis).real
                    weight_dots = np.einsum("ai,msab,bi->msi",basis.conj(),dot,basis).real
                    for sign_idx, sign in enumerate((-1,1)):
                        for i,t in enumerate(np.rint(evals).astype(int)):
                            col = 0 if t == 0 else (2 if sign*t == 1 else 1)
                            probs[:,col] += weights[:,sign_idx,i]/(2*m)
                            prob_dots[:,col] += weight_dots[:,sign_idx,i]/(2*m)
            expected = np.stack([np.full(m,(1-c)/m), c*(1-theta)/(2*m),
                                 c*(1+theta)/(2*m)],axis=1)
            checks.close("balanced_vector_orbit_distribution_error",probs,expected)
            checks.close("balanced_vector_erasure_derivative_error",prob_dots[:,0],0.)
            fi = (prob_dots[:,1:]**2/probs[:,1:]).sum(axis=1)
            checks.close("balanced_vector_fisher_error",fi,c/(m*(1-theta*theta)))
            checks.close("balanced_vector_budget_attainment_error",np.sum((1-theta*theta)*fi),c)
            checks.close("balanced_vector_score_mean_error",(m/c)*(probs[:,2]-probs[:,1]),theta)
            checks.close("balanced_vector_score_second_moment_error",
                         (m/c)**2*(probs[:,2]+probs[:,1]),m/c)
            zero,_ = vector_effects(ps,np.zeros(m),np.zeros(m))
            es,_ = vector_effects(ps,alternative,np.zeros(m))
            for candidate in (state,pure_state(rng,d*r),mixed_state(rng,d*r)):
                out = apply_effects(es,candidate,d,r)
                reference = apply_effects(zero,candidate,d,r)
                divergence = sum(relative_entropy(b,b0) for b,b0 in zip(out,reference))
                checks.bounded("vector_equal_magnitude_entropy_excess",divergence,c*h(a))
                if candidate is state:
                    checks.close("vector_subset_entropy_attainment_error",divergence,c*h(a))
                checks.count("vector_equal_magnitude_entropy_inputs")
            checks.count("balanced_vector_orbit_families")
    # Explicit numerical checks of the constants in the information-to-risk step.
    binary_entropy_at_tenth = -0.1*math.log(0.1)-0.9*math.log(0.9)
    if not binary_entropy_at_tenth < 0.75*math.log(2):
        raise AssertionError("The sign-risk entropy constant is invalid")
    for x in np.linspace(0.,0.5,101):
        checks.bounded("biased_sign_entropy_quadratic_excess",h(x),x*x)
        checks.count("sign_entropy_quadratic_grid_points")


def check_directed_calibration(checks, rng):
    """Evaluate both calls and every conditional memory from the detector effects."""
    t = 0.5
    _, ps = pauli_family(1)
    eye = SINGLE_PAULIS[0]

    def transcript(active):
        theta = np.array([t if j in active else 0. for j in range(3)])
        es, _ = vector_effects(ps, theta, np.zeros(3))
        first = np.trace(es @ ((eye + ps[2]) / 2), axis1=1, axis2=2).real
        rows = []
        for i, prob in enumerate(first):
            # A positive report prepares +X, a negative report +Y.
            probe = (eye + ps[0 if i % 2 else 1]) / 2
            rows.append(prob * np.trace(es @ probe, axis1=1, axis2=2).real)
        return np.array(rows)

    upper = transcript({0, 2})
    checks.close("feedback_joint_mass_error", upper.sum(), 1.)
    # Z is useful on call one. On call two, X is useful if s_1 is +,
    # which has probability (1+t/3)/2 = 7/12 at the upper source.
    for j, freq in [(2, 1.), (0, 7/12)]:
        lower = transcript({0, 2} - {j})
        kl = np.sum(upper * np.log(upper/lower))
        checks.close("feedback_coordinate_divergence_error", kl, freq*h(t)/3)
        checks.count("feedback_coordinate_comparisons")

    # Keep a coherent memory, with the first report controlling a unitary.
    # Include the two rare-label families with the same nonuniform law.
    d = 4
    labels, ps = pauli_family(2)
    families = [[i for i, (a, b) in enumerate(labels)
                 if a in (0, 3) and b in (0, 3)],
                [i for i, (_, b) in enumerate(labels) if b == 0]]
    m = len(ps)
    beta = m**-2
    for family_index, family in enumerate(families):
        if len(family) != 3:
            raise AssertionError("Wrong number of rare settings")
        rates = np.full(m, (1-3*beta)/(m-3))
        rates[family] = beta
        for r in (1, 2, 3):
            initial = mixed_state(rng, d*r)
            fresh = np.diag([1., 0., 0., 0.])
            controls = [random_unitary(rng, d*r) for _ in range(3)]
            budget = 3 if family_index == 0 else 2*min(2, r)-1

            def outputs(active):
                theta = np.array([t if j in active else 0. for j in range(m)])
                es, _ = vector_effects(ps, theta, np.zeros(m))
                es *= (m*np.repeat(rates, 2))[:, None, None]
                memories = apply_effects(es, initial, d, r)
                blocks = []
                for i, memory in enumerate(memories):
                    u = controls[i % len(controls)]
                    second = u @ np.kron(fresh, memory) @ u.conj().T
                    blocks.extend(apply_effects(es, second, d, r))
                checks.close("directed_tree_mass_error",
                             np.trace(blocks, axis1=1, axis2=2).sum(), 1.)
                return blocks

            lower = {j: outputs({j}) for j in family}
            for a, b in itertools.combinations(family, 2):
                actual = outputs({a, b})
                total = 0.
                for j in (a, b):
                    kl = math.fsum(relative_entropy(x, y)
                                   for x, y in zip(actual, lower[j]))
                    checks.bounded("directed_single_edge_excess", kl, 2*beta*h(t))
                    total += kl
                    checks.count("coherent_directed_edges")
                checks.bounded("directed_deletion_sum_excess", total, 2*beta*budget*h(t))
                checks.count("coherent_directed_sums")


def check_rare_probes(checks, rng):
    """Test rare-family information directly on the complete two-half probe."""
    t = 0.5
    for m in (1, 2):
        side = 2**m
        d = side**2
        labels, matrices = pauli_family(2*m)
        for commuting in (True, False):
            selected = [i for i, label in enumerate(labels)
                        if (all(a in (0, 3) for a in label) if commuting
                            else not any(label[m:]))]
            ps = matrices[selected]
            if len(ps) != d-1:
                raise AssertionError("Rare family does not have d-1 labels")
            es, _ = effects(ps, t)
            fair, _ = effects(ps, 0.)
            # Each conditional channel consists of two sign blocks.
            es *= len(ps)
            fair *= len(ps)
            for r in range(1, side+1):
                ideal = (subset_state(d, np.array([0])) if commuting
                         else subset_state(d, side*np.arange(r)))
                limit = len(ps) if commuting else side*r-1
                for state in (ideal, mixed_state(rng, d*r)):
                    width = state.shape[0]//d
                    out = apply_effects(es, state, d, width)
                    ref = apply_effects(fair, state, d, width)
                    divergence = math.fsum(relative_entropy(x, y)
                                           for x, y in zip(out, ref))
                    checks.bounded("rare_information_excess", divergence, limit*h(t))
                    if state is ideal:
                        checks.close("rare_specialized_attainment_error",
                                     divergence, limit*h(t))
                    checks.count("rare_probe_inputs")

    # Memory-free design with nonzero weights of different magnitudes and signs.
    _, ps = pauli_family(1)
    rates = np.array([0.1, 0.3, 0.6])
    theta = np.array([-0.3, 0.2, 0.5])
    es, _ = vector_effects(ps, theta, np.zeros(3))
    es *= (3*np.repeat(rates, 2))[:, None, None]
    scores = np.zeros(3)
    weights = np.zeros(3)
    second = np.zeros(3)
    for p, v in [(0.4, [-0.3, 0.5, 0.6]), (0.6, [0.1, -0.8, -0.2])]:
        state = (SINGLE_PAULIS[0] + np.einsum("i,iab->ab", v, ps)) / 2
        probs = np.trace(es @ state, axis1=1, axis2=2).real.reshape(3, 2)
        scores += p*np.asarray(v)*(probs[:, 1] - probs[:, 0])
        weights += p*np.square(v)
        second += p*np.square(v)*probs.sum(axis=1)
    checks.close("design_score_mean_error", scores, rates*weights*theta)
    checks.close("design_weight_mean_error", second, rates*weights)
    checks.count("design_coordinates", 3)



def check_placement(checks):
    """Compare physical sign blocks with an auxiliary Bell distribution."""
    rng = np.random.default_rng(SEED + 1)
    t = 0.5
    for m, k in [(3, 1), (3, 2), (4, 2), (4, 3)]:
        d, r = 2**m, 2**k
        labels, paulis = pauli_family(m)
        # Unequal Schmidt weights and complex Schmidt vectors.
        lam = np.geomspace(1., 1.e-4, r)
        lam /= lam.sum()
        basis, _ = np.linalg.qr(rng.normal(size=(d, r)) + 1j*rng.normal(size=(d, r)))
        coeff = basis * np.sqrt(lam)
        state = np.outer(coeff.ravel(), coeff.ravel().conj())
        root = coeff @ basis.conj().T
        sigma = memory_marginal(state, d, r)
        P = np.concatenate([np.eye(d)[None], paulis])
        ops, _ = effects(P, t)
        blocks = apply_effects(ops*len(P), state, d, r).reshape(len(P), 2, r, r)
        # Each vectorized Pauli divided by sqrt(d) is a product of Bell states.
        # Local identity factors are exactly the successful projections.
        bell, weights = {}, {}
        sites = frozenset(range(m))
        for idx, label in enumerate([(0,)*m] + labels):
            e = frozenset(i for i, value in enumerate(label) if value)
            T = sites - e
            bell[T] = bell.get(T, 0.) + abs(np.vdot(P[idx], root))**2/d
            w = np.trace(root @ P[idx] @ root @ P[idx]).real
            weights[e] = weights.get(e, 0.) + w
            g = math.fsum(relative_entropy(a, sigma/2) for a in blocks[idx])
            checks.bounded("placement_divergence_excess", g, t*t*w)
            checks.count("placement_sign_channels")
        checks.close("placement_bell_total_error", sum(bell.values()), 1.)
        for e in weights:
            prob = sum(p for T, p in bell.items() if e <= T)
            twirl = sum(w for S, w in weights.items() if S <= e)/4**len(e)
            checks.close("placement_twirl_error", prob, twirl)
            checks.bounded("placement_joint_tail_excess", prob, min(1., r/2**len(e)))
            checks.count("placement_twirl_sets")
        for h_max in range(1, k+1):
            # Accumulate unnormalized mass on actual k-sets. Check simultaneous
            # domination before dividing by the normalizing factor.
            mass = {}
            for T, p in bell.items():
                factor = max(1., math.comb(len(T), h_max)/math.comb(k, h_max))
                if len(T) > k:
                    choices = [frozenset(U) for U in itertools.combinations(T, k)]
                else:
                    choices = [T | frozenset(sorted(sites-T)[:k-len(T)])]
                for U in choices:
                    mass[U] = mass.get(U, 0.) + p * factor/len(choices)
            for e in weights:
                if len(e) <= h_max:
                    prob = sum(p for T, p in bell.items() if e <= T)
                    covered = sum(p for U, p in mass.items() if e <= U)
                    checks.bounded("placement_coverage_excess", prob, covered)
                    checks.count("placement_coverages")

    # A rank-limited probe can pass more than k mathematical Bell tests.
    # Test two D=16 pure spectators by direct projection on one block pair.
    E = np.zeros((16, 16))
    E[0, 0] = 1
    pass_prob = abs(np.vdot(np.eye(16)/4, E))**2
    checks.close("placement_overrun_error", 1-(1-pass_prob)**2, 31/256)

    # Count the supports covered by each placement without a density formula.
    for edges, expected in [(list(itertools.combinations(range(4), 2)), 6),
                            ([(i, i+1) for i in range(0, 12, 2)], 2)]:
        maximum = max(sum(set(e) <= set(U) for e in edges)
                      for U in itertools.combinations(range(12), 4))
        checks.close("placement_graph_error", maximum, expected, tolerance=0)
        checks.count("placement_graphs")

    # For five triples enumerate all 3003 placements and all 243 supports.
    groups = [range(i, i+3) for i in range(0, 15, 3)]
    transversal = [set(e) for e in itertools.product(*groups)]
    concentrated = [set(e) for e in itertools.islice(itertools.combinations(range(10), 5), 243)]
    checks.close("placement_dense_error", len(concentrated), 243, tolerance=0)
    maximum = 0
    for U in itertools.combinations(range(15), 10):
        selected = set(U)
        maximum = max(maximum, sum(e <= selected for e in transversal))
        checks.count("placement_triple_subsets")
    checks.close("placement_triples_error", maximum, 32, tolerance=0)
    # Omitting one uniformly chosen block per triple attains equal coverage.
    for e in transversal:
        hits = sum(e.isdisjoint(V) for V in transversal)
        checks.close("placement_equal_coverage_error", hits, 32, tolerance=0)
        checks.count("placement_triple_supports")


def run_all():
    rng = np.random.default_rng(SEED)
    checks = Checks()
    check_primitives(checks, rng)
    check_fixed_inputs(checks, rng)
    check_transpose_and_qubit_caveat(checks)
    check_physical_incoming_families(checks, rng)
    check_two_query_protocols(checks, rng)
    check_sign_decisions(checks)
    check_all_contrast_increments(checks, rng)
    check_nonzero_two_query_budgets(checks, rng)
    check_balanced_vector_experiment(checks, rng)
    check_directed_calibration(checks, rng)
    check_rare_probes(checks, rng)
    check_placement(checks)
    return {
        "status": "pass",
        "seed": SEED,
        "placement_seed": SEED + 1,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "dimensions": [2, 4, 8],
        "rare_probe_dimensions": [4, 16],
        "memory_dimensions": "every integer 1 <= r <= d",
        "theta_values": list(THETAS),
        "tolerances": {
            "absolute": ATOL,
            "relative": RTOL,
            "matrix_support": MATRIX_TOL,
            "eigenvalue_cutoff": EIGENVALUE_TOL,
            "finite_difference_step": FD_STEP,
            "finite_difference_absolute": FD_TOL,
        },
        "counts": checks.counts,
        "observed_maxima": checks.maxima,
        "scope": "Finite deterministic numerical corroboration; the analytical proofs establish the general results.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Also write the JSON result to this path.")
    parser.add_argument("--placement-only", action="store_true",
                        help="Run just the reference placement checks.")
    args = parser.parse_args()
    if args.placement_only:
        checks = Checks()
        check_placement(checks)
        result = {"status": "pass", "seed": SEED + 1, "scope": "reference placement",
                  "counts": checks.counts, "observed_maxima": checks.maxima}
    else:
        result = run_all()
    rendered = json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
