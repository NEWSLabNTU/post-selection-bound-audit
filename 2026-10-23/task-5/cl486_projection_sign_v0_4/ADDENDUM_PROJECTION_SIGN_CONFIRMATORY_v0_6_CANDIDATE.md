# Registration addendum v0.6 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects

v0.5 was drafted 2026-11-22 about 13:10–13:14 (UTC+08:00; its header "13:12–13:30" was not clock-checked and is wrong). v0.6 (13:20–13:23, clock checked 13:22:25) applies the six required changes of `RESOLUTION_CHECK_v0_5.md` (SHA-256 `a7ab418cdfa0d2454bef782819cd9d2843332d1777653710b2a58d7faf686f41`) and its stand-in suggestion to v0.5 (`cedef560…`). v0.5 superseded v0.4 (`3d777871…`) after the following inputs:
- the resolution check `RESOLUTION_CHECK_v0_4.md`, SHA-256 `fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0`;
- round-36 consultations: Codex `4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7`, Fable 5.2 `f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521`;
- rulings of 12:31 and 13:08.

It becomes binding only after a resolution check, the lead's approval of its exact bytes and an external timestamp.
- No truth of S1, S2 or S3 may be read for this analysis before that.
- The truth of S4's windows is the nuPlan development truth already read for CL474.

## 0 Origin, identities and what is claimed

- **Discovery.** CL474 is a post-hoc descriptive analysis on the AutoBot nuPlan development set (three seeds). It was designed after related development results had been seen. It is reported as exploratory.
- **Identity.** For the gain D and projection g of section 1, D ≤ g for every action.
  - Proof: for any vector a and non-zero vector b, convexity of the Euclidean norm gives |a| ≥ |b| + b̂·(a − b).
  - Take b = the baseline best-mode error at frame t and a = the action best-mode error at frame t. Then |b| − |a| ≤ −b̂·(a − b), where a − b is the displacement. If b = 0, the direction is zero and the inequality reads −|a| ≤ 0.
  - Averaging over the 30 frames and multiplying by 1000 gives D ≤ g, in exact arithmetic.
  - The identity requires D and g to be computed from the same pair of trajectories. It holds for the own-window six-mode and Top-1 pairs. It does not hold for the fixed-baseline-mode variant or for donor directions.
- **Consequences.**
  1. D > 0 implies g > 0: agreement on gains is guaranteed and is not evidence.
  2. g < 0 implies D < 0: a negative projection certifies a harmful deletion.
  3. For D < 0, g < 0 holds exactly when the convexity gap g − D is smaller than |D|. Sign agreement does not show that the gap is small relative to |D|, so it is not evidence of approximate linearity.
- **What the replication tests.**
  1. L: among harmful deletions (D < −1 mm), the share with g < 0 (strict), i.e. the share of harmful deletions that the own-window projection flags.
  2. A descriptive comparison: whether the sign of the projection on matched other windows' error directions separates gains from losses (section 3.2). The identity does not constrain this.
- **Development values.**
  - L lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151] for the three seeds. These are outward-rounded bounds derived from the stored aggregates; the exact values come from anchor step 2.
  - Among actions whose best mode switches, the candidate values of L span about 0.10–0.27.
  - From the same aggregates, assuming no donor projection is exactly zero, the donor positive-rate difference J (section 3.2) lies within [0.023, 0.043], [0.004, 0.038] and [0.022, 0.045], outward-rounded. These bounds were known before this addendum was written; exact values come from anchor step 2.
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
2. **Coordinates.** All trajectories, truths and directions are in the target agent's heading-aligned frame at prediction time, as produced by each site's pipeline. Donor directions are applied frame by frame (frame t of the donor to frame t of the recipient), with no further rotation.
3. **ADE.** `cl240_core.ade_mm`: 1000 × the sum of the 30 frame norms, divided by 30.
4. **Probability winner.** The first argmax of the stored probabilities cast to float64.
5. **Best mode.** For each row, the probability winner if its ADE equals the row minimum exactly; otherwise the first argmin (`cl474_core.py:11-16`).
6. **Gain, direction, displacement, projection, switch.** By `cl474_core.window_fields` and `project` (`:19-38`):
   - D = ADE(baseline best) − ADE(action best);
   - ê_t = unit vector of baseline best − truth, zero for a zero-error frame;
   - g = −1000 × (1/30) Σ_t (action best − baseline best)_t · ê_t;
   - switch = action best index ≠ baseline best index.
7. **Actions.** Primary: rows with `a_type == 1`, in every eligible window, including windows whose candidate count L_w is 0. L_w is the window quantity read at `cl474_run.py:138`; it is distinct from the statistic L.
   - A window without such rows contributes no actions.
   - Group `legal_delete` = deletions in windows with L_w ≥ 1. Group `replace` = rows with `a_type == 2`.
8. **Exact comparisons.** Every tier and gain-side comparison is made in exact rational arithmetic from integer counts. Printed values have three decimals. If a printed value equals a line that the exact value does not reach, more decimals are printed.
9. **Finite inputs.** Before any statistic is computed, every required input value is checked to be finite. A non-finite required value makes the affected cells and everything that depends on them NA, with the reason. The population is not reduced.

## 2 Primary statistic and readings

- **L_seed.** Among actions in the primary cell (six-mode, deletion) with D < −1 mm (strict): the count with g < 0 (strict), divided by the count of actions. g = 0 counts as a miss.
- **Interpretable seeds.**
  - nuPlan sites (S2–S4): the three registered seeds.
  - S1: the seeds that pass the host usability gate (section 5, S1).
- **L.** The arithmetic mean of L_seed over the site's interpretable seeds.
- **Empty support.** If an interpretable seed has no action with D < −1 mm, L is NA and no reading is made; the supports are reported.

| L | Reading at this site |
|---|---|
| L ≥ 0.80 | Confirmed: for most deletions that raise the error by more than 1 mm, the projection of the displacement on the window's own error direction (computed post hoc from the truth) is negative; for the paired own-window trajectories D ≤ g holds in exact arithmetic, so an exactly negative projection implies a harmful deletion. |
| 0.50 ≤ L < 0.80 | Partly: the proportion is reported with the switched / not-switched split. The Confirmed sentence is not written. |
| L < 0.50 | Not confirmed at this site. |

- **Seed rule.** If any interpretable seed's L_seed lies outside the site's tier interval, the sentence carries "on average across seeds", and each seed's value is printed.
- **Tier lines.**
  - With q_full the share of D > 0 among primary actions with |D| > 1 mm, the per-seed identity p = q_full + (1 − q_full)·L_seed holds whenever losses exist.
  - The lines 0.80 and 0.50 correspond to CL474's p lines 0.90 and 0.75 in the reference case q_full = 0.5 at each seed.
  - They are used as fixed point-value criteria at every site. Actual gain prevalence can differ across seeds and sites.
  - They were adopted with the development L (0.913–0.923) already known.
- **Reporting.** Sites are read separately and never pooled. Every site is reported, whatever its reading.

## 3 Secondary statistics (per seed; seed means over interpretable seeds)

3.1 **p (continuity with CL474), without a tier name.**
- Among actions with |D| > 1 mm, the fraction with np.sign(D) = np.sign(g) (`cl474_core.py:70-79, 108-111`).
- Always printed with: "agreement on gains (D > 0) is guaranteed by D ≤ g for the paired own-window trajectories in exact arithmetic".
- Count self-check per seed: the p numerator equals the count of D > 1 mm plus the L numerator.

3.2 **Donor comparison (descriptive; no criterion).**
- **Support.** Primary actions with |D| > 1 mm whose window has a non-empty donor pool ("donor-supported actions").
- **Donor projections.** For each such action, keep its displacement and D. Apply each of the window's 20 donor draws' baseline unit directions (the donor's own best-mode direction for six-mode). This gives 20 donor projections per action.
- **Sign rates per class.**
  - For each sign s ∈ {−, 0, +}, the rate among gains (D > 1 mm) is the mean over gains of the share of the action's 20 donor projections with that sign. The rate among losses (D < −1 mm) is defined the same way.
  - Δ_s = rate among gains − rate among losses.
- **Statistics reported.**
  - TV_donor = ½ (|Δ₊| + |Δ₀| + |Δ₋|).
  - J_donor = Δ₊.
  - The three Δ_s.
  - TPR_d (the gain rate of +), FPR_d (the loss rate of +) and the zero rates Z_d,gain and Z_d,loss.
- **Own direction on the same actions.** The same quantities are computed with one sign per action from the own-window projection g: TV_own, J_own, Δ_s,own and Z_own,loss. Also reported:
  - L_supported, the L of these actions;
  - the identity J_own = L_supported + Z_own,loss. The gain side of J_own is guaranteed by D ≤ g, so the empirical content of J_own is the loss side.
- **Also reported per seed:**
  - q_supported (the share of D > 0 among donor-supported actions) and q_full (section 2);
  - the donor agreement A = q_supported·TPR_d + (1 − q_supported)·(1 − FPR_d − Z_d,loss);
  - the majority rate max(q_supported, 1 − q_supported);
  - all supports;
  - the counts of windows with empty pools (section 6).
- **Evaluable** at a seed if:
  - there is at least one donor-supported gain and one donor-supported loss;
  - at most 1% of the seed's eligible windows have an empty pool, judged once on the original sample;
  - every required value is available.
- **Interpretation.** For a rule observing one projection sign under equal class priors, the optimal balanced accuracy is (1 + TV)/2; its absolute improvement over chance is TV/2. No value of TV_donor is registered as "small" or "large".
- **The 1% rule gates sentence E only.** A seed exceeding 1% empty-pool windows is marked, on the original sample, as not eligible for sentence E. Its descriptive points and intervals are still reported under this section and 3.8 whenever their own denominators and release conditions are met. Each cell is set NA only by its own support, fault and suppression rules. If an interval is NA only because a replicate lacked a class, the table states the reason; eligibility of the point for sentence E is judged on the original sample. Suppression under section 4 takes precedence.

3.3 **Gain-side check.**
- Among actions with D > 1 mm, the fraction with g > 0, for the own-window six-mode pair and the Top-1 pair of each group. It must be 1.
- An empty support gives NA.
- A value below 1 in this 1 mm check indicates an implementation fault: the site's scientific reading is withheld pending a ruling, and the fault is reported.
- The check is not applied to the fixed-baseline-mode variant or to donors.
- The 0 mm version (D > 0) is reported descriptively with raw counts and misses, and never triggers withholding, because floating-point rounding can produce D slightly above 0 with g slightly below 0 when both are 0 in exact arithmetic.

3.4 **Switch.**
- The switch rate over all actions of the group, before the dead zone.
- L and p within switched and within not-switched actions, with supports. An empty split is NA.

3.5 **Displacement-to-error ratio.**
- For primary actions, r = mean_t |action best − baseline best| / mean_t |baseline best − truth|.
- r is undefined if the denominator is 0; such actions are counted and excluded from r only.
- The 0.50, 0.75 and 0.90 quantiles (`numpy.quantile`, method 'linear') are reported per seed for three sets: |D| > 1; loss hits (D < −1, g < 0); loss misses (D < −1, g ≥ 0).
- An empty set gives NA for its quantiles only.
- Seed means of like quantiles are reported. Descriptive only.

3.6 **Variants without a reading.** Each varies one dimension from the primary cell:
- switched / not switched;
- `legal_delete`;
- `replace`;
- the 0 mm dead zone (D < 0 for L);
- Top-1 (own probability winner for gain and displacement, S0 Top-1 error direction, switch = change of probability winner);
- fixed-baseline-mode (displacement at the S0 six-mode winner's index; six-mode gain, direction and switch retained; the identity does not hold and the 3.1 sentence is not attached);
- window weighting (the fraction within each window with non-empty support, then the arithmetic mean over those windows; a window-weighted majority averages the window gain shares first);
- the fraction of actions passing the 1 mm cut (count |D| > 1 over all actions of the group).

3.7 **Full CL474 companion table.**
- The `Group.finish` output (`cl474_core.py:113-124`) for {top1, min6, fixed6} × {delete, legal_delete, replace}.
- It includes the per-window correlation summaries, the best-action agreement, the switch rate and pooled Spearman(D, g). It also includes Spearman(|D|, m) and Spearman(sign D, m), with m = the mean over the six same-index modes of the mean over 30 frames of the xy displacement from S0, × 1000 (`:28`).

3.8 **Descriptive bootstrap.**
- **Window order and site index.** In each site, use the eligible window identities sorted by UTF-8 bytes; n is their number.
  - The ordered-ID digest is the SHA-256 of the concatenation, over sorted IDs, of each ID's UTF-8 byte length as an unsigned 64-bit little-endian integer followed by its bytes.
  - site_index is 0 for the development row and 1–4 for S1–S4.
- **Draws.** For each seed, create `numpy.random.Generator(numpy.random.PCG64(numpy.random.SeedSequence([20261122, 35, site_index])))`. For replicates b = 0…999 in order, call `rng.integers(0, n, size=n, dtype=numpy.int64)` once.
  - If the site has at least two interpretable seeds and the ordered-ID digest is identical across them, the index vectors are identical and the seed-mean interval is formed from replicate-wise seed means. With one interpretable seed there is no seed-mean interval.
  - Otherwise each seed uses its own ordered IDs and n with a freshly initialised generator of the same seed sequence. Per-seed intervals are reported and the seed-mean interval is NA, with the reason.
- **Recomputation.**
  - A window drawn k times contributes its counts k times; windows with zero contribution remain in the frame.
  - Original actions, donor matches and their 20 draws stay fixed.
  - L, p, q_full, q_supported, TV and the Δ_s for both directions, and J_donor are recomputed per replicate from counts.
  - The 1% empty-pool rule is not re-applied to replicates. A replicate quantity is undefined only if its own denominator is zero.
- **Intervals.** `numpy.quantile(..., [0.025, 0.975], method='linear')`. If the point estimate is unavailable or any replicate of that quantity is undefined, that interval and any seed-mean interval depending on it are NA with the reason; nothing is redrawn.
- **Use.** Intervals are descriptive, conditional on the fitted seeds, the donor assignments and window resampling. They change no reading. When an interval contains a tier line, the text says so.
- **Small cells.** Each per-replicate component records the number of distinct supporting windows. A site's small-cell rule is applied, before any write, to every value from which a suppressed cell could be recovered: per-replicate components, cross-seed combinations and intervals.

## 4 Placement and sentences (fixed now)

- **Placement.** A separate table in the main text, titled "Pre-registered replication of an exploratory finding: sign of deletion effects", placed after each registration's existing report sequence.
  - Rows: the development discovery (exploratory), S1, S2, S3, S4, with the status column of section 5. All rows are printed, whatever their outcome.
  - S1 seeds that fail the usability gate are printed, marked "archived, not interpreted", and enter no mean or sentence.
  - The table is not merged with the policy-endpoint tables and selects no other result for display.
- **Sentence A (always).** "On the AutoBot development set where the pattern was discovered, mean loss-side sign agreement was L = {L_dev or availability statement}."
- **Sentence B (S1 and S2 only, in that order).** One clause per site:
  - "At {site}, mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})"
  - add ", on average across seeds ({seed values})" when the seed rule applies;
  - for S1 with exactly two interpretable seeds, add "(two of three registered seeds passed the usability gate)";
  - for S1 with one interpretable seed, write "At WOMD, one of three registered seeds passed the usability gate; its value was {value} and no reading is made";
  - an unavailable or withheld site is written as "At {site}, the reading is unavailable ({reason})".
  - Only if both S1 and S2 have a reading and neither reaches 0.80, sentence B is preceded by "No confirmatory site reached the confirmation line L ≥ 0.80."
- **Sentence C (always).** "On the same held-out recordings as S2, the second architecture gave {the same clause form for S3}."
- **Sentence D (always).** "A same-sample check on the second architecture, on the development windows, gave {the same clause form for S4}; it is not an independent replication."
- **Sentence E (only for sites whose L reading is Confirmed and whose donor comparison is evaluable at every interpretable seed).** "At {site}, on actions whose window had matched donors, the sign of the projection on matched other windows' error directions separated gains from losses with total variation {TV_donor seed mean} (seed range {min}–{max}), against {TV_own seed mean} (seed range {min}–{max}) for the window's own direction."
  - Intervals are given in the table.
  - At other sites the donor values are reported in the table only, with the reason the sentence is not written.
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
- **Interpretable seeds.** Those passing the host usability gate (`SPEC_WOMD_READER_v0_3.md`, SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`, row 007 and line 59). A seed whose gate is NA fails.
  - Site means, mean intervals and readings exist only with at least two passers.
  - With exactly two passers, every table, interval and sentence that shows their combined results carries the host label "two of three registered seeds passed the usability gate".
  - With one passer, only that seed's releasable point values and per-seed intervals are filled; every combined field is NA and no reading or sentence E is made. If its values are not releasable (empty support, suppression or fault), sentence B reports only the number of passers and the reason.
  - With none, the site is NA.
  - Failed seeds' values are archived, not interpreted.
- **Hook.** A new hook after item 12 in the WOMD reader computes everything inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`; `womdr/item12.py:54-58`).
- **Donors.** Item 12's actual draws (`womdr/item12.py:71-73, 89-91`): window keys replace vehicle-days; same tier, positive J₁ and the rank rule are kept; the stream is `SeedSequence([20261118, 12, SEED_INDEX, lex[w]])`; J₁ is computed from Y0 − E.
  - Item 12 and the hook both record a digest of the donor indices actually used, in recipient and draw order, as little-endian int64 into the final window list. An empty recipient contributes twenty −1 markers.
  - The two digests must be equal. If they differ, this addendum's S1 cells are not released (NA, with the reason). Host results are unaffected.
- **Outputs.** Per-seed counts, including per-replicate counts for 3.8, written only through rows added by a reader specification amendment. The frozen small-cell rule is applied before serialization. The joint reader forms seed means, readings and intervals, using the host's seed status.
- **Required before the first formal read:**
  - the amended specification;
  - the new mandatory stage;
  - the release binding of this addendum;
  - an end-to-end stand-in with empty and non-empty pools, ties, cut boundaries, zero directions, switches, undefined ratios, repeated bootstrap windows, a failed-gate seed, and injected module and host faults. It also asserts three published-output cases: two releasable passers (B, E and the combined table all carry the two-of-three label); the same case with one passer (per-seed intervals present, every combined field NA); two passers with at most four supporting scenes (host suppression applied before writing).

**S2.**
- Computed inside the single label join (`HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`, SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5), after policy choices and policy donor maps are sealed.
- Requires a versioned, reviewed amendment of that registration, bound at 7b. It includes: six-mode xy over 30 frames, six probabilities and action keys in the held-out ledgers; the join entry point; dependencies; the memory budget; permitted outputs.

**S3, S4.**
- A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`) binds the same items. It is time-stamped before the earlier of two events: the AutoBot held-out reveal, and the first formal Wayformer label.
- The module attaches only to each seed's pre-specified original-prediction scoring access, using Wayformer's own J₁ and action enumeration.

## 6 Empty donor pools

- Empty pools are counted over all eligible windows, once per window, including windows without an eligible deletion. Report the affected windows, all their deletion actions and those passing the cut.
- Own-window statistics keep every eligible action. Donor cells use only donor-supported actions, with their own denominators.
- Missing donor projections are never passed to a sign accumulator. An implementation reusing `cl474_core.Group` uses one instance over all windows for own-window statistics and a second instance over donor-supported windows only for donor statistics.

## 7 Disclosure (added by this addendum; frozen disclosure lists are not edited)

"We found the sign pattern post hoc on AutoBot nuPlan development windows. Own-window gain-side agreement follows from the inequality D ≤ g, which holds in exact arithmetic for the paired own-window trajectories, so an exactly negative projection implies a harmful deletion. We pre-registered the loss-side criterion for the WOMD evaluation set and the nuPlan held-out recordings. The Wayformer held-out analysis uses the same recordings as AutoBot, and the Wayformer development check reuses the discovery sample. Before registration we knew approximate development ranges of the donor positive-rate difference (about 0.004–0.045, under an assumption of no exact-zero projections). We considered translating an earlier 0.05 agreement tolerance into a 0.10 tolerance on the donor positive-rate difference under balanced prevalence and no zero projections. The earlier benchmark was mis-specified. We registered a descriptive three-sign comparison without a donor threshold. Development values are not counted as a test of it."

## 8 Implementation discipline

1. **Core.** `cl485_core.py` imports `cl474_core.py` unchanged. It may keep the per-group and per-window numerators, denominators and support metadata required by sections 2, 3, 5 and 6. It adds:
   - L, its supports and its switch split;
   - q_full and q_supported;
   - the three-sign rates, TV, Δ_s, J, TPR, FPR, zero rates and A for own and donor directions on donor-supported actions;
   - L_supported;
   - the gain-side check and the count self-check;
   - r;
   - the 3.6 variants;
   - empty-pool counts;
   - the bootstrap counts with distinct-window counts.

   Its SHA and its dependency and runtime versions are fixed at freeze. Each site adapter and its input / output schema is bound in that site's release record.
2. **Reference values.** None is typed by hand. Anchors are read by script from hash-bound files and logged.
3. **Checks are never edited to pass.** If any comparison or check reports a mismatch, the executor stops and reports the mismatching items. Any change to a check script is listed in the report, with the number and identity of the items it actually compares.
4. **Anchor step 1 (before freeze, no truth).**
   - On the AutoBot nuPlan development ledgers, with `cl474_run.py`'s dry window list, dry truth and nuPlan draws, the new module reproduces the CL474 aggregates exactly. The dry run covers the stride subset only.
   - On synthetic trajectories, every new statistic equals its analytic value: ties, cut boundaries, zero directions including exact-zero own and donor projections, switches, empty pools, undefined r, non-finite inputs, suppression, aligned bootstrap draws and repeated windows.
   - S1's item-12 draw and digest are verified on stand-ins separately.
5. **Anchor step 2 (after freeze, before every site read; three development-truth accesses, one per seed, approved 2026-11-22 12:31 and logged).**
   - **CL474 aggregates.** Require exact key, count, null-mask and numerical equality of `seeds.<s>.metrics`, `seed_mean` and `primary` with `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`), read by script. Also require equality of the existing donor and truth digests. New fields are kept in a separate output.
   - **Count check for L.** Read N, h, M from `seeds.<s>.metrics.min6.delete.sign.1.all`. Set H = round(N·h) and B = round(N·M). Require:
     - the observed eligible count = N;
     - the observed gain count P ∈ {B, N − B};
     - the loss-hit count = H − P;
     - N − P > 0;
     - L_seed = (H − P)/(N − P).
   - **Donor bounds.** The exact development J_donor lies within the section 0 bounds whenever the observed donor zero rates are 0.
   - The development row is filled from these values.
   - A failure blocks every site read pending a ruling; it is never converted to a local NA.
6. **Single read and failures.** One authorized label access at the site's registered granularity; in-memory aggregation and further passes over permitted prediction inputs are allowed inside it.
   - Expected empty supports, undefined ratios and suppression affect only the quantity concerned and its dependents.
   - A locatable non-finite input, an empty support or suppression propagates only to the cells that depend on it; the population is kept.
   - A seed mean requires the quantity at every interpretable seed; if any is missing, that mean and its dependents are NA. A missing cell does not remove a seed from the interpretable set, and no remaining seed substitutes for it.
   - Only a failure of this addendum's module that cannot be isolated makes all of that call's new cells NA, with the reason. The host read and every registered endpoint continue unchanged.
   - A failed count self-check withholds this addendum's scientific readings at that site.
   - Integrity, access or write failures of the host follow the host pipeline's own stop rules.
   - There is no re-read and no repair-and-rerun without a ruling.
7. **Release records.** Every difference between a site's implementation and the reference files, including empty-pool handling, is listed in the site's release record.

## 9 Not verified

- The held-out and Wayformer ledgers themselves (formats are registered only).
- The held-out reader entry point.
- Exact development J_donor and the donor zero rates (computed at anchor step 2).
- The published movement definition.
- That every site pipeline's coordinates are heading-aligned. This is verified in the code for the UniTraj chain and stated in the WOMD specification; each site's release record confirms it.
