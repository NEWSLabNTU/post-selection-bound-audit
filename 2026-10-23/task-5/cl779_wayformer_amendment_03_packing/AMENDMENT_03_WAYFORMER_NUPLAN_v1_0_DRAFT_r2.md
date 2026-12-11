# Wayformer nuPlan secondary replication plan | Amendment 03 (draft r2, not registered): evaluation packing

Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e) and Amendment 01 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df). Amendment 02 (the cross-model theta reading) is a separate subject; neither amendment depends on the other. The sections below are the complete normative delta of this amendment. Authority to access labels or run experiments follows the existing site procedures.

## 1. What is changed

1. **Evaluation batch (v1.0, line 414).** The plan lists the actual evaluation batch among the settings still to be signed. This amendment fixes it. Within each window, the actions of the formal ledger are forwarded in ledger order in consecutive groups of exactly 128 actions; the last group of the window holds the remaining 1 to 128 actions. No group crosses a window, no group is empty, and no companion rows are added.
2. **Certificate ledger (new).** For each seed, every action of the formal ledger is also forwarded alone (one action per forward pass), with the same checkpoint, inputs, numerical precision and deterministic settings, keeping the complete six-mode output in the same form as the formal ledger (v1.0, line 308). This is the single-sample certificate ledger. It replaces the formal ledger in no reading; it is used to bound how far the readings of section 5 can move between the two packings.
3. **Changed-batch criterion (v1.0, lines 318 and 500; B10, line 72), for comparisons between two packings only.** The coordinate line is unchanged: a six-mode first-30-frame coordinate difference above 1 mm between the two packings means the comparison does not enter scientific reading until the cause is found; above 0.1 mm requires investigation before freeze. The words "with identical Top-1" are replaced, for packing comparisons, by section 3. Repeat forwards, the fixed permutation control of B10 and the map-order control of Amendment 01 keep their original Top-1 identity requirement.
4. **Noise controls (v1.0, line 276) are unchanged.** They follow the batching of the seed's formal ledger. Their readings are outside section 5.

## 2. Integrity and per-action difference

1. **Integrity (both ledgers, every action).** Keys, window, action identity and type, slot and candidate index are identical between the two ledgers; the six probabilities are finite and sum to one within the registered 1e-6; modes are compared index by index; the stored Top-1 equals the first maximum recomputed from the stored probabilities. Any failure stops the comparison for that seed.
2. **Per-action difference.** For each action a, e(a) is the mean over the 30 scoring frames of the Euclidean distance between the Top-1 trajectory of the formal ledger and the Top-1 trajectory of the certificate ledger, in millimetres, with Top-1 chosen in each ledger by the first highest mode probability (v1.0, line 308). When the two Top-1 indices differ, e(a) is computed from the two selected trajectories.
3. **Six-mode difference.** For each action a, e6(a) is the largest, over the six mode indices, of the 30-frame mean Euclidean distance between the same-index trajectories of the two ledgers, in millimetres.

## 3. Top-1 changes between the two packings

Every action whose Top-1 index differs between the formal ledger and the certificate ledger is counted, reported with its top-two probability margin in each ledger and the largest absolute difference of its six mode probabilities, and enters e(a) and every bound of sections 4 and 5. A Top-1 change does not by itself fail the comparison. A change for which the margin exceeds twice that largest difference cannot arise from consistent data (if Top-1 moves from mode i to mode j, the formal margin is at most (p_i − p'_i) + (p'_j − p_j)); it is an integrity failure under section 2.1.

## 4. Best-action certificate

Gains are taken from the stored scoring of the formal ledger, on the registered scoring support. For each scorable window with at least one legal replacement, let a* be the replacement with the largest gain (ties as registered). The window's best action is certified as identical under both packings when, for every other replacement b, the gain of a* exceeds the gain of b by more than e(a*) + e(b), and the gain of a* exceeds e(S0) + e(a*), where S0 is the original input. A window whose stored best is to abstain (no replacement with positive gain) is certified when every replacement b has a gain below −(e(S0) + e(b)). Report per system the number of certified windows, the number of scorable windows with at least one replacement, the number of windows with no replacement (structural, outside the denominator), and the day-weighted certified share; for the remaining windows report the number of competitors within the bound. The certified count is a lower bound on the windows whose best action is identical.

## 5. Bounds on the readings

1. **Covered readings.** For each seed and for the common-support three-system mean: H (replacement headroom), U of R_swap, H_cv, G_direct and P_del, and theta1 to theta4, as registered in v1.0 (lines 20, 32 to 35, 43 and 81 to 85); and the six registered cross-seed best-action transfer directions. No other reading is covered by this amendment. In particular, probability-weighted readings (B4, P7.7), minADE-based readings, rank correlations, additivity fits, regret, conditional means, the noise-control readings and all second-round contrasts are outside the statement of section 6.
2. **Per-window bound beta_w** (fixed choices, stored gains, abstention and non-replaceable windows contribute 0 to both the reading and its bound):

| Reading | Per-window value | beta_w |
|---|---|---|
| H | max(0, max over legal replacements r of g(r)) | e(S0) + max_r e(r); 0 when there is no legal replacement |
| U of a fitted policy (H_cv, G_direct, P_del) | g(a) of the stored chosen action a, 0 on abstention | e(S0) + e(a); 0 on abstention |
| U of R_swap | exact uniform mean of g(r) over the legal replacements | e(S0) + mean_r e(r) |
| theta1 | g of the P_del chosen deletion | e(S0) + e(a) on P_del-fired windows |
| theta2 | chosen deletion minus the uniform mean over the 31 slot deletions, on P_del-fired windows | e(a) + mean over the 31 slots k of e(del_k) |
| theta3 | G_direct chosen replacement minus the mean over all candidates of the same slot row o | e(a) + mean_c e(c) |
| theta4 | G_direct chosen replacement minus the deletion of the same slot o | e(a) + e(del_o) |

   Here g(x) is the stored gain of action x relative to S0 on the 30-frame mean displacement loss; the bounds follow from the triangle inequality, and in a difference of two gains on the same window the S0 term cancels. For the three-system mean, the three seeds' day contributions are paired and averaged first, and beta of a day is the mean of the three seeds' beta of that day.
3. **Transfer directions.** For an ordered pair src to dst and each window, take a* as the stored best replacement of src (abstention when its best gain is not positive; value 0). If src's best action is certified (section 4), beta_w = e_dst(S0) + e_dst(a*), and 0 for an abstention or a window without replacement. Otherwise beta_w is the largest, over every choice src could make under the other packing, of the change it would cause: for each replacement c with g_src(a*) − g_src(c) ≤ e_src(a*) + e_src(c), the quantity |g_dst(c) − g_dst(a*)| + e_dst(S0) + e_dst(c); when g_src(a*) ≤ e_src(S0) + e_src(a*), abstention, giving |g_dst(a*)|; and for an uncertified abstention window, each replacement c with g_src(c) ≥ −(e_src(S0) + e_src(c)), giving |g_dst(c)| + e_dst(S0) + e_dst(c). This is the construction used for AutoBot.
4. **Per-day bounds.** For each covered reading, beta_w is aggregated to the vehicle-day by the reading's registered weighting (window, then recording, then vehicle-day), giving beta_d.
5. **Reproduction first.** Each stored band is recomputed from its day values y_d with the registered band function (studentized city-stratified day resampling, B ≡ 1, 10,000 resamples, seed 20261021): estimate theta, standard error se, q, both ends and the resampling-index digest must equal the stored band (relative 1e-12; digest bit-identical). A band that does not reproduce stops the step; day values, city mapping and resampling index are not changed to make it reproduce.
6. **Strict range.** With n_c days in city c, N = sum of n_c and w_c = n_c / N:
   - b = sum_c w_c · mean_{d in c} beta_d (it equals the reading's aggregate bound);
   - S = sqrt( sum_c w_c^2 · sum_{d in c} beta_d^2 / (n_c (n_c − 1)) ), a bound on the movement of se;
   - for each registered resample r: b*_r and S*_r are the same formulas on the drawn days, t*_r and se*_r are as computed by the band function, and Delta_r = (b*_r + b + |t*_r| · S*_r) / (se*_r − S*_r);
   - at the band function's own order index (zero-based 9,874 of 10,000): q_hi = ord(|t*| + Delta) and q_lo = ord(|t*| − Delta, floored at 0);
   - range of the upper end: [theta − b + q_lo (se − S), theta + b + q_hi (se + S)]; range of the lower end: [theta − b − q_hi (se + S), theta + b − q_lo (se − S)]; range of the point: [theta − b, theta + b].
7. **Existence.** The band function declares a band unusable when the original standard error or the standard error of any single resample is not positive. Existence under the other packing is certified when se > S and se*_r > S*_r for every one of the 10,000 resamples; then every standard error stays positive under any admissible perturbation. Otherwise existence is not certified for that band and the step stops for that reading.
8. **Reading.** A reading is certified unchanged by packing when existence is certified and the ranges of both ends and of the point each lie strictly on the same side of 0 as the corresponding stored value, and strictly on the same side of Delta, wherever the registered reading compares that quantity with 0 or with Delta. Delta is the registered Delta_WF computed from the formal ledgers and locked as registered (v1.0, line 312); it is not recomputed from the certificate ledgers, and the bound on its own movement (0.01 times the mean over the three seeds of the day-equal-weighted mean of e(S0)) is reported descriptively. A reading without a stored band is checked on its point range alone. Any reading that is not certified unchanged stops the step and is reported with theta, se, q, b, S, q_lo, q_hi, the three ranges and the number of resamples with se*_r ≤ S*_r.
9. **Scope sentence.** The bounds hold with each fitted policy's choices and with Delta_WF fixed.

## 6. What may be written (two separate axes, after the integrity and coordinate checks)

The integrity checks of section 2.1 and the coordinate line of section 1 item 3 take precedence: if either fails for a seed, nothing below is written for that seed until the cause is found.

**Axis 1, each covered reading:**

| Status | The paper may write | The paper may not write |
|---|---|---|
| Certified unchanged | "This reading differs between the formal batched forward and the per-action single-sample forward by at most b, with the fitted policies' choices and Delta fixed; its position relative to 0 and Delta is the same under both packings." | "Not affected by any batching" (two packings were compared); "no directional bias". |
| The bound does not establish invariance | "The bound does not establish that this reading is unchanged by packing", with b and the ranges. | "This reading depends on packing" (an envelope crossing a threshold is not an observed change). Whether the reading actually changes can only be measured by scoring the certificate ledger, a new development label access that requires the owner's separate approval. |
| Existence not certified, or reproduction failed | The status and its cause. | Any statement of invariance for that reading. |

**Axis 2, best actions:** the certified count with its denominators and the day-weighted share, stated as a lower bound ("the best action is certified identical under both packings in at least X of N scorable windows"). No threshold is set on this share. A sensitivity analysis on certified windows only, if reported, names its new support and does not replace the registered full-population reading.

## 7. Held-out round

1. The held-out ledger uses the same formal packing as the development ledger (section 1 item 1).
2. After the 7b approval and before sealing, a held-out certificate ledger (section 1 item 2) is built for the same actions, label-free; both ledgers are included in the 7b ledger-capacity budget from permitted inputs (v1.0, line 342), with identity, key and mask verification in the existing 7b order.
3. At the single label join: the integrity checks, the coordinate line, the best-action certificate (section 4), and for theta1 to theta4 the point range and the strict range of the day band (section 5, items 5 to 8; the held-out day band uses the same band function and seed, v1.0 line 398).
4. The cluster band (v1.0, line 400) and the second-round contrasts have no registered bound under this amendment. Their per-window bounds and a bound for the cluster band, including its fallback and zero-width branches, are to be registered in a separate amendment before the 7b approval; until then each is reported as "invariance under packing not established". A failure after the join keeps every registered output and its denominator and NA disposition.

## 8. Outside this amendment

Wayformer on WOMD is not registered by v1.0. The WOMD module carries the same packing clauses when it is registered, disclosing the results known at that time.

## 9. Timing

Register this version before the first formal Wayformer ledger is built and before any comparison between the two packings is seen. Record the external publication time independently of either event.
