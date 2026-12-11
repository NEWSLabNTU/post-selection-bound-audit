# MTR evaluation packing clauses (draft r3, for insertion as a section of the MTR design page r10; not registered)

These clauses register the MTR evaluation packing on nuPlan development by applying Wayformer Amendment 03 draft r7 (SHA-256 3214aa7cf8da18a697256f000698b7e805adc05df035d07debeffb2da60543ed) to MTR, with the bindings and substitutions below. Where the two texts differ, this section governs for MTR. They enter the MTR design page r10 verbatim and are signed with it.

## 1. Applied sections

Sections 1 (items 1 to 4), 2, 3, 4, 5, 5A and 6 of Amendment 03 r7 apply to MTR on nuPlan development, with every Wayformer-specific name replaced by the MTR binding of section 2: batched formal ledger in groups of 128 within a window; single-sample certificate ledger; integrity checks; Top-1 changes counted in every packing comparison without failing by themselves; best-action certificate; the a-priori bounds with the strict two-direction range and existence condition for the covered readings; the exact comparison of section 5A, including its scope, estimand, reporting, agreement-with-bound (with its rigorous enclosure for any apparent excess) and primacy items; and the three-axis writing rules. The noise controls follow the formal ledger's batching and, like the non-ego arm, are outside the exact comparison.

## 2. MTR bindings

1. **Threshold.** Delta_MTR is the MTR counterpart of Delta_WF registered in the MTR design page: 0.01 times the mean over MTR's three registered seeds of the day-equal-weighted development S0 Top-1 ADE, in mm, computed from MTR's formal ledgers and locked before any MTR policy gain, formal or certificate, is computed. Every Delta in the applied sections reads Delta_MTR. Seeds, support, readings and their identifiers are those of the MTR design page r10.
2. **Access.** The certificate ledger of an MTR seed is scored in the MTR formal scoring access that follows the usability gate F3 on the matched subset, after MTR's formal outputs for that access are written with their digests and receipt; the order and independence of section 5A item 2 apply.
3. **Timing.** These clauses are registered with the MTR design page r10 before the first formal MTR ledger is built and before any comparison between the two packings is seen; the external publication time is recorded independently of either event.

## 3. MTR substitutions

1. **Mode outputs and storage.** MTR's evaluation output has 64 query trajectories and a 64-way softmax over their scores, of which NMS keeps 6. Each ledger stores, per action: the 64 post-softmax probabilities in query order, the 64 query trajectories (first 30 frames, xy), and the identities and order of the 6 NMS-kept queries in that packing. Any compact storage keeps at least these.
2. **Top-1.** Top-1 is the query with the highest stored post-softmax probability; at an exact tie, the lowest query index; computed outside the model from the stored 64-way vector. The integrity check of section 2.1 compares the stored Top-1 with this rule, and the 64 probabilities must be finite and sum to one within 1e-6. The label-free check of the MTR design page r9 (the trajectory computed outside the model equals the highest-scored of the model's 6 returned trajectories on every development original) is retained; at an exact tie the rule above governs.
3. **Per-action differences.** e(a) uses the Top-1 query trajectories of the two passes over the 30 scoring frames. The coordinate line and e6(a) are taken over the 64 query trajectories compared query index by query index.
4. **Reach.** The margin and the largest probability difference of section 3 are taken over the stored 64-way vector.
5. **Readings on kept trajectories.** minADE@6 uses the 6 trajectories kept in each packing; the probability-weighted ADE uses all 64 probabilities without renormalisation. Both are covered by the exact comparison of section 5A only; they have no a-priori bound.
6. **Changed-batch failure.** This section replaces the remedy of the MTR design page r9 (switching evaluation to single-sample when the changed-batch line fails) and its two undecided packing candidates. If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner's ruling. The other label-free checks of r9 (all development originals, future-field masking and its synthetic independence check, forward determinism, designated run and checkpoint receipts) are retained.

## 4. Outside these clauses

MTR on WOMD is registered with MTR's WOMD readings; these clauses carry over when that registration is written, disclosing what is known at that time. Any MTR held-out certificate ledger is decided at MTR's 7b step with the held-out registration.
