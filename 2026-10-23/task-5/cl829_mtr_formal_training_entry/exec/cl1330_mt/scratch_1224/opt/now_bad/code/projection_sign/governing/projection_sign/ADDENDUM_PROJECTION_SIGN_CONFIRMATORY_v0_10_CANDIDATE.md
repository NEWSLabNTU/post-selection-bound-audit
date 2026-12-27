# Registration addendum v0.10 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects

v0.10 written 2026-11-22 14:44–14:47 (UTC+08:00). It applies to v0.9 (`4600a6e2…`) the three wording corrections adopted in `GATE_REBUTTAL03_REPLY.md` after the checker's reply to `REBUTTAL_03_CHECK_v0_8.md`. v0.9 applied the corrections of `GATE_SCIENTIFIC_CHECK_v0_8.md` (scientific check `CHECK_v0_8.md`, SHA-256 `c09b3711f80886288eb796ad4cd20664b8e073c7bb1a3d05772075a4faf34f5a`) to v0.8 (`42b0d6ec…`). v0.5–v0.7 are withdrawn.

v0.8 keeps the scientific core and moves implementation detail to an implementation specification that is bound at freeze (section 8). Changes of substance:
- the remainder bound and the bound-certified share K (sections 0 and 3);
- the donor comparison is reported as a descriptive table entry only.

The reasons are recorded in `RETROSPECTIVE_2026-11-22_review_driven_decisions.md` and `GATE_REBUTTAL_REPLY_RECHECK.md`.

**Binding conditions.** This addendum becomes binding only after a scientific check, the lead's approval of its exact bytes and an external timestamp. Until then, no truth of S1, S2 or S3 is read for this analysis. S4 uses the nuPlan development truth already read for CL474.

## 0 Origin, identities and claim

**Research question served.** Outside a narrow band (section 0), the sign of a deletion's effect on the error is fixed by the component of the prediction shift along the realised future error direction; inside the band the error magnitude can affect the sign. This offers a geometric account consistent with the prior finding that deletion effects were more predictable in magnitude than in sign (Beyond Accuracy, Park et al., NeurIPS 2026): outside the band the sign depends on the realised future error. This addendum measures how often the sign is fixed in this way at new sites. It does not itself test whether decision-time inputs can predict the error direction, or whether a policy can realise hindsight gains; those questions are outside this addendum.

**Discovery.** CL474 is a post-hoc descriptive analysis on the AutoBot nuPlan development set (three seeds), designed after related development results had been seen. It is exploratory.

**Quantities.** For one action, at each scoring frame t:
- e_t = baseline best-mode error (prediction − truth), in metres;
- δ_t = displacement of the action's best mode from the baseline best mode;
- D = 1000·mean_t(|e_t| − |e_t + δ_t|), in mm;
- g = −1000·mean_t ê_t·δ_t, with ê_t = e_t/|e_t| (zero if e_t = 0).

At each frame with non-zero baseline error, the contribution to g is the first-order change in gain along the displacement, i.e. the first-order reduction of the error norm. At a frame with zero baseline error that contribution is set to zero; such frames are counted (section 3).

**Identity and bound.** For each frame, 0 ≤ |e_t + δ_t| − |e_t| − ê_t·δ_t ≤ b_t, where b_t = min(|δ_t|²/(2|e_t|), 2|δ_t|), and b_t = 2|δ_t| when e_t = 0.
- The lower bound follows from convexity of the norm.
- The upper bound follows from concavity of the square root and from the triangle inequality.
- Averaging over the frames and multiplying by 1000 gives, in exact arithmetic,

  **g − B ≤ D ≤ g**, with B = 1000·mean_t b_t.

**Consequences.**
1. D > 0 implies g > 0. Agreement on gains is guaranteed and is not evidence.
2. g < 0 implies D < 0.
3. g > B implies D > 0.
4. The sign of D is therefore certified by g except in the band 0 ≤ g ≤ B. Every harmful deletion (D < 0) with g ≥ 0 lies in that band.

**What is tested at new sites.**
- L: among harmful deletions (D < −1 mm), the share with g < 0.
- K: among deletions with |D| > 1 mm, the share whose sign is certified by the bound (g < 0 or g > B).
- A descriptive donor comparison.

**Development values.**
- L_seed lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151] for seeds 20261006, 20261007 and 20261008 respectively. These are outward-rounded bounds from the stored aggregates; exact values come at anchor step 2.
- K and the donor values are not yet computed.

**Not claimed.**
- That g is a decision-time predictor (it uses the truth).
- Approximate linearity in magnitude.
- That the published magnitude result is reproduced. The CL474 pooled Spearman of |D| against movement was 0.645, against 0.82–0.89 in prior work. Comparability depends on the published definitions.

**Frozen registrations.** No registered element of any frozen registration changes.

## 1 Definitions (the reference files govern)

| File | SHA-256 |
|---|---|
| `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
| `report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
| `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |

1. **Population.** The site's frozen eligible windows with all first 30 scoring frames valid. S0 is the unique row with action type 0. Use the first 30 output frames and the first two coordinates, as float64.
2. **Coordinates.** The target agent's heading-aligned frame at prediction time, as produced by each site's pipeline. Each site's release record confirms this.
3. **Best mode, D, ê, g, switch.** As in `cl474_core.best_mode` and `window_fields` / `project` (`cl474_core.py:11-16, 19-38`). The probability winner is retained on an exact ADE tie; otherwise the first argmin is used.
4. **B.** As in section 0, computed from the same baseline and action best modes as D and g.
5. **Actions.**
   - Primary: rows with `a_type == 1` in every eligible window.
   - The window candidate count L_w is read at `cl474_run.py:138`; it is distinct from the statistic L.
6. **Comparisons.** Tier comparisons use exact rational arithmetic on integer counts.

## 2 Primary statistic and readings

**L_seed.** Among primary actions (six-mode, deletion) with D < −1 mm, the count with g < 0, divided by the count of those actions.

**Interpretable seeds.**
- S2–S4: the three registered seeds.
- S1: as in section 5.

**L.** The arithmetic mean of L_seed over the interpretable seeds. If any interpretable seed has no action with D < −1 mm, L is NA. In the sentences, "mean loss-side sign agreement" means L as defined here.

| L | Reading |
|---|---|
| L ≥ 0.80 | Confirmed: for most deletions that raise the error by more than 1 mm, the prediction shift has a positive component along the window's own realised error direction, i.e. to first order it moves the prediction further from the truth (g < 0); g < 0 always implies that the deletion raises the error. |
| 0.50 ≤ L < 0.80 | Partly confirmed; the value is reported with the switched / not-switched split. |
| L < 0.50 | Not confirmed at this site. |

**Seed rule.** If any interpretable seed's L_seed lies outside the site's tier interval, the reading carries "on average across seeds", and each seed's value is printed.

**Lines.**
- The lines are predictions from the discovery data. They correspond to CL474's p lines 0.90 / 0.75 in the reference case of a 0.5 gain share in each seed, through the within-seed identity p_i = q_i + (1 − q_i)·L_i.
- They were set with the development L (about 0.91–0.92) known; this is disclosed.

**Reporting.** Sites are read separately, never pooled, and all are reported.

## 3 Secondary statistics (per seed, and means over interpretable seeds)

1. **K, the bound-certified share.** Per seed, among primary actions with |D| > 1 mm, the share with g < 0 or g > B. K is the mean of these shares over the interpretable seeds; S1 with one passer reports the seed value only. Also reported:
   - the count in the band 0 ≤ g ≤ B and the distribution of D there;
   - the count with g = 0;
   - per seed, among windows contributing at least one primary action with |D| > 1 mm, the number of (window, scoring frame) pairs with exactly zero baseline best-mode error.

   K has no line.
2. **p.** Among primary actions with |D| > 1 mm, the share with sign(D) = sign(g). It is printed with "agreement on gains is guaranteed by D ≤ g" and given no tier name.
3. **Switch split.** L and K within switched and within not-switched actions (switch = change of best-mode index).
4. **Top-1 version.** L and K with the probability winner in place of the best mode, using the S0 Top-1 error direction.
5. **Donor comparison (descriptive table entry; no criterion and no dedicated sentence).**
   - On primary actions with |D| > 1 mm whose window has a non-empty donor pool, the donor directions replace ê_t.
   - Reported: the three-sign total variation TV_donor = ½ Σ_s |Δ_s|, where Δ_s = rate of sign s among gains − rate among losses, together with the three Δ_s. The own-direction values TV_own and Δ_s,own are computed on the same actions.
   - For one projection sign under equal class priors, the optimal balanced accuracy is (1 + TV)/2.
   - Donor rules are in section 5.
6. **CL474 companion table.** The `Group.finish` output (`cl474_core.py:113-124`) for {top1, min6, fixed6} × {delete, legal_delete, replace}, for continuity with CL474.
7. **Intervals.** Descriptive 95% window-cluster bootstrap percentile intervals for L, K, p and TV, with donor draws held fixed. The procedure is fixed in the implementation specification. Intervals change no reading.

## 4 Placement and sentences

**Table.** A separate main-text table, "Pre-registered replication of an exploratory finding: sign of deletion effects", with rows for the development discovery (exploratory), S1, S2, S3 and S4. Every row is printed, whatever its outcome. It is not merged with the policy-endpoint tables.

**Sentences.**
- **A (always):** "On the AutoBot development set where the pattern was discovered, mean loss-side sign agreement was L = {value}."
- **B (S1 and S2, in that order):** "At {site}, mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})."
  - Add the seed qualifier when the seed rule applies.
  - Add the S1 two-of-three label where section 5 requires it.
  - An unavailable site is written as "At {site}, the reading is unavailable ({reason})."
  - Only if both S1 and S2 have a reading and neither reaches 0.80, B is preceded by "No confirmatory site reached the confirmation line L ≥ 0.80."
- **C (always):** "On the same held-out recordings as S2, the second architecture gave {B's clause form for S3}."
- **D (always):** "A same-sample check on the second architecture, on the development windows, gave {B's clause form for S4}; it is not an independent replication."
- **K (each site with a site value):** "Among deletions with |D| > 1 mm, the mean across interpretable seeds of the fraction satisfying g < 0 or g > B was K = {value} (seed range {min}–{max}). Either condition guarantees that D and g have the same sign." Section 5's two-of-three label and single-passer rule apply.

**Small cells.** Values covered by a site's small-cell rule are suppressed, and dependent sentences give the reason only.

## 5 Sites

| # | Site | Status |
|---|---|---|
| S1 | AutoBot, WOMD evaluation set, seeds 20261006/07/08 | Confirmatory |
| S2 | AutoBot, nuPlan held-out recordings, ego | Confirmatory |
| S3 | Wayformer, the same held-out recordings | Secondary (architecture); S2 and S3 together are one independent sample |
| S4 | Wayformer, nuPlan development set | Pre-registered same-sample check; not an independent replication |

**S1 seeds.**
- The interpretable seeds are those that pass the host usability gate (`SPEC_WOMD_READER_v0_3.md`, SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`, row 007 and line 59). A gate value of NA counts as a fail.
- Site means and readings exist only with at least two passers.
- With exactly two, every table and sentence showing combined results carries "two of three registered seeds passed the usability gate".
- With one, only that seed's values are reported and no reading is made.
- Failed seeds are printed as "archived, not interpreted".

**S1 computation.**
- A new hook after item 12 in the WOMD reader computes all quantities inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`, `womdr/item12.py:54-58`).
- Donor directions come from item 12's actual draws (`womdr/item12.py:71-73, 89-91`).
- Outputs are written only through rows added by a reader specification amendment.

**S2.**
- Computed inside the single label join of `HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` (SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5), after policy choices are sealed.
- Requires a versioned amendment of that registration, bound at 7b, which adds the needed ledger fields and outputs.

**S3, S4.**
- A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`) binds the same items.
- It is time-stamped before the earlier of: the AutoBot held-out reveal, and the first formal Wayformer label.

**Donor rule, nuPlan sites.**
- `cl240_core.speed_tier` and `donor_pools`: same speed tier, different vehicle-day, ranked by baseline Top-1 error, up to 20 nearest.
- 20 draws per window by `cl240_core.stream(seed_no, k)`.

**Empty pools.**
- A window with an empty pool keeps all its actions in L, K and p, and contributes nothing to the donor entry.
- Empty-pool windows are counted and reported. This replaces the exception at `cl474_run.py:129-130`.

## 6 Disclosure (added by this addendum)

"We found the sign pattern post hoc on AutoBot nuPlan development windows. The inequality g − B ≤ D ≤ g holds by construction; it guarantees agreement on gains and certifies the sign wherever g < 0 or g > B. We pre-registered the loss-side criterion for the WOMD evaluation set and the nuPlan held-out recordings. The Wayformer held-out analysis uses the same recordings as AutoBot, and the Wayformer development check reuses the discovery sample. Before registration we knew approximate development ranges of the donor positive-rate difference (about 0.004–0.045, assuming no exact-zero projections). We considered converting an earlier 0.05 agreement tolerance into a 0.10 tolerance on that difference, and registered instead a descriptive donor comparison without a threshold. Development values are not counted as a test."

## 7 Discipline for truth reads

1. **Reference values.** Read by script from hash-bound files and logged; none is typed by hand.
2. **Anchor step 1 (before freeze, no truth).**
   - On the AutoBot nuPlan development ledgers with `cl474_run.py`'s dry truth, the new module reproduces the CL474 aggregates exactly.
   - On synthetic trajectories, every new statistic equals its analytic value, including g − B ≤ D ≤ g.
3. **Anchor step 2 (after freeze, before any site read).** Three development-truth accesses, one per seed, approved 2026-11-22 12:31 and logged.
   - **CL474 aggregates.** `seeds.<s>.metrics`, `seed_mean` and `primary` equal `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`).
   - **Integer check of L.** Read N, h and M from `seeds.<s>.metrics.min6.delete.sign.1.all`; set H = round(N·h) and B₀ = round(N·M). Require:
     - the observed gain count P ∈ {B₀, N − B₀};
     - loss hits = H − P;
     - L_seed = (H − P)/(N − P).
   - **Bound check.** No action violates g − B ≤ D ≤ g, beyond a floating-point tolerance fixed in the implementation specification.
   - The development row is filled from these values.
   - Any failure blocks all site reads pending a ruling.
4. **Single read.** One authorized label access per site and seed. A failure of this addendum's computation does not stop the host's registered endpoints. There is no re-read without a ruling.
5. **Implementation specification.** The implementation specification and the module code are hash-bound at freeze. Executors follow check discipline v1 (`DISPATCH_CHECK_DISCIPLINE_v1.md`, SHA-256 `cdb9750d97e0069113934a393bc3d03de4e661d32fe76d29e43bdb4b17822924`).

## 8 Not verified

- The held-out and Wayformer ledgers.
- The held-out reader entry point.
- Exact development L, K and donor values (computed at anchor step 2).
- The published movement definition.
