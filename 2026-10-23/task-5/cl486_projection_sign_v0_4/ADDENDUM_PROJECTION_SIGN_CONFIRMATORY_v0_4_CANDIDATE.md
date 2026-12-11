# Registration addendum v0.4 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects

Drafted 2026-11-22, finished 12:36 (UTC+08:00, clock checked 12:36:21). It supersedes v0.3 (`ffc65b32…`) after two pre-freeze reviews:
- `REVIEW_PREFREEZE_v0_3.md` by Codex, SHA-256 `d825b7dd4d4c3183a4ca137a36519b016f2d08d1a3485422954dac7dd94170f3`;
- `REVIEW_PREFREEZE_v0_3.md` by Fable 5.2, SHA-256 `162550f8492dcaaf0baaabd6278b9a0b5fbd370b632e4ba5c938f3ca5d2088e7`.

It becomes binding only after a resolution check, the lead's approval of its exact bytes and an external timestamp.
- No truth of S1, S2 or S3 may be read for this analysis before that.
- The truth of S4's windows is the nuPlan development truth already read for CL474.

## 0 Origin, identities and what is claimed

- **Discovery.** CL474 is a post-hoc descriptive analysis on the AutoBot nuPlan development set (three seeds). It was designed after related development results had been seen. It is reported as exploratory.
- **Identity.** For the gain D and projection g of section 1, D ≤ g for every action.
  - Proof: for any vector a and non-zero vector b, convexity of the Euclidean norm gives |a| ≥ |b| + b̂·(a − b).
  - Take b = the baseline best-mode error at frame t and a = the action best-mode error at frame t. Then |b| − |a| ≤ −b̂·(a − b), where a − b is the displacement. If b = 0, the direction is zero and the inequality reads −|a| ≤ 0.
  - Averaging over the 30 frames and multiplying by 1000 gives D ≤ g.
  - The identity requires D and g to be computed from the same pair of trajectories. It holds for the own-window six-mode and Top-1 pairs. It does not hold for the fixed-baseline-mode variant or for donor directions.
- **Consequences.**
  1. D > 0 implies g > 0: agreement on gains is guaranteed and is not evidence.
  2. g < 0 implies D < 0: a negative projection certifies a harmful deletion.
  3. For D < 0, g < 0 holds exactly when the convexity gap g − D is smaller than |D|. Sign agreement does not show that the gap is small relative to |D|, so it is not evidence of approximate linearity.
- **What the replication tests.**
  1. L: among harmful deletions (D < −1 mm), the share with g < 0, i.e. the share of harmful deletions that the own-window projection flags. Equivalently, L is the Youden index TPR − FPR of the own-window projection sign, because its TPR is 1 by consequence 1.
  2. J_donor: the same Youden index for the projection on matched other windows' error directions, which the identity does not constrain.
- **Development values.**
  - L lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151] for the three seeds. These are outward-rounded bounds derived from the stored aggregates; the exact values come from anchor step 2.
  - Among actions whose best mode switches, the candidate values of L span about 0.10–0.27.
  - J_donor at development is not yet computed.
- **Not claimed.**
  - That the projection is a decision-time predictor; it uses the truth.
  - That "what determines the sign" is resolved in any decision-time sense.
  - Approximate linearity.
  - That the published magnitude result is reproduced. CL474's mean pooled Spearman of |D| against movement was 0.645; a range of 0.82–0.89 is reported in prior work. Comparability depends on verifying the published movement and aggregation definitions.
- **No registered element is changed.** No endpoint, band, population, report order or disclosure of any frozen registration changes. This addendum adds its own disclosure (section 7).

## 1 Definitions and conventions

Reference files (the files govern; a difference between this text and them is an error of this text):

| File | SHA-256 |
|---|---|
| `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
| `report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
| `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| New module `cl485_core.py` | fixed at freeze (section 8) |

1. **Population.** The site's frozen eligible windows with all first 30 scoring frames valid. S0 is the unique row with action type 0.
   - Use the original ledger order, the stored mode order, the first 30 output frames and the first two coordinates, in metres.
   - xy and truth are passed as float64.
2. **ADE.** `cl240_core.ade_mm`: 1000 × the sum of the 30 frame norms, divided by 30.
3. **Probability winner.** The first argmax of the stored probabilities cast to float64.
4. **Best mode.** For each row, the probability winner if its ADE equals the row minimum exactly; otherwise the first argmin (`cl474_core.py:11-16`).
5. **Gain, direction, displacement, projection, switch.** By `cl474_core.window_fields` and `project` (`:19-38`):
   - D = ADE(baseline best) − ADE(action best);
   - ê_t = unit vector of baseline best − truth, zero for a zero-error frame;
   - g = −1000 × (1/30) Σ_t (action best − baseline best)_t · ê_t;
   - switch = action best index ≠ baseline best index.
6. **Actions.** Primary: rows with `a_type == 1`, in every eligible window, including windows whose candidate count L_w is 0. L_w is the window quantity read at `cl474_run.py:138`; it is distinct from the statistic L.
   - A window without such rows contributes no actions.
   - Group `legal_delete` = deletions in windows with L_w ≥ 1. Group `replace` = rows with `a_type == 2`.
7. **Exact comparisons.** Every tier, criterion and gain-side comparison is made in exact rational arithmetic from integer counts. Printed values have three decimals. If a printed value equals a line that the exact value does not reach, more decimals are printed.

## 2 Primary statistic and readings

- **L_seed.** Among actions in the primary cell (six-mode, deletion) with D < −1 mm (strict): the count with g < 0 (strict), divided by the count of actions. g = 0 counts as a miss.
- **L.** The arithmetic mean of the three L_seed.
- **Empty support.** If any seed has no action with D < −1 mm, L is NA and no reading is made; the supports are reported.

| L | Reading at this site |
|---|---|
| L ≥ 0.80 | Confirmed: for most deletions that raise the error by more than 1 mm, the projection of the displacement on the window's own error direction (computed post hoc from the truth) is negative; a negative projection always implies a harmful deletion. |
| 0.50 ≤ L < 0.80 | Partly: the proportion is reported with the switched / not-switched split. The Confirmed sentence is not written. |
| L < 0.50 | Not confirmed at this site. |

- **Seed rule.** If any seed's L_seed lies outside the site's tier interval, the sentence carries "on average across seeds", and each seed's value is printed.
- **Tier lines.**
  - The lines 0.80 and 0.50 correspond to CL474's p lines 0.90 and 0.75 in the reference case q = 0.5 at each seed, through p = q + (1 − q)·L_seed.
  - They are used as fixed point-value criteria at every site. Actual gain prevalence can differ across seeds and sites.
  - They were adopted with the development L (0.913–0.923) already known.
- **Reporting.** Sites are read separately and never pooled. Every site is reported, whatever its reading.

## 3 Secondary statistics (per seed and seed mean)

3.1 **p (continuity with CL474), without a tier name.**
- Among actions with |D| > 1 mm, the fraction with np.sign(D) = np.sign(g) (`cl474_core.py:70-79, 108-111`).
- Always printed with: "agreement on gains (D > 0) is guaranteed by D ≤ g".
- Count self-check per seed: the p numerator equals the count of D > 1 mm plus the L numerator.

3.2 **Window-specificity (registered criterion for one sentence).**
- **Support.** Primary actions with |D| > 1 mm whose window has a non-empty donor pool.
- **Donor projections.** For each such action, keep its displacement and D. Apply each of the window's 20 donor draws' baseline unit directions (the donor's own best-mode direction for six-mode).
- **Rates.**
  - TPR_donor = the mean, over actions with D > 1 mm, of the share of the 20 donor projections that are > 0.
  - FPR_donor = the same over actions with D < −1 mm.
  - J_donor = TPR_donor − FPR_donor.
  - Over the same actions, the own-window J_own = TPR_own − FPR_own is also reported; it equals the L of this support.
- **Also reported per seed:**
  - q (the share of D > 0);
  - the donor agreement A = q·TPR_donor + (1 − q)·(1 − FPR_donor − Z), with Z the mean share of donor projections equal to zero among losses;
  - the majority rate max(q, 1 − q);
  - all supports.
- **Criterion.** |J_donor| ≤ 0.10 at every seed (inclusive).
- **Not evaluable** if, at any seed:
  - there are no donor-supported gains or no donor-supported losses;
  - more than 1% of the eligible windows have an empty pool;
  - a required value is unavailable.
- **When the sentence may be written.** Only at a site whose L reading is Confirmed and whose criterion is met (section 4). Otherwise J_donor is reported with "outside the registered range" or "not evaluable", and the reason.

3.3 **Gain-side check.**
- Among actions with D > 1 mm, the fraction with g > 0, for the own-window six-mode pair and the Top-1 pair of each group. It must be 1.
- An empty support gives NA.
- A value below 1 indicates an implementation fault: the site's scientific reading is withheld pending a ruling, and the fault is reported.
- The check is not applied to the fixed-baseline-mode variant or to donors.

3.4 **Switch.**
- The switch rate over all actions of the group, before the dead zone.
- L and p within switched and within not-switched actions, with supports. An empty split is NA.

3.5 **Displacement-to-error ratio.**
- For primary actions, r = mean_t |action best − baseline best| / mean_t |baseline best − truth|.
- r is undefined if the denominator is 0; such actions are counted and excluded from r only.
- The 0.50, 0.75 and 0.90 quantiles (`numpy.quantile`, method 'linear') are reported per seed for three sets: |D| > 1; loss hits (D < −1, g < 0); loss misses (D < −1, g ≥ 0).
- Seed means of like quantiles are reported. Descriptive only.

3.6 **Variants without a reading.** Each varies one dimension from the primary cell:
- switched / not switched;
- `legal_delete`;
- `replace`;
- the 0 mm dead zone (D < 0 for L, D > 0 for the check);
- Top-1 (own probability winner for gain and displacement, S0 Top-1 error direction, switch = change of probability winner);
- fixed-baseline-mode (displacement at the S0 six-mode winner's index; six-mode gain, direction and switch retained; the identity does not hold and the 3.1 sentence is not attached);
- window weighting (the fraction within each window with non-empty support, then the arithmetic mean over those windows; a window-weighted majority averages the window gain shares first);
- the fraction of actions passing the 1 mm cut (count |D| > 1 over all actions of the group).

3.7 **Full CL474 companion table.**
- The `Group.finish` output (`cl474_core.py:113-124`) for {top1, min6, fixed6} × {delete, legal_delete, replace}.
- It includes the per-window correlation summaries, the best-action agreement, the switch rate and pooled Spearman(D, g). It also includes Spearman(|D|, m) and Spearman(sign D, m), with m = the mean over the six same-index modes of the mean over 30 frames of the xy displacement from S0, × 1000 (`:28`).

3.8 **Descriptive bootstrap.**
- **Window order and site index.** In each site, use the eligible window identities sorted by UTF-8 bytes; n is their number. The ordered-ID digest must be identical across seeds; otherwise the paired intervals are NA and this is reported. site_index is 0 for the development row and 1–4 for S1–S4.
- **Draws.** Create `numpy.random.Generator(numpy.random.PCG64(numpy.random.SeedSequence([20261122, 35, site_index])))`. For replicates b = 0…999 in order, call `rng.integers(0, n, size=n, dtype=numpy.int64)` once. The same index vector is used for every seed.
- **Recomputation.** A window drawn k times contributes its counts k times; windows with zero contribution remain in the frame. Original actions, donor matches and their 20 draws stay fixed. L, p, q and J_donor are recomputed per replicate from counts.
- **Seed mean.** The seed-mean replicate is the mean of the three seeds' values with the same replicate number.
- **Intervals.** `numpy.quantile(..., [0.025, 0.975], method='linear')`. If the point estimate is unavailable or any replicate is undefined, the interval is NA with the reason; nothing is redrawn.
- **Use.** Intervals are descriptive, conditional on the fitted seeds, the donor assignments and window resampling. They change no reading. When an interval contains a line, the text says so.

## 4 Placement and sentences (fixed now)

- **Placement.** A separate table in the main text, titled "Pre-registered replication of an exploratory finding: sign of deletion effects", placed after each registration's existing report sequence.
  - Rows: the development discovery (exploratory), S1, S2, S3, S4, with the status column of section 5. All rows are printed, whatever their outcome.
  - It is not merged with the policy-endpoint tables and selects no other result for display.
- **Sentence A (always).** "On the AutoBot development set where the pattern was discovered, mean loss-side sign agreement was L = {L_dev or availability statement}."
- **Sentence B (S1 and S2 only, in that order).** One clause per site:
  - "At {site}, mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})"
  - add ", on average across seeds ({seed values})" when the seed rule applies;
  - an unavailable or withheld site is written as "At {site}, the reading is unavailable ({reason})".
  - If neither S1 nor S2 reaches 0.80, sentence B is preceded by "No confirmatory site reached the confirmation line L ≥ 0.80." Nothing is removed.
- **Sentence C (always).** "On the same held-out recordings as S2, the second architecture gave {the same clause form for S3}."
- **Sentence D (always).** "A same-sample check on the second architecture, on the development windows, gave {the same clause form for S4}; it is not an independent replication."
- **Sentence E (only for sites where L is Confirmed and the 3.2 criterion is met).** "At {site}, under {site donor rule}, the projection on matched other windows' error directions carried little sign information (Youden index {J_donor}, within ±0.10 at every seed), against {J_own} for the window's own direction."
- **Small cells.** Values subject to a site's small-cell rule are replaced by its suppression marker, and dependent sentences give the reason only.

## 5 Sites

| # | Site | Status |
|---|---|---|
| S1 | AutoBot, WOMD evaluation set, seeds 20261006/07/08 | Confirmatory |
| S2 | AutoBot, nuPlan held-out recordings, ego, three seeds | Confirmatory |
| S3 | Wayformer, the same held-out recordings, ego, three seeds | Secondary (architecture); S2 and S3 together are one independent sample |
| S4 | Wayformer, nuPlan development set, ego, three seeds | Pre-registered same-sample cross-architecture check; not an independent replication; not counted among confirmed sites |

**Donor rule, nuPlan sites (S2, S3, S4).**
- Use all the site's evaluated windows in sorted ID order, per architecture and seed. J₁ = the Top-1 S0 ADE against truth.
- Pools: `cl240_core.speed_tier` and `donor_pools`, i.e. same speed tier, different vehicle-day, positive donor J₁, ranked by (J₁, UTF-8 ID), up to 20 nearest eligible ranks.
- Draws: 20 with replacement by `cl240_core.stream(seed_no, k)`, with seed_no = 1, 2, 3 for 20261006, 20261007, 20261008 and k the zero-based sorted index. The same draws serve all definitions: the donor's Top-1 direction for Top-1, its six-mode direction otherwise.
- An empty pool follows section 6, replacing the exception at `cl474_run.py:129-130`.

**S1.**
- A new hook after item 12 in the WOMD reader computes everything inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`; `womdr/item12.py:54-58`).
- Donors are item 12's actual draws (`womdr/item12.py:71-73, 89-91`): window keys replace vehicle-days; same tier, positive J₁ and the rank rule are kept; the stream is `SeedSequence([20261118, 12, SEED_INDEX, lex[w]])`; J₁ is computed from Y0 − E.
- Item 12 and the hook both record a digest of the donor indices actually used, in recipient and draw order, as little-endian int64 into the final window list. An empty recipient contributes twenty −1 markers. The two digests must be equal before release.
- Outputs: per-seed counts, including per-replicate counts for 3.8, written only through rows added by a reader specification amendment. The frozen small-cell rule is applied before serialization. The joint reader forms seed means, readings and intervals.
- Required before the first formal read: the amended specification, the new mandatory stage, the release binding of this addendum, and an end-to-end stand-in with empty and non-empty pools, ties, cut boundaries, zero directions, switches and undefined ratios.

**S2.**
- Computed inside the single label join (`HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`, SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5), after policy choices and policy donor maps are sealed.
- Requires a versioned, reviewed amendment of that registration, bound at 7b. It includes: six-mode xy over 30 frames, six probabilities and action keys in the held-out ledgers; the join entry point; dependencies; the memory budget; permitted outputs.

**S3, S4.**
- A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`) binds the same items. It is time-stamped before the earlier of two events: the AutoBot held-out reveal, and the first formal Wayformer label.
- The module attaches only to each seed's pre-specified original-prediction scoring access, using Wayformer's own J₁ and action enumeration.

## 6 Empty donor pools

- Empty pools are counted over all eligible windows, once per window, including windows without an eligible deletion. Report the affected windows, all their deletion actions and those passing the cut.
- Own-window statistics keep every eligible action. Donor cells use only donor-supported actions, with their own denominators.
- Missing donor projections are never passed to a sign accumulator.

## 7 Disclosure (added by this addendum; frozen disclosure lists are not edited)

"We found the sign pattern post hoc on AutoBot nuPlan development windows. Own-window gain-side agreement follows from the inequality D ≤ g, and a negative projection always implies a harmful deletion. We pre-registered the loss-side and donor criteria for the WOMD evaluation set and the nuPlan held-out recordings. The Wayformer held-out analysis uses the same recordings as AutoBot, and the Wayformer development check reuses the discovery sample."

## 8 Implementation discipline

1. **Core.** `cl485_core.py` imports `cl474_core.py` unchanged. It may keep the per-group and per-window numerators, denominators and support metadata required by sections 2, 3, 5 and 6. It adds:
   - L, its supports and its switch split;
   - q, TPR, FPR, J and A for own and donor directions;
   - the gain-side check and the count self-check;
   - r;
   - the 3.6 variants;
   - empty-pool counts;
   - the bootstrap counts.

   Its SHA and its dependency and runtime versions are fixed at freeze. Each site adapter and its input / output schema is bound in that site's release record.
2. **Reference values.** None is typed by hand. Anchors are read by script from hash-bound files and logged.
3. **Anchor step 1 (before freeze, no truth).**
   - On the AutoBot nuPlan development ledgers, with `cl474_run.py`'s dry window list, dry truth and nuPlan draws, the new module reproduces the CL474 aggregates exactly.
   - On synthetic trajectories, every new statistic equals its analytic value: ties, cut boundaries, zero directions, switches, empty pools, undefined r, suppression, aligned bootstrap draws.
   - S1's item-12 draw and digest are verified on stand-ins separately.
4. **Anchor step 2 (after freeze, before every site read; three development-truth accesses, one per seed, approved 2026-11-22 12:31 and logged).**
   - **CL474 aggregates.** Require exact key, count, null-mask and numerical equality of `seeds.<s>.metrics`, `seed_mean` and `primary` with `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`), read by script. Also require equality of the existing donor and truth digests. New fields are kept in a separate output.
   - **Count check for L.** Read N, h, M from `seeds.<s>.metrics.min6.delete.sign.1.all`. Set H = round(N·h) and B = round(N·M). Require:
     - the observed eligible count = N;
     - the observed gain count P ∈ {B, N − B};
     - the loss-hit count = H − P;
     - N − P > 0;
     - L_seed = (H − P)/(N − P).
   - The development row is filled from these values.
   - A failure blocks every site read pending a ruling.
5. **Single read.** One authorized label access at the site's registered granularity; in-memory aggregation and further passes over permitted prediction inputs are allowed inside it.
   - A failure inside this addendum's module is caught at its boundary: its cells are NA with the reason, and the host read and every registered endpoint continue unchanged.
   - There is no re-read and no repair-and-rerun without a ruling.
   - Integrity or access failures follow the host pipeline's own stop rules.
6. **Release records.** Every difference between a site's implementation and the reference files, including empty-pool handling, is listed in the site's release record.

## 9 Not verified

- The held-out and Wayformer ledgers themselves (formats are registered only).
- The held-out reader entry point.
- Development J_donor (computed at anchor step 2).
- The published movement definition.
