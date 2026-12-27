# Learn Quantum Detector Memory

The question is operational: a detector consumes a probe before telling us which Pauli observable it measured. A retained reference can then be measured in response to that late information. How much reference memory is needed to calibrate one common contrast or all setting-specific contrasts?

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. Use the [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) for the personal-use manuscript and errata. The book is not reproduced here. Section pointers refer to the January 2018 pre-publication manuscript; published pagination may differ.

Start with the [two-qubit experiment](WORKED_EXAMPLE.md), then use the [Watrous bridge](WATROUS_BRIDGE.md) alongside the [30-milestone map](MILESTONES.md). M01–M12 build the necessary objects and resource contract. M13–M30 assemble the construction, exact bounds, adaptive argument and global statistical consequence. The map is a common understanding route, not a record of any individual's assessments.

The bridge adds the Fisher-information and detector-specific arguments that are not assumed from Watrous. Primary papers remain necessary for attribution; they are not additional educational anchors. Specialist readers can proceed directly to the [model and exact claims](../science/model.md), [Fisher proof](../science/fisher_information.md), [relative-entropy proof](../science/relative_entropy.md), [global calibration bounds](../science/adaptive_calibration.md), and [simultaneous calibration](../science/vector_calibration.md).

To see why the assignment of rare labels matters, start with [three rare two-qubit settings](WATROUS_BRIDGE.md#protect-every-setting). Follow a shared probe through the [confidence proof](../science/vector_confidence.md) and compare [two detectors with the same setting frequencies](../science/setting_rates.md).

For intermediate memory, work through [six pairs with four available blocks](WATROUS_BRIDGE.md#six-pairs-and-four-reference-blocks). Then follow [the proof](../science/reference_placement.md) from the sign blocks to a single distribution over reference placements. M30 ties the two frequency comparisons together.

Fisher information measures local sensitivity. Its exact scalar frontier is additive even under adaptive coherent reuse. Divergence against zero controls a global comparison. In the [finite-shot sign test](../science/finite_shot_decisions.md), the objective is the chance of choosing the correct sign at a known contrast magnitude. Use the [worked decision](WATROUS_BRIDGE.md#bridge-6-take-a-second-shot) to see how the first detector report changes the best second probe.
