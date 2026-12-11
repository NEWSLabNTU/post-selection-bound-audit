# Candidate deviation: anchor-scene SDC velocity

Draft for review; this does not modify the frozen protocol.

- Scope: every 81-frame anchor-centered ScenarioNet scene produced by the candidate adapter.
- SDC velocity: backward finite difference using consecutive real SDK timestamps and positions in converter coordinates.
- First frame: copy frame-1 backward velocity because frame 0 has no predecessor.
- Invalid/gap handling: fail the whole scenario; never bridge an invalid endpoint or an out-of-guard timestamp gap.
- Summary order: apply the velocity deviation, then call the same `ScenarioDescription.update_summaries` used by the bounded integration, over exactly 81 frames.
- Target population: unchanged by this draft. Training target selection uses the registered/configured VEHICLE-only setting; ego evaluation eligibility remains separately defined.
- Scientific interpretation: the prediction-anchor velocity no longer reads the next position. The first history frame still uses frame 1 by explicit convention, so the stronger claim “every historical frame is strictly causal” is not made.
- Out of scope: 82-frame guard, full conversion, training, map-wide equivalence, and a new stationary-ego eligibility rule.
