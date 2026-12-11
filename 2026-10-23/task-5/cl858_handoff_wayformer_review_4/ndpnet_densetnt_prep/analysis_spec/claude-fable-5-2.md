**Assumptions.** I have no outcome data. I read N6 as an edit to the S0 output (no replacement output is emitted) and S(F0) as emitting one real replacement output. I assume outsiders are actors beyond the slot list and that scenarios can contribute several windows. Tags: **[F]** fact from your context, **[D]** my deduction, **[P]** new proposal.

## 1. What the design supports, and where it can mislead

**Supported questions**
- Does the pattern "large hindsight opportunity, small realized gain" (H4) recur in two predictors outside the earlier stack?
- Is S0 error predictable from decision-time features beyond speed strata (W4)?
- Given a prior, does selecting among real replacement outputs do as well as a synthetic step (W2, H10)?

**Rival explanations to rule out**
1. **Selection on noise [D].** H is a maximum over 1+nL candidates, so it is positive by construction and grows with menu size. With up to 31 slots instead of 14, H is mechanically larger and not comparable to the earlier study without count-matched placebo menus.
2. **Mode flipping [D].** A replacement may change Top-1 ADE mainly by flipping the argmax among essentially the same six modes. This is especially likely for DenseTNT, where Top-1 is the peak of a dense heatmap. H would then approximate the Top-1-to-minADE gap, not neighbour information.
3. **Bias correction [D].** C-eval, C-train and N6 are output corrections, so W3 and W4 measure predictable predictor bias and say nothing about neighbours. The train/eval mismatch (raw80-valid centers and an 8 s objective versus SDC and a 3 s assessment) could plausibly generate such bias.
4. **Replacement is a compound treatment [D].** It combines removing actor i, shifting later slots, and appending an outsider. The clean identity contrast is replace(i→o) minus move(i), which have the same layout and differ only in the appended actor. Deletion minus S0 and move minus S0 isolate the other parts.
5. **The order control differs by architecture [D].** If an encoder is permutation-invariant, move equals S0 up to numerics. It is then a numerical floor, not a placebo.

**Identification failures**
- **W2 does not separate information from execution [D].** S(F0) reads every replacement output in order to score it, so its decision information set includes the extra forwards even though its prior does not.
- **W2 is expected to be ≤ 0 [D].** S only picks the output closest to the pseudo-target, so it should not beat a well-fitted direct step. A positive W2 more likely means N6 is under-flexible (one axis, conservative gate) than that selection is a mechanism.
- **Cross-backbone comparisons are bundled [D].** Differences from earlier models confound architecture, training cohort, slot count and adapter.

**What would change my view**
- H stays large among argmax-stable actions: the mode-flip account is wrong.
- S on real menus clearly beats S on rotated or sign-flipped menus of matched count and spread: the outputs carry real information.
- The hindsight-best action from seed A transfers to seed B: the opportunity is physical, not seed noise.
- The W contrasts are stable across score mappings: the mapping concern in section 2 is moot for them.

## 2. Mapping native outputs to the registered rules

**Dependency map [D]**

| Quantity | Depends on | NDPNet | DenseTNT |
|---|---|---|---|
| Top-1 ADE, H, delete/order contrasts | argmax, trajectories, tie rule | Invariant to monotone transforms; float saturation of sigmoid can create ties | Top-1 is NMS rank 1 unless fallback fill |
| minADE, six-mode oracle | trajectories | No score dependence | Fill may duplicate modes, giving fewer effective modes |
| Probability-weighted ADE, F1 mixture, entropy, confidence | normalized mass | Stored sigmoids do not sum to 1 | exp(score) is peak mass on the dense grid and sums to much less than 1 |
| F0 six columns in stored order | cardinal values and meaning of order | Columns are decoder slot identities | Columns are probably score-sorted, a different meaning; the margin is then col1−col2, collinear |
| F0 Top-1 xy at 1/2/3 s, endpoint SD | argmax, trajectories, ego frame, raw20 pose | — | Modes are selected for diversity at raw80 and may nearly coincide at raw50 |
| C-eval, C-train, N6 | Top-1 residual, speed stratum, frame, folds | Indirect dependence on argmax | Same |
| S(F0) | all of F0, per-action argmax, action order for ties | — | — |

**Indirect dependencies to verify**
- The DenseTNT candidate set should be map-derived and identical across actions in a window. If it is not, log-softmax scores are not comparable across actions.
- Speed-dependent NMS makes the peak-to-basin mass relationship vary with speed, which is the C-eval stratifier.
- Whether the NDPNet training loss is softmax cross-entropy or per-mode BCE determines which probability is native. This is settled by reading the code.

**Defensible choices**

| Name | Definition | Consequence |
|---|---|---|
| NDP-L | softmax of logits (recoverable as logit(s) unless saturated) | Native if trained with softmax CE |
| NDP-S | stored sigmoid; sum-normalized where mass is needed | Native if trained with BCE; margin and entropy differ nonlinearly from NDP-L |
| DT-R6 | softmax over the six retained log-scores | Mass conditional on the retained six; peak mass, not basin mass |
| DT-M | raw exp(score) plus remainder 1−Σ | Keeps how peaked the heatmap is; adds a feature, so it is a different rule |
| ORD | ranks and trajectories only | Identical across all backbones; departs from registered F0 |

Ridge is not invariant to monotone transforms, so each mapping defines a different rule and a different estimand. Name it explicitly, for example `W4[model, seed, map, population]`.

**Recommended specification [P]**
- **Primary mapping.** For NDPNet, use the one matching the training loss. For DenseTNT, use DT-R6. Keep literal stored order for the six columns and state that their meaning differs.
- **Sensitivity.** Run the other NDPNet mapping, plus ORD recomputed for every backbone from existing ledgers. ORD is the only like-for-like comparison across models.
- **Ledger changes before real predictions.** Store raw NDPNet logits. For DenseTNT, store a per-mode fill flag, the candidate count, the retained mass and, if cheap, the basin mass within the NMS radius.
- **Coordinates.** Origin at the raw20 SDC position, x along the registered raw20 heading (never a predicted heading), y to the left. The 1/2/3 s points are ledger indices 9/19/29, assuming index 0 is raw21 (assert this).
- **Endpoint SD.** Take it at raw50 with population SD unless original F0 used the native final step; the choice is yours.
- **Ties.** First argmax in native order. Selection ties go to the first action in registered order with S0 first, so ties mean no action.
- **Missingness.** Make no exclusions based on post-intervention behaviour. A non-finite action is unselectable; if S0 is non-finite, exclude the window in every arm and count it. Filled modes stay in and are flagged, with a sensitivity analysis dropping windows whose S0 has a fill.

**Tradeoff.** The literal mapping preserves the registration but not its meaning across models. ORD preserves meaning but is a new rule. Reporting both costs only analysis time.

## 3. Definitions that separate the four concepts

**Common elements**
- **Loss:** ℓ(w,a) is own Top-1 ADE over raw21–50.
- **Gain:** g_π(w) = ℓ(w,S0) − ℓ(w,π(w)).
- **Populations:** all 5,858 windows (ineligible windows contribute structural zeros) and the 3,247 eligible ones. Report both and state which one the 1% margin refers to.

| Concept | Definition | Information set | Fit / evaluate | Control |
|---|---|---|---|---|
| Attainable hindsight | H = mean of max over {S0} ∪ replacements of g; deletion and order kept separate | Truth | No fit | H on rotated/sign-flipped menus with matched count; six-mode oracle; split by argmax-stable versus flipped |
| Realized decision | g for C-eval, N6, S(F0) | Decision-time only; rule fitted on other folds | Nested scenario folds; truth used only after the decision | C-train, N1–5, N6-1se |
| Extra information (H1) | N6(F0+X) − N6(F0), with X summarizing replacement outputs; execution fixed | F0 versus F0+X | Same folds | X from donor or rotated menus |
| Extra execution (H10) | S(F0) − N6(F0+X); or a "blind" arm that picks a replacement from F0 and pre-forward physical descriptors, compared with N6(F0) | Equal on both sides | Same folds | S on placebo menus, S_donor |

The registered W2 remains as registered. Read it as the joint effect of information and execution **[D]**. The X and blind arms are **[P]**.

**Uncertainty**
- Use a paired scenario-cluster bootstrap. It is conditional on the trained models and the fold assignment; repeat fold seeds to show split variance.
- Report each seed and the seed-mean. Two seeds support claims about these trained instances only, not about architectures.
- Test W4 first and W2 only if W4 passes.
- Fix the readings in advance: positive (lower bound above the margin), equivalent (interval inside ±margin), imprecise (interval crosses the margin, so no directional claim).

**What survives each outcome**

| Outcome | Claim that survives |
|---|---|
| W4 positive in both models and seeds | Predictable S0 bias beyond speed recurs outside the earlier stack; nothing about neighbours |
| W4 equivalent | No exploitable F0 structure in these instances; earlier results are not refuted |
| H well above placebo H, realized ≈ 0 | The H4 gap replicates |
| H ≈ placebo H | The "opportunity" is an order-statistic artifact |
| Seeds discordant | Instance-specific result; no model-level claim |
| Models discordant | Attributable to architecture, recipe or adapter (cohort is shared), but not to which one |
| New versus earlier backbones | Sign replication only; magnitudes are confounded by cohort and slot count |

## 4. Missed issues, priorities and open decisions

**Follow-up, ordered by evidence per cost**
1. **Fix the ledger now (hours).** Rehearsal predictions also allow truth-free checks: sigmoid saturation, stored versus ledger argmax, fill frequency, constancy of the candidate set, and whether move equals S0. Skipping this leaves the mass-dependent quantities unrecoverable.
2. **Freeze the mapping and conventions (a document).**
3. **Zero-forward analyses on the planned ledger:**
   - the replace-minus-move identity contrast;
   - the mode-flip decomposition of H (DenseTNT needs endpoint matching, because NMS modes have no identity across forwards);
   - cross-seed transfer of the hindsight choice, which also serves as the noise comparator if the models are deterministic.
4. **Count-matched menus.** A hash-keyed subsample of fixed size per window makes H comparable to the 14-slot study and can cut the nL forwards if compute binds. Do not use an order prefix, which favours near neighbours.
5. **Descriptive reliability check of Top-1 scores, out of fold.** This is for interpreting probability-weighted ADE only; do not recalibrate the primary analysis.
6. **Blind-selection and F0+X arms.** Run these only if the paper makes separate H1 and H10 claims.
7. **Not recommended now:** more seeds or 14-slot retrains. They are justified only for architecture-level claims.

**Doing nothing additional.** The registered pipeline will run, but probability-dependent quantities will be mapping artifacts, H will not be comparable across slot counts, and W2 will be uninterpretable as execution. I would do items 1–3 at minimum.

**Open decisions that can be settled before outcomes**
- primary mapping, after the loss check;
- endpoint definition;
- population for the margin;
- seed pooling and the single-seed-pass case;
- fill handling;
- menu-size matching;
- whether C-train uses in-sample training residuals, which understate bias.

Results do not need outcomes-based tuning of any of these.