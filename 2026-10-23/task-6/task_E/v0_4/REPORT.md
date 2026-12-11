# Task E v0.4 — budget-basis clarification

## Three separate conclusions

1. **H5 budget: PASS for all eight candidate strides.** The model-specific H5-body estimates remain below the registered 1.10 TB AutoBot and 2.25 TB Wayformer caps. The first H5-feasible value is **2 seconds**.
2. **Scenario budget basis: unresolved; not proved by the 0.90 TB value.** The 900,000,000,000-byte value is the registered hard cap, not an occupancy prediction. It may be used for a conditional total-space calculation but cannot itself prove that the shared layer fits.
3. **Current dynamic gate: pending launch-time verification.** No current `df` or ledger read was performed. A fresh read remains required immediately before any future launch.

## Shared-scenario evidence

The native Task E pilot measured 113,405,952 allocated bytes for 32 shared training scenes, or 3,543,936 bytes per scene. The pilot used eight anchors from each A target-count quartile; A's final quartiles are equal-sized up to one anchor. Applying the balanced-pilot overall mean to the fixed 2-second base of 69,149 training anchors and adding the measured 2,915-scene development tree (11,130,953,728 bytes) gives a **diagnostic point estimate of 256,190,584,192 bytes (256.191 GB)** for train+development.

This is an independent diagnostic, not a hard upper bound or a registered stratum-resolved projection. Per-scene bytes were not retained by stratum, so within-stratum variability and stratum means cannot be reconstructed. The overall mean therefore cannot by itself pass the scene gate. More importantly, the local evidence does not prove that this anchor-scene scope is identical to the broader §2.5 prior scope.

Section 2.5 separately records an approximately 0.779 TB mini-ratio prior and explicitly says it is not a measurement. The prior and the new 0.256 TB point estimate therefore must not be silently merged or substituted for each other.

## Retained legacy charging

The old-label published ScenarioNet tree is already charged as **169,375,997,952 bytes** inside the same `scenes` cap. Engineering trial scenes add 205,979,648 bytes and the accepted smoke adds 58,454,016 bytes, reconciling to the 169,640,431,616-byte committed baseline seen by D. The retained Task E pilot scenes add 113,414,144 bytes.

Using the pilot/A point estimate, known retained scene artifacts and one fixed stage overhead gives 430,239,397,248 bytes, below the 0.90 TB cap. If the registered 0.779 TB prior is additive to that retained baseline, the corresponding total is 953,048,813,056 bytes, above the cap. Reuse, replacement, or deletion of the old-label tree is not authorized or established. Therefore scene feasibility remains conditional on resolving scope and retained-artifact treatment; v0.3's use of 0.90 TB as though it were a prediction is withdrawn.

## Effect on s*

The evidence supports **2 seconds as the first H5-budget candidate**, but does not yet support the unconditional statement that all eight candidates pass the complete budget. The scene-layer uncertainty is common to all strides because §2.5 forbids using a larger UniTraj stride to shrink ScenarioNet. If the scene gate is cleared, the first candidate remains 2 seconds. It is not frozen.

Checkpoint, optimizer/scheduler state, and extra audit cache are §2.6 live sequential-stage ledger items. They must be priced before training launch and included in the fresh disk gate, but they do not change the present H5-only stride ordering and are not treated as a separate H5-cap prerequisite.
