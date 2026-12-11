# Own judgement before the consultation: batch-position direction check for the AutoBot ledgers (reviewer; written before the packet is sent and before any answer)

Not for the packet reviewer or the answerers.

## My design

1. Reference: a development ledger forwarded one action per batch (same tool, batch size 1), all windows, all three seeds. Per action a and seed s: delta_s(a) = Top-1 trajectory (30 frames, xy) under the formal batching minus the same under the single-action forward. Gain-relevant part: e_s(a) = delta_s(a) - delta_s(original input of the same window).
2. Layer 1, size: b_s(a) = mean over frames of |e_s(a)|, an upper bound of the change of the gain of a (triangle inequality on ADE). Report its distribution, the maximum of the raw trajectory difference against the signed 0.1 mm / 1 mm lines, and every Top-1 index change.
3. Layer 2, direction: (i) per position class (row index in batch, batch number, tail batch) the mean vector of e and its resultant-length ratio |mean e| / mean |e|; (ii) cross-seed agreement: mean cosine between e_s(a) and e_s'(a) for the same action. Null for both: permute action labels within window; resample vehicle-days for bands. To separate position from action content, one further packing with a batch size coprime to 128 (127) on one seed.
4. What matters for readings: share of windows in which 2 * max_a b(a) exceeds the stored gap between the best and second-best action (uses stored scored development results, no new label read). My guess for a line, without derivation: deviation negligible when the 95th percentile of b is below one tenth of the median winner gap (0.05 mm).
5. Consequence I expect to recommend whatever the outcome: bind single-action forward for the AutoBot held-out ledger at 7b and for later models if the measured throughput allows, because it removes the rival explanation by construction; the check then decides only whether the development readings on winner identity carry a caveat or need a re-score.

## Probabilities

- Both answerers ask for a single-action (or otherwise position-free) reference forward: 0.85.
- At least one says the direction check is unnecessary for held-out and later models once single-action forward is adopted: 0.60.
- At least one proposes a cross-seed consistency statistic of the deviation itself: 0.50.
- At least one ties the line to the stored winner gaps (label-derived stored results): 0.70.
- Measured (AutoBot, development set, formal batching against single-action): maximum trajectory difference at most 0.3 mm: 0.80.
- Measured: zero Top-1 index changes over all actions of one seed: 0.45.
- Measured: some position class with resultant-length ratio above 0.2: 0.25.
- Measured: cross-seed cosine distinguishable from the permutation null: 0.20.
- After the answers I change at least one of reference, statistic or line: 0.70.
written 2026-11-28 14:16:38 +0800
