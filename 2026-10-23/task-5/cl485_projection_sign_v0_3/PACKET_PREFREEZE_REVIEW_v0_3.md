# Pre-freeze review: registration addendum v0.3 (pre-registered replication of an exploratory finding)

You are asked for an independent pre-freeze review of the addendum reproduced in full below the line. This packet is self-contained. It states no preference of the authors beyond the addendum itself. No truth of any site named in it has been read for this analysis.

**Context in brief.**
- The study measures how a frozen trajectory predictor's error changes when one input object is deleted or swapped.
- A post-hoc analysis on the development set (CL474) found that the sign of a deletion's effect agrees with the sign of a first-order projection in 95.9% of actions.
- A reviewer then noticed that D ≤ g holds identically (section 0 of the addendum), so agreement on gains is guaranteed. The addendum therefore registers the loss side as primary.
- The addendum will be time-stamped and then implemented inside single-read evaluation pipelines. A mistake in it cannot be repaired after a read.

**Please review for:**
1. Mathematical correctness: the identity and its proof, the conversion p = q + (1 − q)·L used to derive the tier lines 0.80 / 0.50, and any further identity or bound that would make L or the window-specificity criterion trivially true or trivially false.
2. Whether every quantity is defined precisely enough that two independent implementations would give identical numbers: ties, zeros, strict and non-strict inequalities, denominators, averaging order, empty supports, the bootstrap.
3. Whether the readings and the headline-sentence template can produce a misleading or overclaiming sentence for any combination of outcomes.
4. Whether the status labels (confirmatory, secondary, same-sample check) and the placement are defensible to a top-venue reviewer.
5. Anything that would make a single-read implementation fail or be ambiguous.

**Answer format.**
- **MUST**: numbered items that block the freeze. For each: the section, the problem, and the exact replacement text.
- **SHOULD**: numbered items, same format.
- **Checked and fine**: one line per section.
- **Missing facts**: everything you needed and did not find.

Do not propose new analyses beyond what is needed to make this addendum correct and unambiguous.

---

# Registration addendum v0.3 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects

Drafted 2026-11-22 12:17 (UTC+08:00). It supersedes v0.2 (`93b8cfb7…`). It becomes binding only after a pre-freeze review, the lead's approval of its exact bytes and an external timestamp. No truth of any site named here may be read for this analysis before that.

## 0 Origin, and what is and is not a finding

- **Discovery.** CL474 is a post-hoc descriptive analysis on the nuPlan development set (AutoBot, three seeds). It was designed after related development results had been seen. It stays exploratory and is reported as "found on the development set".
- **An identity.** Let D be the gain and g the projection, both defined in section 1. For every action, D ≤ g.
  - Proof: for any vector a and non-zero vector b, convexity of the Euclidean norm gives |a| ≥ |b| + b̂·(a − b).
  - Take b = the baseline best-mode error at frame t and a = the action best-mode error at frame t. Then |b| − |a| ≤ −b̂·(a − b), where a − b is the displacement. If b = 0, the direction is zero and the inequality reads −|a| ≤ 0.
  - Averaging over the 30 frames and multiplying by 1000 gives D ≤ g.
  
  Hence every action with D > 0 has g > 0. Sign agreement on gains is guaranteed and is not evidence of anything.
- **What carries information.**
  1. On harmful deletions (D < 0), whether g is also negative. This holds when the first-order term dominates the convexity gap, i.e. when the effect is approximately linear in the displacement.
  2. Whether the sign information is specific to the window. The identity does not hold for another window's error direction, so the donor contrast is informative.
- **Development values (CL474).**
  - Loss-side agreement L (bounded from the stored outputs): 0.922, 0.917, 0.914 for the three seeds.
  - Loss-side agreement among actions whose best mode switches: 0.10 to 0.27.
  - Donor-direction agreement 0.515 against a majority-class rate of 0.506.
- **Not claimed.** That the projection is a decision-time predictor; that "what determines the sign" is resolved in any decision-time sense; that this reproduces the published magnitude correlations. Ours is 0.645 against their 0.82–0.89; this is a partial reproduction.
- **No registered element is changed.** No endpoint, band, population, report order or disclosure of any frozen registration changes. This addendum adds its own disclosure sentence (section 7).

## 1 Definitions

Reference files (the files govern; a difference between this text and them is an error of this text):

| File | SHA-256 | Role |
|---|---|---|
| `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` | Best mode, gain, direction, projection, CL474 statistics |
| `cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` | Group selection and the nuPlan donor rule |
| `report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` | Seed mean, CL474 tiers |
| `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | `ade_mm`, `top1_xy`, `donor_pools`, Spearman |
| New module (section 8) | fixed at freeze | L, gain-side check, ratio, bootstrap |

Units: trajectories in metres, gains and projections in mm. All 30 scoring frames must be valid.

1. **ADE.** For an action and a mode, `cl240_core.ade_mm`: 1000 × the mean over 30 frames of the xy Euclidean distance to the truth y.
2. **Best mode.** k*(a) is the minimizer of ADE over the six modes. On an exact tie, the probability winner is taken if it is among the minimizers; otherwise the lowest index (`cl474_core.py:11-16`). S0 and each action choose separately.
3. **Gain.** D(a) = ADE_{k*(S0)}(S0) − ADE_{k*(a)}(a) (`:22-27`).
4. **Direction.** ê_t is the unit vector of Y_{k*(S0)}(S0)_t − y_t; it is zero where that vector is zero (`:6-8, :31`).
5. **Projection.** g(a) = −1000 × (1/30) Σ_t (Y_{k*(a)}(a)_t − Y_{k*(S0)}(S0)_t) · ê_t (`:31, :37-38`).
6. **Actions.** All actual deletion actions (`a_type == 1`) of all eligible windows, including windows with L = 0. S0 is excluded.
7. **Switch.** k*(a) ≠ k*(S0).

## 2 Primary statistic and readings

- **L_seed** = among the actions with D < −1 mm (strict), the fraction with g < 0 (strict; g = 0 counts as disagreement). Actions are pooled over windows with equal weight per action.
- **L** = the arithmetic mean of L_seed over the site's three seeds.
- **Empty support.** If any seed has no action with D < −1 mm, L is NA and no tier is read. The supports are reported.

| L | Reading at this site |
|---|---|
| L ≥ 0.80 | Confirmed: most harmful deletions are in the first-order regime; the sign of their effect is given by the projection of the displacement on the window's own error direction. |
| 0.50 ≤ L < 0.80 | Partly: the proportion is reported with the switched / not-switched split; "given by" is not written. |
| L < 0.50 | Not confirmed at this site. |

- **Tier lines.** The lines 0.80 and 0.50 are the CL474 lines 0.90 and 0.75 on p, converted through p = q + (1 − q)·L at q = 0.5. They were not chosen from the development value of L.
- **Seeds.** If any seed's L_seed is below the lower bound of the site's tier, the tier sentence carries "on average", and each seed's value is printed.
- **Rounding.** Readings use the unrounded L. Sites are read separately and never pooled. Every site is reported, whatever its tier.

## 3 Secondary statistics (reported at every site, per seed and seed mean; no decision role except 3.2)

1. **p (continuity with CL474).** Among actions with |D| > 1 mm, the fraction with sign(D) = sign(g) (`cl474_core.py:70-79, 108-111`). Reported with the CL474 tier name, and always with the sentence "agreement on gains (D > 0) is guaranteed by D ≤ g".
2. **Window-specificity (registered criterion).** On the same denominator as p, the donor-direction agreement is computed by comparing sign(D) with the sign of the projection on each of 20 donor directions and averaging the 20 indicators. Then:
   - The statement "the sign information is specific to the window" may be written if, at every seed, |donor agreement − majority-class rate| ≤ 0.05.
   - The majority-class rate is max(q, 1 − q), with q the share of D > 0 on the same denominator.
   - If more than 1% of a seed's windows have an empty donor pool, the criterion is "not evaluable" at that site.
   - The statement is further limited to the site's donor rule (section 5).
3. **Gain-side check.** Among the actions with D > 1 mm, the fraction with g > 0. It must be 1 by the identity. A value below 1 indicates an implementation fault; it is reported, and the site's results are flagged.
4. **Switch.** The switch rate over all deletion actions. L and p within switched and within not-switched actions.
5. **Displacement-to-error ratio.** For each action with |D| > 1 mm, r = (mean_t |Y_{k*(a)}(a)_t − Y_{k*(S0)}(S0)_t|) / (mean_t |Y_{k*(S0)}(S0)_t − y_t|). Reported: the median, 75th and 90th percentile of r, for all actions and separately for the actions counted as agreements and disagreements in L.
6. **Variants without a tier.**
   - Windows with L ≥ 1 only.
   - The 0 mm dead zone (D < 0 for L).
   - Swap actions.
   - The Top-1 error definition.
   - The fixed-baseline-mode projection.
   - Window-weighted versions.
   - The fraction of actions passing the 1 mm dead zone.
7. **Full CL474 companion table.** All groups × error definitions as in `cl474_core.Group.finish` (`:113-124`), including the pooled Spearman of |D| and of sign(D) against the trajectory-set movement m (`:28`).
8. **Descriptive intervals.**
   - Method: a window-clustered percentile bootstrap, 1,000 replicates, generator `PCG64(SeedSequence([20261122, 35, site_index]))`. Each replicate resamples the site's windows with replacement once and applies the same resample to all three seeds.
   - Reported for L, p and the donor-minus-majority difference, per seed and for the seed mean, as 2.5–97.5 percentiles.
   - Use: description only. They change no tier. When an interval contains a tier line, the text says so.

## 4 Placement and headline sentences (fixed now)

- **Placement.** A separate table in the main text, titled "Pre-registered replication of an exploratory finding: sign of deletion effects".
  - Rows: the development discovery (S0-dev, labelled exploratory), then S1, S2, S3 and S4, with the status column filled in now as in section 5.
  - The table is not merged with the policy-endpoint tables, and its result does not select any other result for display.
- **Headline sentence (template, filled mechanically from the tiers).**

  "On the development set, where this account was found, L = {L_dev}. In pre-registered replication, the first-order account of harmful deletions was confirmed at {sites with L ≥ 0.80}, held only in part at {sites with 0.50 ≤ L < 0.80} (L = {values}), and was not confirmed at {sites with L < 0.50}."
  
  - Empty lists are omitted, together with their clause.
  - If no confirmatory site (S1, S2) reaches 0.80, the sentence instead reads: "In pre-registered replication, the first-order account was not confirmed at the confirmatory sites (L = {values})."
  - S3 is named as "the second architecture on the held-out recordings". S4 is named as "a same-sample check on a second architecture" and is never counted among confirmed sites.
- **Window-specificity sentence.** Added only for sites meeting 3.2: "At {sites}, replacing the window's own error direction with that of a matched other window reduced agreement to the majority-class rate (within 0.05 at every seed)."

## 5 Sites

| # | Site | Status |
|---|---|---|
| S1 | AutoBot, WOMD evaluation set, seeds 20261006/07/08 | Confirmatory |
| S2 | AutoBot, nuPlan held-out recordings, ego, three seeds | Confirmatory. S2 and S3 together count as one independent sample |
| S3 | Wayformer, the same held-out recordings, ego, three seeds | Secondary confirmatory (architecture) |
| S4 | Wayformer, nuPlan development set, ego, three seeds | Pre-registered same-sample cross-architecture check; not counted among confirmed sites |

- **S1.**
  - Computed by a new hook in the WOMD reader, inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`).
  - `cl474_core.py` is bound unchanged. The reader's item-12 donor draw is reused (`womdr/item12.py:71-73, 89-91`). It differs from the nuPlan rule in three named ways:
    - only the window itself is excluded;
    - the stream is `SeedSequence([20261118, 12, seed_index, u])`;
    - J0 is rebuilt from stored errors.
  - The hook's donor digest must equal item 12's.
  - Outputs: per-seed aggregates only; the seed mean and tiers are computed by the joint reader.
  - Requires: a reader specification amendment, release binding and a new mandatory stage.
- **S2.**
  - Computed inside the single label join (`HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`, SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5).
  - At 7b, the held-out ledgers must retain six-mode xy over the 30 frames, six probabilities and action keys. The module and its digests must be on the approval list.
  - Donors: the CL474 rule (`cl474_run.py:122-131`), computed inside the join. It is separate from, and does not alter, the frozen policy's donor map.
  - A failure inside the join gives NA cells with the reason. There is no re-read.
- **S3, S4.**
  - A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`), time-stamped before the earlier of two events: the AutoBot held-out reveal, and the first formal Wayformer label.
  - The module attaches only to the pre-specified original-prediction scoring accesses. Donors as in S2, with Wayformer's own J1.

## 6 Empty donor pools

At a window with an empty pool, donor cells are missing for that window. The run continues, and the number of such windows and actions is reported. The 1% rule of 3.2 applies.

## 7 Disclosure sentence (added by this addendum; frozen disclosure lists are not edited)

"The sign analysis was found post hoc on the nuPlan development set. Its gain-side agreement is guaranteed by the inequality D ≤ g. The registered replication tests the loss side and window-specificity at sites whose truth had not been read for it."

## 8 Implementation discipline

1. **Reference module.** A new module (`cl485_core.py`) imports `cl474_core.py` unchanged and adds only:
   - L and its supports;
   - the gain-side check;
   - r;
   - the window-specificity difference;
   - the bootstrap.

   Its SHA is fixed at freeze. Each site implementation calls these two files.
2. **No hand-typed reference values.** All anchors are read by script from the original files and logged.
3. **Anchor step 1 (no truth).**
   - On the three AutoBot nuPlan development ledgers, with CL474's synthetic dry-run truth and nuPlan donors, each site's module and `cl474_run.py` give identical CL474 aggregates.
   - On synthetic trajectories with known gains and projections, the new statistics equal their analytic values, and the gain-side check is 1.
4. **Anchor step 2 (development truth).**
   - The new module reproduces `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`) exactly after the same JSON serialisation.
   - Its development L_seed lies inside the bounds above: [0.9215, 0.9231], [0.9157, 0.9185], [0.9131, 0.9150].
   - This takes one development-truth read per seed, three in total. They require the lead's approval and are logged.
   - The development L values become the S0-dev row.
5. **Single pass.** Each truth-reading run is one pass. Any failure stops and is reported. There is no repair-and-rerun without a ruling.
6. **Freeze records.** Every difference between a site's implementation and the reference files is listed line by line in the site's freeze record.

## 9 Not verified

- The held-out and Wayformer ledgers themselves (formats are registered only).
- The held-out reader entry point (not yet built).
- Whether the published movement measure equals m.
