# Registration addendum (DRAFT v0.2, not frozen, not registered): confirmatory replication of the projection–sign result

Drafted 2026-11-22 11:57 (UTC+08:00) by the reviewer. It supersedes v0.1 (`8994d3c0…`). Nothing here is binding until a later version is approved by the lead and time-stamped. No truth of any site named here may be read for this analysis before that.

Changes from v0.1 follow two read-only surveys:
- `SURVEY_CL483_BINDING.md`, SHA-256 `3a91d08a1e09e708fd870100ebc59859a135822677ec4fc56d9c5629251228cc` (held-out set and Wayformer);
- `SURVEY_PROJECTION_SIGN_MODULE.md`, SHA-256 `e69129fcacdc5653cda754ac0b124f889be21917a6aac1ec10a02094af2912de` (WOMD reader).

Items marked **[OPEN]** are decided after consultation round 35.

## 0 Origin and status

- **Discovery.** CL474 (nuPlan development set, AutoBot, three seeds) was a post-hoc descriptive analysis. It was designed after related development results had been seen. It stays exploratory and is reported as "found on the development set".
- **Purpose.** Register the same analysis, before any read, on data whose truth has not been read for it.
- **Unchanged.** No registered endpoint, band, population, order of report or disclosure of any frozen registration is changed. This addendum adds its own disclosure sentence. It does not edit the frozen disclosure lists.

## 1 Definitions

Reference implementation (the files govern; a difference between this text and them is an error of this text):

| File | SHA-256 |
|---|---|
| `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl474_run.py` (group selection, donors, seed loop) | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
| `report.py` (seed mean and tier) | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
| `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |

Trajectories are in metres. All gains and projections are in mm. For one system (model × dataset × seed) and one window with baseline row S0 and truth y over the 30 scoring frames, all of which must be valid:

1. **ADE.** For each action and mode, 1000 × the mean over the 30 frames of the Euclidean xy distance to y, computed by `cl240_core.ade_mm`. Other scoring paths of a reader are not used for this analysis.
2. **Best mode.** k*(a) is the mode with the smallest ADE. On an exact tie, the probability-winning mode is taken if it is among the minimizers; otherwise the lowest index (`cl474_core.py:11-16`). S0 and each action choose separately.
3. **Gain.** D6(a) = ADE_{k*(S0)}(S0) − ADE_{k*(a)}(a) (`:22-27`).
4. **Direction.** ê_t is the per-frame unit vector of Y_{k*(S0)}(S0)_t − y_t; zero where that error is exactly zero (`:6-8, :31`).
5. **Projection.** g6(a) = −1000 × (1/30) Σ_t (Y_{k*(a)}(a)_t − Y_{k*(S0)}(S0)_t) · ê_t (`:31, :37-38`).
6. **Actions.** All actual deletion actions (`a_type == 1`) of all eligible windows, including windows with L = 0. S0 is not an action. **[OPEN Q-D]**
7. **p_seed.** Among those actions with |D6| > 1 mm (strict), the fraction with sign(D6) = sign(g6). Actions are pooled over windows with equal weight per action. g6 = 0 counts as a disagreement. Switched and not-switched actions are both in the denominator (`:70-79, :108-111`).
8. **p.** The arithmetic mean of p_seed over the site's registered seeds. It is not the pooled fraction over all seeds' actions. **[OPEN Q-C]**
9. **Empty support.** If any seed has no action in the denominator, the site's p is NA and no tier is read. The supports and the reason are reported.

## 2 Readings (per site; compared on the unrounded p)

| p | Reading at this site |
|---|---|
| p ≥ 0.90 | Confirmed: under deletion and six-mode minimum error, the sign of the removal effect is given by the projection of the displacement on the window's own error direction. |
| 0.75 ≤ p < 0.90 | The proportion is reported with the switched / not-switched split. "Given by" and "determined" are not written. |
| p < 0.75 | Not confirmed at this site. |

- The cut points are those written before the CL474 results. The wording of the lower two rows is new to this addendum and is signed here.
- Sites are read separately and are not pooled. No site's reading depends on another site's result.
- Every site is reported, whatever its tier.
- The tiers are pre-specified reading lines for a point value. They are not significance tests. No interval, no error-rate family and no joint "success across sites" statement is added.

## 3 Companion table (reported at every site, per seed and as the seed mean)

The complete CL474 table is reproduced: groups `delete`, `legal_delete` (L ≥ 1) and `replace`; error definitions `min6`, `top1` and `fixed6`. For each cell:

- the pooled Spearman of gain against projection;
- the per-window Pearson and Spearman distributions, with at least three actions and neither side constant;
- the best-action agreement;
- the switch rate over all actions of the group;
- the pooled Spearman of |D| and of sign(D) against the movement m;
- sign agreement at the 0 mm and 1 mm dead zones for all / not-switched / switched actions, action-weighted and window-weighted, each with the majority-class rate and the donor-direction agreement, and with supports.

Further rules:
- **Movement m.** The mean over the six same-index modes of the mean over 30 frames of the xy displacement from S0, in mm (`cl474_core.py:28`).
- **Donor-direction agreement.** For each action, compare sign(D) with the sign of the projection on each of 20 donor windows' directions, then average the 20 indicators (`:70-79`). Donor rules are per site (section 5).
- **Empty donor pool.** At a window with an empty pool, donor-based cells are missing for that window. The run continues and the number of such windows is reported. This differs from the CL474 driver, which stops (`cl474_run.py:129-130`). **[OPEN Q-E]**
- **Small cells.** Where a site's output contract forbids small-cell quantiles, the site's suppression rule applies.
- **No threshold.** No companion quantity has a decision threshold in this version. **[OPEN Q-A, Q-B]**

## 4 Use and placement

- This is a mechanism statement computed with truth. It is not a decision-time predictor and is not compared with any policy endpoint.
- The gain–projection correlation is not reported as a finding. The finding is the sign agreement in the prior work's setting, read together with the donor-direction contrast.
- Placement: a separate block after each registration's original report sequence. It is not mixed with the policy endpoints, and the mechanism result is not used to choose which endpoint sentence, table or site is shown. **[OPEN Q-F]**
- p weights actions. The policy endpoints keep their own window / recording / vehicle-day weights.

## 5 Sites

| # | Site | Seeds | Status claimed |
|---|---|---|---|
| S1 | AutoBot, WOMD evaluation set | 20261006, 20261007, 20261008 | Confirmatory |
| S2 | AutoBot, nuPlan held-out recordings, ego | 20261006, 20261007, 20261008 | Confirmatory |
| S3 | Wayformer, nuPlan held-out recordings, ego | 20261006, 20261007, 20261008 | Confirmatory, secondary. Same recordings as S2; it is a cross-architecture replication, not an independent sample |
| S4 | Wayformer, nuPlan development set, ego | 20261006, 20261007, 20261008 | Pre-specified before any Wayformer label, on windows whose truth was already used for the AutoBot discovery. Reported separately as a "same-sample cross-architecture replication". Never pooled with S3, and never used to decide whether S3 is reported |

Not sites of this addendum:
- Wayformer non-ego actions on the development set (two seeds): descriptive only.
- Wayformer × WOMD: left to that module's own registration.

### 5.1 S1 — inside the WOMD reader's single read per seed

- **Computed by a new hook** after the existing item-12 hook, from the label-free formal ledger and the in-memory truth of the same read. No extra read is made (`womdr/seed_main.py:285-291`; `womdr/item12.py:54-58`).
- **Unchanged code.** `cl474_core.py` is bound unchanged as a package member. The package's `cl240_core.py` is byte-identical to the reference.
- **Donors.** The reader's registered item-12 draw is reused (`womdr/item12.py:71-73, 89-91`). It differs from CL474 in three ways:
  1. There are no vehicle-days, so only the window itself is excluded.
  2. The stream is `SeedSequence([20261118, 12, seed_index, u])`, with u the lexical ordinal.
  3. J0 is rebuilt from stored errors.
  
  The hook logs the donor-sequence digest, which must equal item 12's. **[OPEN Q-E]**
- **Output.** Per-seed aggregates go to the seed aggregate file. p and the tier are computed by the joint reader from those scalars. No per-window or per-action value is written.
- **Requires.**
  - A WOMD reader specification amendment with new output rows; the current contract is exhaustive (`SPEC_WOMD_READER_v0_3.md:11`).
  - The release check binds this addendum and the amended specification (`womdr/release.py:46`).
  - The new stage is added to the mandatory stages (`womdr/release.py:253`).

### 5.2 S2 — inside the single label join of the held-out read

- **Frozen text.** There is one analytical label join after all actions and references are sealed (`HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` §1.5). Changes are issued as a new version with a revision log (§11.14). The retained content of the held-out ledger is decided at the 7b approval (§9.9).
- **Requires at 7b.**
  - The held-out ledgers retain, per action, six modes of xy over the 30 scoring frames, six probabilities and the action keys.
  - The mechanism module, its entry point and its dependency digests are on the approval list.
  - The memory budget and the allowed outputs are fixed.
- **Donors.** The CL474 rule (`cl474_run.py:122-131`), computed inside the join because it needs J1. It is separate from the frozen policy's own donor map, which stays sealed before the join and is not altered or reused. Fixed before the join: the algorithm, the window order, the seed index and the outputs. The realised donor digests are recorded after it.
- **Failures inside the join.** There is no re-read and no change of population. Affected cells are NA with the reason.

### 5.3 S3, S4 — Wayformer on nuPlan

- **Frozen text.** The plan v1.0 stores six modes and probabilities per action for ego (survey B2). The held-out ego read is a single join after Wayformer's own 7b. Development ego truth is accessed several times for registered purposes.
- **Requires.**
  - A versioned revision of the plan under its own signing rules, time-stamped before the earlier of two events: the AutoBot held-out reveal, and the first formal Wayformer label.
  - The module is attached to the pre-specified original-prediction scoring access. It is never attached to noise predictions or to the blind final fit.
- **Donors.** As in 5.2, with Wayformer's own J1.

## 6 Open questions (consultation round 35)

- **Q-A.** Should the "window-specific" statement have a registered criterion on the donor-direction agreement, and if so, what form?
- **Q-B.** Is the 1 mm dead zone kept identical at every site?
- **Q-C.** Is the seed mean sufficient, or must every seed reach the tier?
- **Q-D.** Is the primary population all deletions, or deletions in windows with L ≥ 1?
- **Q-E.** Empty donor pools: missing-and-continue, or stop? And on WOMD: the reader's registered draw, or a CL474-style stream?
- **Q-F.** Is "separate block, pre-specified point-value tiers, no multiplicity family" defensible, and may confirmed sites be shown in the main results table?

## 7 Implementation discipline (binding once frozen)

1. Reference values are never typed by hand. Anchors are read by script from the original file and logged.
2. **Anchor step 1, no truth.** On the nuPlan development ledgers of the three AutoBot seeds, with CL474's synthetic dry-run truth and nuPlan donors, each site's module and `cl474_run.py` must give identical aggregates.
3. **Anchor step 2, development truth.** The same module reproduces `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`). This takes one development-truth read per seed, three in total. Each is approved by the lead and logged. Counts must be equal, and floating values must be equal after the same JSON serialisation.
4. Site-specific rules that the anchors cannot cover (WOMD donors, suppression) are covered by an independent reference on stand-in data, compared bit for bit.
5. The truth-reading run is one pass. Any failure stops and is reported. There is no repair-and-rerun without a ruling.
6. Every difference between a site's implementation and the reference files is listed line by line in that site's freeze record.

## 8 Not verified

- Actual held-out and Wayformer ledgers. Only the registered formats were read; the files do not exist yet or were not opened.
- The entry point of the held-out reader. It is not yet built; survey A1.
- Whether Beyond Accuracy's movement measure equals m.
