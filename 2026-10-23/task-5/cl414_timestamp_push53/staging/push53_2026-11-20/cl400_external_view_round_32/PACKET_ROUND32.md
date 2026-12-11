# Consultation round 32: three open rules (one nuPlan, two WOMD)

Please answer Q-A, Q-B and Q-C. This packet is self-contained. It states no preference of the authors; where two parties already disagree, both positions are given with their stated reasons. Nothing below is an observed held-out or WOMD evaluation result. No held-out data, sealed set or WOMD evaluation label has been read by anyone.

## Common background

The study measures how an ego-trajectory predictor's error changes under input-object interventions and under policies that choose such interventions. J is Top-1 ADE over +0.1 to +3.0 s, in mm. A − B denotes the observed gain of A over B on the same windows, J(B) − J(A); positive means lower error under A. Three separately trained seeds of one architecture are the three "systems".

- **nuPlan** aggregates windows → recordings → vehicle-days, day-equal. The held-out (confirmation) split has 243 recordings on 243 vehicle-days before eligibility, one recording per day. It is read exactly once, after a registration is frozen.
- **WOMD** is a separately trained replication with one window per scenario, scenario-equal. Its evaluation labels are read once per seed, after "Addendum 04" is frozen and timestamped.

## Q-A (nuPlan held-out registration): the cluster band when every variance component is zero

**Frozen text (registered 13 November, cannot be edited).** For the four confirmatory parameters θ1–θ4 on the held-out split, two nominal 98.75% bands are shown side by side: a city-stratified, day-level studentized resampling band, and a two-way cluster band. The cluster band is defined as: V = V_ID + V_date − V_day, each term multiplied by its own G/(G − 1); centre = the unstratified day-equal mean (same point estimate); half-width = t-quantile 0.99375 with df = min(number of vehicle IDs, number of dates) − 1, times √V; all computed on effective days (days with at least one eligible window). The frozen sentence for a non-positive total is, in full: "when V ≤ 0, take the largest of the three terms, and report the number of occurrences." The frozen text says nothing about the largest term itself being zero. The frozen scope sentence limits this band to θ1–θ4 on the held-out split.

Text conclusions follow a frozen four-case rule on the position of a reference value (0 or Δ) relative to the two bands: outside both on the same side; outside the day band only; inside both; outside the cluster band only (this last case does not strengthen the conclusion).

**Later rulings by the lead.**
- 19 November: both bands are extended to three new contrasts (N6 − C-med, S − N6, S − C-med), labelled "nominal, unvalidated for these contrasts", with the four-case wording. In the same ruling: "the frozen four-parameter family is not touched".
- 20 November 10:47: for the banded contrasts of the new registration, a missing-band rule was adopted. If only one band can be computed: show its endpoints, the other band's reason, no four-case reading, and the fixed sentence "Only the {day-resampling | cluster} band could be computed ({reason}); no two-band reading is made." If both are missing: point and both reasons only. The adopted source text also contained, marked by its author as "my proposal, for cases the packet does not cover": the cluster band is unavailable when min(effective IDs, effective dates) < 2, and when "the largest component is ≤ 0. Exactly 0 is unavailable, not a zero-width band", with "Scope: all banded contrasts, settled and newly recommended."
- 20 November 11:36: a reference value exactly equal to a band endpoint counts as inside the band. Point comparisons stay strict.

**Why the case is not exotic.** A contrast is identically zero on every window whenever the policy on its left abstains everywhere (abstention is a registered grid point; thresholds were chosen on development data and are carried over numerically). All three variance terms are then exactly zero. The same could happen to a θ whose policy never acts. In that situation every day-level value is equal, so the day-level studentized band has zero standard error; whether its frozen implementation then reports "degenerate" has not been checked. The draft registration records a degenerate day band as "unavailable".

**The open point.** The draft registration's own section on θ1–θ4 says they keep "their frozen definitions, status and wording". An independent reviewer flagged that the frozen sentence (take the largest term) and the adopted proposal (largest term zero ⇒ unavailable) conflict for θ1–θ4, and asked for an explicit precedence ruling.

Options identified so far (you may propose another):
1. **Literal for all.** Largest term 0 gives a zero-width cluster band [point, point], flagged, for θ1–θ4 and the new contrasts alike.
2. **Unavailable for all.** Largest term 0 makes the cluster band "unavailable" for θ1–θ4 and the new contrasts; disclosed as a reading of a case the frozen text did not cover.
3. **Split.** θ1–θ4 follow the frozen sentence literally (zero-width band, flagged); the new contrasts follow the adopted proposal (unavailable).

Please state: which option; what exactly is printed for a θ and for a new contrast in the all-zero case (point, each band's status, which fixed sentence if any, whether any four-case reading is made against 0 and against Δ = 3.1852250056378315 mm); whether your choice requires a disclosed deviation from the frozen text; and the handling when the largest term is positive but the day band is degenerate.

## Q-B (WOMD Addendum 04): when the training-side tables are computed

**What the tables are.** (i) "C-train": a bias-correction table fitted only on WOMD training-set ego records: per seed, records with initial speed v0 ≥ 0.5 m/s, nine decile cut points of v0, per-stratum per-timestep per-component median of the model's signed error e. If any stratum has fewer than 5 records or a non-finite value, the registered rule is "stop and report, do not treat as zero correction". (ii) "Item 12b training table": mean/median of e_x at 1, 2, 3 s by speed tier and by speed tier × acceleration tier on the same records. Training-set future frames are training data and may be read; no evaluation label is involved.

**Why they are embargoed.** The addendum contains a dated forecast "P3" (probability 0.70) about the sign and relative size of the high-speed-tier bias on the training set versus the evaluation set. The lead ruled on 18 November 12:02: "Training-side error and displacement numbers are sealed before Addendum 04 is frozen: the executor reports only record counts, the v0 distribution and file SHA; the reviewer reads them only after the freeze."

**What exists.** The execution spec for the training-set forward pass (written 18 November, independently reviewed, then dispatched by the lead) says: "The bias table itself is not defined in this task. Its stratification and application rules follow the frozen Addendum 04; at that time a separate dispatch computes it from the sealed per-record arrays." That task finished on 20 November 11:52: per-record arrays (e, mixture error, displacement residual, ADE, v0, acceleration tier, for 36,854 ego records and three seeds) are in an owner-only sealed file with a recorded SHA-256; nobody has opened it. Reported, as that spec allowed: counts (all 36,854 records included; 31,736 with v0 ≥ 0.5 m/s; acceleration tiers 11,257 / 16,270 / 9,327; speed tiers 5,118 / 12,268 / 19,468), the nine decile cut points of v0, and two yes/no flags per seed. One flag is "Top-1 mean ADE on training records is lower than constant-velocity extrapolation": yes for all three seeds. The two means themselves are sealed. The 12:02 ruling's list of reportable items did not include such a flag; the spec added it as a read-path sanity check.

**The addendum draft (v0.12), section 8.** Item 3: "The C-train table is computed and hashed before evaluation truth is read (it uses only the training set). Training-side error and displacement numbers (the item-12b training table, the values of the bias table) are sealed before this addendum is frozen…" Item 9, a five-step order adopted by the lead from an earlier consultation answer and confirmed again on 20 November ("keep the five-step order"):
1. "Training-side error/displacement tables and C-train values are sealed. Only counts, speed distributions and hashes are reported (existing embargo)."
2. Scientific addendum freeze and timestamp; the reviewer may read training-side values only after it.
3. Execution track of the noise-control gates and positive-prediction seals, unordered relative to step 2.
4. Final prospective code freeze, binding the timestamped addendum and full release evidence.
5. Final reader release; then one truth read per seed.

A separate execution spec for the pre-read gates says the formal pre-read freeze "additionally binds … training-table digests … and an end-to-end stand-in run".

**The disagreement.**
- Independent reviewer: step 1 requires the actual item-12b and C-train tables to be sealed before the scientific freeze; the finished forward task produces only per-record arrays and assigns the tables to a later dispatch, so "a separately authorized training-only job" should compute, validate and seal the tables before the freeze, returning only counts, speed distributions and SHA.
- Lead's gatekeeper: step 1 restates the existing embargo (numbers stay unseen until the freeze); it is satisfied by the sealed per-record arrays. The tables' definitions are part of the addendum being frozen, so the tables should be computed from the sealed arrays after the freeze and before any evaluation truth is read (in time for that digest binding), by a separate dispatch. Step 1 would be reworded to "per-record arrays sealed", with the order of the five steps unchanged.

Please state: which timing you recommend and why; what could go wrong under each (for example, a "stop and report" on a sparse or non-finite stratum occurring before versus after the freeze, and what such a stop would reveal); whether rewording step 1 is compatible with "keep the five-step order"; and how the already-disclosed yes/no flag should be handled (for example: disclosed in the addendum as seen before freeze; any effect on forecast P3; any further action).

## Q-C (WOMD Addendum 04): which milestone each remaining prerequisite belongs to

Section 9 of the draft is one table headed "to complete before freeze", but the five-step order above has four distinct milestones: **(M1)** scientific addendum freeze; **(M2)** qualified producer pin (before positive-amplitude noise predictions are generated); **(M3)** final prospective code freeze; **(M4)** reader release (before any evaluation truth is read). Step 2 explicitly "does not wait for Gate K, seed three's production or any positive seal". An independent reviewer found that a reader could take step 2 as permission to skip older prerequisites, and asked for a "required by" column.

Rows whose milestone is already fixed by existing text (context, not asked): independent review of the final draft and the lead's approval → M1; a freeze-time status sentence about the related nuPlan read → M1; all gate receipts and 30 sealed positive-prediction sets with a signed root manifest → M4.

Rows not yet assigned (asked):
- (a) Execution-spec amendments. Two reviewed execution specs still state superseded rules (2,000 resampling rows where the addendum now uses 20,000 for its new bands with the first 2,000 as the frozen prefix; older missing-input predicates; an older time budget). The independent reviewer reads earlier text as making "the reviewed and pushed wrapper-port specification and the final window-ordering rule" prerequisites of the scientific freeze.
- (b) The third seed's formal evaluation ledger (label-free forward pass; finished 20 November) and its 36-column feature table (15 columns need that forward pass).
- (c) Code for item 12 (placebo-truth and bias-profile descriptives), not yet dispatched.
- (d) The single "one read per seed" entry point wired to all items, with a full stand-in-truth dry run. (The gate spec quoted in Q-B binds an end-to-end stand-in run at the formal pre-read freeze; the reviewer lists "integrated tests" among rows the lead still has to place.)
- (e) The interface and reader wiring for the cross-seed retest lookup (step "1a"), and its stand-in validation with constructed cases.
- (f) `WOMD_PREDICTIONS`: a short document of dated probability forecasts about additivity and cross-seed stability, currently draft v0.1, not frozen. (The forecasts P1–P5 mentioned in Q-B are inside the addendum itself and freeze with it.)
- (g) The training-side tables of Q-B.

For each of (a)–(g), name the latest milestone by which it must be complete, and say in one sentence what would be compromised if it slipped past that milestone. If your answer to (g) depends on Q-B, say so.

## Answer format

For each of Q-A, Q-B, Q-C: **Choice** (one), **Rule text** (as it should appear in the registration, in English), **Reasons**, **What would change your answer**. End with **Missing facts**: every fact you needed and did not find.
