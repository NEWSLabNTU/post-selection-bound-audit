# Registration addendum (DRAFT v0.1, not frozen, not registered): confirmatory replication of the projection–sign result

Drafted 2026-11-22 11:43 (UTC+08:00) by the reviewer. Nothing in this draft is binding until a later version is approved by the lead and time-stamped. No truth of any site named here may be read for this analysis before that.

## 0 Origin and status

- **Discovery.** CL474 (nuPlan development set, AutoBot, three seeds) was a post-hoc descriptive analysis. Its readings were written before its results. The decision to run it was made after related results had been seen (CL240, swap actions, Top-1). It stays exploratory and is reported as "found on the development set".
- **Purpose of this addendum.** Register the same analysis, with the same definitions and the same reading tiers, on data whose truth has not been read, so that those results are confirmatory.
- **Unchanged.** This addendum adds a separate, pre-specified analysis. It changes no registered endpoint, band, population or rule of any frozen registration.

## 1 Definitions (identical to CL474; code is the reference)

Reference implementation: `cl474_core.py`, SHA-256 `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945`. Where this text and that file differ, the file governs and the difference is reported as an error in this text.

For one system (model × dataset × seed) and one window with baseline row S0 and truth y over the 30 scoring frames:

1. **Best mode.** For each action a, k*(a) is the mode with the smallest ADE over the 30 frames. If the probability-winning mode is among the exact minimizers, it is taken; otherwise the lowest index among the minimizers (`:11-16`).
2. **Gain.** D6(a) = ADE_{k*(S0)}(S0) − ADE_{k*(a)}(a), in mm (`:22-27`).
3. **Direction.** ê_t is the per-frame unit vector of Y_{k*(S0)}(S0)_t − y_t. A frame with zero error has direction zero (`:6-8, :31`).
4. **Projection.** g6(a) = −(1/30) Σ_t (Y_{k*(a)}(a)_t − Y_{k*(S0)}(S0)_t) · ê_t, in mm (`:31, :37-38`).
5. **Actions.** All deletion actions of all windows of the system's registered evaluation population (CL474 group `delete`).
6. **Primary statistic.** Among deletion actions with |D6(a)| > 1 mm, pooled over windows with equal weight per action, the fraction with sign(D6) = sign(g6). An action with g6 = 0 counts as a disagreement (`:70-79, :108-111`). Call it p_seed.
7. **Site statistic.** p = arithmetic mean of p_seed over the system's registered seeds.

## 2 Readings (identical tiers; compared on the unrounded value)

| p | Reading |
|---|---|
| p ≥ 0.90 | Confirmed at this site: under deletion and six-mode minimum error, the sign of the removal effect is given by the projection of the displacement on the window's own error direction. |
| 0.75 ≤ p < 0.90 | Report the proportion with the switched / not-switched split. Do not write "given by" or "determined". |
| p < 0.75 | Not confirmed at this site. The mechanism claim is limited to the settings where it was confirmed. |

- Each site is read on its own. Sites are not pooled, and a site's reading is not changed by another site's result.
- Every site's result is reported, whatever its tier.

## 3 Companion quantities (reported at every site; no decision threshold in v0.1)

Computed exactly as in CL474 (`cl474_core.py:89-124`), per seed and as the seed mean:

- agreement when the window's own direction is replaced by a donor window's direction, and the majority-class rate;
- pooled Spearman of |D6| against trajectory-set movement m, and of sign(D6) against m (`:28, :118-119`);
- best-mode switch rate, and the agreement split by switched / not switched;
- the same for swap actions; the same under Top-1 error; the window-weighted versions; the 0 mm dead zone.

Whether any of these gets its own registered criterion is an open question (section 6, Q1).

## 4 What the result may and may not be used for

- It is a mechanism statement computed with truth. It explains where the sign comes from. It is not a decision-time predictor and is not compared with any policy endpoint.
- The correlation between gain and projection has a first-order (Taylor) component. The correlation by itself is not reported as a finding. The findings are the sign agreement under the prior work's setting, together with the donor-direction contrast.
- Placement: a separate "mechanism confirmation" block. It is not mixed with the registered policy endpoints and is not part of their multiplicity family.

## 5 Sites

Verified facts are marked; everything else is to be established by the owning session's code walk before v0.2.

### 5.1 WOMD, AutoBot, seeds 20261006 / 20261007 / 20261008

- **Verified.**
  - Formal ledgers store six modes per action (`cl308_cpu.py:162-163`).
  - The reader requires 30 valid scoring frames (`womdr/scoring.py:19-22`).
  - Truth exists only in memory during the single read (`womdr/scoring.py:7`).
  - A registered WOMD donor stream exists (`womdr/item12.py:4-7, 73, 91`).
- **Consequence.** The analysis must be computed inside the single WOMD read. The reader is not frozen until this is settled.
- **To establish (CL436 code walk).** Where the module attaches; whether per-mode trajectories are available at that point; which donor draw applies; outputs and their sealing; the effect on the release manifest.

### 5.2 nuPlan held-out recordings, AutoBot, three seeds

- **Verified.** The registration is frozen (`HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`, SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`). The set is unread. A separate approval (7b) precedes any read.
- **To establish (binding survey CL483).** The held-out ledger format (are six modes stored?); the number of permitted reads; the donor rules; whether an addendum is compatible with the frozen text.

### 5.3 Wayformer, nuPlan

- **Verified.** Plan v1.0 is frozen (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`). No Wayformer model or label exists.
- **To establish (binding survey CL483).** Which Wayformer populations are read and when; the ledger format; whether the analysis applies to the ego-centred population only.

## 6 Open questions for consultation (before v0.2)

- **Q1.** Should the "window-specific" statement have a registered criterion, for example donor-direction agreement within some margin of the majority-class rate? If so, which margin?
- **Q2.** Is the 1 mm dead zone kept identical on WOMD, where error magnitudes differ? v0.1 keeps it identical and also reports 0 mm.
- **Q3.** Is the seed mean sufficient, or must every seed reach the tier?
- **Q4.** Is "all windows" the right deletion population, or only windows with L ≥ 1? CL474's primary is all windows.
- **Q5.** Is the placement and multiplicity statement in section 4 defensible for a top venue?

## 7 Implementation discipline (binding once frozen)

1. Reference values are never typed by hand. Any anchor is read by script from the original file and logged.
2. Before any truth read, the full analysis code runs on stored development data and must reproduce `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`) for the nuPlan development set. The tolerance is fixed in v0.2.
3. The truth-reading run is one pass. Any failure stops and is reported. No repair-and-rerun without a ruling.
4. Any difference between a site's implementation and `cl474_core.py` (data layout, donor stream) is listed line by line in the freeze record.

## 8 Not verified in this draft

- Everything listed under "To establish" in section 5.
- Whether Beyond Accuracy's movement measure equals m. It is described here only as "a comparable measure".
