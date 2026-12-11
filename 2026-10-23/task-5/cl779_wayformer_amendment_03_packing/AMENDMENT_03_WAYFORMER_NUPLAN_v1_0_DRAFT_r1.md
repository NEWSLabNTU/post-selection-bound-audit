# Wayformer nuPlan secondary replication plan | Amendment 03 (draft r1, not registered): evaluation packing

Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e) and Amendment 01 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df). Amendment 02 (the cross-model theta reading) is a separate subject; neither amendment depends on the other. The sections below are the complete normative delta of this amendment. Authority to access labels or run experiments follows the existing site procedures.

## 1. What is changed

1. **Evaluation batch (v1.0, line 414).** The plan lists the actual evaluation batch among the settings still to be signed. This amendment fixes it. The formal ledger of each seed is computed batched: up to 128 actions per forward pass, in ledger order, within one window, with the actual tail batch of each window and no companion rows.
2. **Certificate ledger (new).** For each seed, every action of the formal ledger is also forwarded alone (one action per forward pass), with the same checkpoint, inputs, numerical precision and deterministic settings, keeping the complete six-mode output in the same form as the formal ledger (v1.0, line 308). This is the single-sample certificate ledger. It enters no reading as a substitute for the formal ledger; it bounds how far each reading can move between the two packings.
3. **Changed-batch criterion (v1.0, line 500; B10, line 72).** The coordinate line is unchanged: a six-mode first-30-frame coordinate difference above 1 mm between two packings means the comparison does not enter scientific reading until the cause is found; above 0.1 mm requires investigation. The words "with identical Top-1" are replaced by the tie clause of section 3.
4. **Noise controls (v1.0, line 276) are unchanged.** They follow the batching of the seed's formal ledger.

## 2. Per-action difference

For each seed and action a, e(a) is the mean over the 30 scoring frames of the Euclidean distance between the Top-1 trajectory of the formal ledger and the Top-1 trajectory of the certificate ledger, in millimetres. Top-1 is chosen in each ledger by its own rule (the first highest mode probability, v1.0 line 308). When the two Top-1 indices differ, e(a) is still computed from the two selected trajectories, and the action is counted under section 3.

## 3. Tie clause

Wherever two forward passes of Wayformer are compared for Top-1 identity (the formal ledger against the certificate ledger, and every registered changed-batch check):

- Report every Top-1 change with its top-two margin in the formal ledger and whether it is within reach. A change is within reach when that margin is at most twice the largest absolute difference, between the two passes, of that action's six mode probabilities.
- A change within reach is counted, enters e(a) and every bound of sections 4 and 5, and does not by itself fail the comparison.
- A change outside reach fails the comparison, as the Top-1 condition did before this amendment.

Derivation: a Top-1 change requires the two leading probabilities to cross, so the formal margin is at most the sum of their two changes, hence at most twice the largest change. The clause has no free parameter.

## 4. Best-action certificate

Gains are taken from the stored scoring of the formal ledger. For each scorable window, let a* be the replacement action with the largest gain (ties as registered). The window's best action is certified as identical under both packings when, for every other replacement action b, the gain difference between a* and b exceeds e(a*) + e(b), and the gain of a* exceeds e(S0) + e(a*), where S0 is the original input. A window whose stored best is to abstain (no replacement with positive gain) is certified when every replacement b has a gain below −(e(S0) + e(b)). Report, per system, the number and the day-weighted share of certified windows; for the rest, report the number of competitors within the bound. These follow from the triangle inequality on the 30-frame mean displacement loss and hold for any realised future.

## 5. Bounds on the readings

1. **Scope.** Every registered first-round development reading that has a stored band (each system and the three-system mean), and every registered cross-seed transfer band. Readings without a stored band are checked on the point value, θ̂ − b and θ̂ + b.
2. **Per-day bounds.** For each reading, the per-window bound is aggregated to the vehicle-day by the reading's registered weighting (window, recording, vehicle-day), giving β_d; b is the reading's registered aggregate of β_d.
3. **Reproduction first.** Each band is first recomputed from its day values with the registered band function: estimate, standard error, q, both ends and the resampling-index digest must equal the stored band (relative 1e-12; digest bit-identical). A band that cannot be reproduced stops the step; day values, city mapping and resampling index are not altered to make it reproduce.
4. **Strict range of each end.** With S the bound on the standard error and, for each registered resample r, Δ_r the bound on the movement of |t*_r|, each end receives the range given by the bound on the estimate (b), on the standard error (S) and on q (the order statistic of |t*| at the registered rank, taken over |t*_r| ± Δ_r), exactly as defined in section 3 of the CL772 supplement (SHA-256 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df) with the rulings of 29 November 2026, 19:36 (SHA-256 2773cd162d191fd58fe2dae19cdddde109882875315646419a23bcf2eea582f9), item S1. When se*_r is not larger than its bound for enough resamples that the range at the registered rank is infinite, the range is undefined.
5. **Reading.** A reading is unchanged by packing when each end's whole range lies strictly on the same side of 0 as the stored end, and strictly on the same side of Δ, checked in both directions (an end moving outward and an end moving inward). An undefined range stops and is reported with θ̂, se, q, b, S and both ranges; the reading rule is not relaxed.
6. **Scope sentence.** The bound holds with each fitted policy's choices fixed.

## 6. Readings after each outcome (fixed now)

| Outcome | The paper may write | The paper may not write |
|---|---|---|
| Coordinate line passed; every Top-1 change within reach; every reading unchanged by packing | "Each registered development reading differs between the formal batched forward and the per-action single-sample forward by at most b; the best action is the same under both packings in X windows." | "Not affected by any batching" (two packings were compared); "no directional bias". |
| Coordinate line passed; some reading depends on packing | That reading with its range, stating that it depends on packing. | The reading cited as unaffected. |
| The certificate leaves a substantial share of windows uncovered | The uncovered share, and the readings with those windows excluded. | "The best action does not depend on batching" as a general statement. |
| Coordinate difference above 1 mm, or a Top-1 change outside reach | Nothing until the cause is found, as registered. | Any scientific reading of the affected seed. |

## 7. Held-out round

The held-out ledger keeps the same formal packing as the development ledger, so that both rounds share one numerical convention. A held-out certificate ledger (section 1, item 2) is built for the same actions before sealing, and is included in the 7b ledger-capacity budget (v1.0, line 342). At the single label join, the same certificate and bounds (sections 2 to 5) are computed for the registered second-round readings.

## 8. Outside this amendment

Wayformer on WOMD is not registered by v1.0. The WOMD module carries the same packing clauses when it is registered.

## 9. Timing

Register this version before the first formal Wayformer ledger is built and before any comparison between the two packings is seen. Record the external publication time independently of either event.
