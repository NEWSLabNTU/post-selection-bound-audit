# Consultation round 31: WOMD Addendum 04

Please answer only P3.1, P3.3, P4, P5, P6 and P9: six questions. Other pending items are outside this consultation. Five of them (P1, P2, P3.2, P7 and P8) were ruled on 20 November 01:02; the parts relevant here are stated below as settled context. Do not reopen them. This packet is self-contained and offers no recommendation. Draft status is not approval. Consequences below describe what each rule would do, not observed WOMD results. Source keys/lines identify the companion SOURCES_R29_R31_v2.md (R0102 is the 20 November 01:02 ruling record, items 3–5); essential text is reproduced here. Original-language quotations are verbatim, followed by English explanations where needed. All ruling times are UTC+08:00.

## Background and settled context

The study measures changes to an ego predictor's error under input-object interventions, hindsight best legal swaps, and policies that use available information. J is Top-1 ADE over +0.1–3.0 seconds in mm. S0 is the native input/prediction; D(a) = J(S0)−J(a), so positive gain means lower error. H = max(0, best legal swap gain). With 14 occupied non-ego slots and L outside candidates, a replaceable window has 14L legal swaps. WOMD is a separately trained AutoBot replication; it has one window per eligible scenario and scenario-equal aggregation. Its results are not a controlled dataset-effect estimate or a claim about all WOMD/other models. [P25:9–15; ST:94,269; WREG:9–13,49]

The related nuPlan study uses windows→recordings→vehicle-days aggregation. Development has 2,915 windows, 146 recordings and 40 days; confirmation has 243 recordings and 243 days before eligibility, one recording per day, with another 631 confirmation-side recordings not selected. The 22:46 correction confirms that within-recording and within-day held-out matching coincide. Its frozen θ1 = U_Pdel, θ2 = Del_sel−Del_rand, θ3 = F_excess_Gdirect, θ4 = F_Gdirect family remains unchanged, and formal population inference remains closed. These nuPlan rules do not authorize new WOMD analyses. [ST:70–83,111,212,237–238; SPL:33,39–40; R2246:17–21]

The **18 November 21:52 / 19 November 15:46** endpoint hierarchy gives N6 over calibration priority and S over N6 key-secondary status. On WOMD the calibrated baseline is C-eval, fitted within nested evaluation folds; W4 = N6−C-eval is primary, W2 = S−N6 key secondary, and W1 = S−C-eval / W3 = C-train−S0 are secondary. S here denotes a policy; S_B in the retest formulas below is a different, normalized statistic. The current addendum records marginal 95% endpoint bands, while the noise-control rules and two descriptive contrasts have their own levels below. This consultation does not reopen endpoint roles or levels. [R2152:16–18; R1546:21–31; WD:126,224–234,290]

For context, nuPlan's three new increments receive two nominal 98.75% bands, city-stratified day resampling and vehicle-ID/date clustering, unvalidated for those contrasts. For 0 and Δ separately, its wider-band wording distinguishes outside both on the same side, outside only the day band, inside both, and outside only the cluster band; the last case does not strengthen the conclusion. This convention is not transplanted into WOMD's scenario resampling. [R1546:24–28; ST:218–225]

**Timing boundaries.** WOMD's frozen registration forbids evaluation future-truth reading before all three seeds finish training. The addendum must be frozen and timestamped before any evaluation truth is read. The current sequence gives each seed exactly one truth reading, performs all scoring from that in-memory truth, and calculates cross-seed quantities from permitted scalar/key outputs without reopening labels. Positive-amplitude predictions must be sealed before truth; a failed truth run stops without fixing code and rerunning it. Exact relative timing of addendum freeze, seals and gate completion is the limited P3.3 question. [WREG:52,58; WD:124,392–397; S308:11]

The **19 November 15:46** ruling permits nuPlan's census and placebo calibration to proceed first and requires exposure retraining to await WOMD's third seed. The **18 November 21:52** development selection/correction closure remains, apart from the separately specified P_diff exception of **19 November 21:15/21:39**, which allows no development outputs, including its own accuracy, to be read. That round's P_diff/reference/conditional analyses are secondary descriptions designed after development gains were viewed. None changes the WOMD questions below. [R1546:48; R2152:15; R2115:20–21,39–40; R2139:27–30]

## Definitions, rules and exact sentences needed for these questions

**Noise controls.** N1 translates one non-ego object at a time, L draws per occupied slot. N1b translates all 14 occupied objects per draw, using independent directions and the same 14L draw count. Each object's translation has amplitude δ. N1b's joint displacement norm is √14 times N1's at the same δ. For each method, take the positive part of the best gain within a window, then its eligible-scenario mean P̄ or P̄_b; ρ = P̄/H̄ and ρ_b = P̄_b/H̄ use the same seed and support. The registered amplitudes are 0.1, 0.3, 1.0 and 3.0 m; only 0.1 m drives the search sentences. Search count does not match joint displacement. [NREG:28–33,39–49,112–114; WD:131–136]

**Retest.** N2 shifts each occupied non-ego object and outside candidate once at ε = 0.01 and 0.1 m, reusing each object's shift across actions. It scores the original winner on the perturbed target ledger relative to that ledger's own S0′; signed gain D′ may be negative. R_B(ε) is the mean gain of B's own original winners on B′ divided by H̄′_B. T_B is the average of the two other seeds' original-winner gains on B's original ledger, each normalized by original H̄_B. S_B = (R_B(0.1)−T_B)/(1−T_B). [NREG:32,53–57,93–95; WD:137,140–141]

**Step 1a in the working draft.** Other seeds A/C retain their original winners, selected only for a strictly positive best gain; ties use outgoing-slot order then incoming-ID UTF-8 bytes. Genuine abstention, including L=0, contributes zero. On B's perturbed ledger, Q′_A = mean(D′_B(a_A))/H̄′_B and analogously Q′_C; T′_B = (Q′_A+Q′_C)/2; S′_B = (R_B−T′_B)/(1−T′_B). Missing records/actions cannot be converted to abstentions. T′=1 makes S′ undefined; H̄′=0 makes its dependent ratios undefined. The formulas apply at both amplitudes, but only the 0.1 m S/S′ values enter retest readings. **20 November 01:02 ruling:** the 15:46 retest rewrite and option C (T′/S′) both apply to WOMD; at 0.01 m, T′ and S′ are reported as points with bands, descriptively only and outside every reading; H̄′/H̄ is reported as points only. [R0102, items 3–4; R1553:13–17; N03:35–41; WD:140–142,169]

**WOMD bands and usability.** The 12:22 ruling sets each noise-control seed's bands to nominal 98.75%, using 20,000 common scenario-resampling rows, explicitly changing the frozen noise registration's 2,000. The first 2,000 rows remain the frozen prefix. The working draft uses linear percentiles 0.00625/0.99375, recomputing ratios within each row with scenario multiplicity. An undefined required draw makes that quantity's band NA; a finite point remains reportable. Noise readings require all three seeds to pass the existing usability gate; otherwise report passing seeds' numerical values and mark readings inapplicable. Missing one incoming source makes T/S or T′/S′ NA, without substituting the other. Bands condition on the fitted checkpoints and assume scenarios independent; they do not include training variability or supply a WOMD familywise guarantee. [R1222:11; NREG:112; WD:133,281–296]

**Existing WOMD usability gate and preserved scope.** The model-minus-constant-velocity Top-1 ADE difference must have a two-sided 95% scenario-bootstrap upper bound strictly below zero; equality fails. Frozen items 1–8, including this gate, retain 2,000 shared resampling rows, means over defined scenarios in each draw and missing-ignoring percentile calculation. The 20,000-row and any-required-draw-undefined rules above apply to newly defined quantities, not retroactively to this gate. A missing noise band is not a failed model gate; nuPlan's additional minADE@6 criterion is not part of this WOMD gate. [S308:120; WREG:78; WD:133,275–286]

**15:46 ruling on search sentences, verbatim:** “门槛与次序不变”; “带写明"名义 98.75%"。WOMD 再加"假定场景彼此独立"。” Equality is fixed: 0.50 does not pass the high branch; 0.20 passes the low branch. The same ruling changes retest branches 3–5 to literal wording, removes seed-specific-component claims and disallows the “numerical accident” characterization at 0.01 m. [R1546:35–42]

**Addendum 03 status.** It was approved frozen at **16:58**, with frozen text timestamped **16:59**, and explicitly says “适用对象为 nuPlan 三颗正式种子 20261006、20261007、20261008。” Its English sentences are reproduced as frozen-text evidence, not quotations of earlier consultation answers. Applying a wording or missing-data rule to WOMD must respect its own rulings and the questions below. [R1658:19–23; N03:3,7]

The search high branch is satisfied if either method has all three lower bounds l>0.50. The low branch, considered afterward, requires both methods' three upper bounds u≤0.20. Addendum 03 first requires all six bands; P5 asks whether WOMD should carry over that completeness precondition. Its exact sentences are:

> For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).

> If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.

> With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).

[N03:11–27; WD:148–164]

The retest order in the working draft is:

1. Require bitwise zero-amplitude full-ledger agreement and each seed's R(0.01)≥R(0.1), equality included; otherwise stop interpretation and investigate, including missing prerequisite R.
2. After that prerequisite, any defined S or S′ upper bound u<0 triggers its own diagnostic and ends interpretation. u=0 does not trigger. Missing another band does not invalidate a known negative witness; absent a witness, missing required input blocks proceeding to later branches.
3. Otherwise require all six S/S′ lower bounds ≥0.80.
4. Otherwise require all six lower bounds ≥0.50.
5. Otherwise require all six bands to satisfy l≤0≤u≤0.20.
6. Otherwise report numbers only. [N03:33,43,53,59,65,71; WD:168–188]

The two diagnostic sentences were approved **verbatim at 16:44**, with one sentence per witness, seed order first and S before S′; a sole S′ witness makes no claim about T:

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation.

Under the 01:02 ruling, WOMD adds no separate approval field for these two sentences; a provenance note states that the wording is the same as Addendum 03, approved at 16:44. [R1644:15–18; N03:45–49; R0102, item 5]

The exact branch-3, -4 and -5 sentences are:

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

> Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.

[N03:55,61,67]

## Questions

### P3.1 — Independence qualifier on retest sentences

**(a) Decision.** Whether to add “treating scenarios as independent” to the WOMD retest sentences, and where.

**(b) Governing text.** The 15:46 search ruling says “WOMD 再加"假定场景彼此独立"。” Its retest clauses do not include that addition. [R1546:37,39–42] The carryover checklist says “采用同一组英文论文句及场景独立限定”. [CARRY:17; unfrozen checklist] The branch-2 wording above was approved verbatim at 16:44. [R1644:15–18]

**(c) Verified facts.** The current draft adds the qualifier to search but marks its retest extension unresolved. Addendum 03 governs nuPlan, so its lack of a WOMD qualifier is not a prohibition. Branches 3/4 explicitly mention lower limits; branch 5 has no band label. [WD:164,189; N03:7,55,61,67]

**(d) Options.** A: add it only to search, preserving the recorded literal scope but leaving retest sentences without their own explicit independence qualifier. B: add it to retest branches 3–5, making that condition visible there while specifying suitable placement for each sentence. C: also add it to branch-2 diagnostics, making all retest sentences explicit while modifying wording approved verbatim. C therefore requires an explicit wording amendment, not an assertion that it was already approved.

**(e) Links.** P4 controls placement/scope in search; P9 controls whether retest diagnostics remain available after missing keys.

**(f) Request.** Choose A/B/C, supply exact resulting sentences or exact insertions, and distinguish an assumption from a verified fact. Give reasons, facts that would change your choice and missing information.

### P3.3 — Timing of row-key resolution and prediction seals

**(a) Decision.** Choose the relative order of addendum freeze, all positive-amplitude seals and execution gates, while preserving all pre-truth requirements.

**(b) Governing text.** Current draft: “第 9、10 项的全部正幅预测在读真值之前封存并取 SHA。” [WD:393] Carryover checklist: “解决行键停止项、确认全部正幅封存，再冻结并打时间戳。” [CARRY:19; not frozen] CL308 separates “the early producer pin, individual data seals and final prospective code freeze as separate dated records.” [S308:11]

**(c) Verified facts.** CL308 wave 1 yielded during Gate K, with return code 4 and resumption allowed. Its completed K partitions had passed; it did not report a key-check failure. No positive-amplitude partitions or seed seal manifests were produced in that wave. K must restart from the beginning on resumption. Subsequent execution/sealing status is unknown here. The formal pre-read freeze binds the already timestamped approved addendum and the full release evidence; the specification does not independently order addendum freeze against all individual seals. [REP308:7–18,151; S308:11; P:83–100]

CL308 already fixes this partial order: P/T/U/K and pseudo-truth array checks; then full R/V and resolution of R investigations; then the qualified producer pin; then positive production and per-seed seals. Its eight gates/checks are:

| Gate/check | Existing requirement |
|---|---|
| P | Zero-amplitude constructed input fields match native input bytes exactly. |
| T | Independently reconstruct positive inputs, action identities and actual model inputs. |
| U | Independently reproduce random-stream keys, vectors, order and multiplicity. |
| K | Full key round trip has zero missing, extra, duplicate or transposed rows. |
| R | Zero predictions have finite fields, maximum trajectory-component difference ≤0.001 m and unchanged Top-1. Above 0.0001 m, including exactly 0.001 m, investigate before pin/freeze; above 0.001 m or any Top-1 change fails. |
| V | Zero N2 inputs, ledger fields and action identities agree bitwise; no tolerance. |
| Pseudo-truth | Substitute native Top-1 trajectories for truth; require complete keys, zero native ADE and nonpositive action gains; integrated scorer equivalence must later be established. |
| Seal | Verify positive files, fields, coverage, receipts and hashes against the complete plan. |

Final reader release additionally requires all three trained seeds, the approved timestamped addendum, complete signed seals/gate receipts and integrated scorer/stand-in equivalence. First-two-seed production may proceed under the common qualified pin while seed three is pending; this is an existing permission, not a claim of completed execution. [S308:9–11,41–52]

Separately, the current document requires training-side error/displacement tables and C-train table values to be sealed before addendum freeze. Beforehand the executor reports only counts, speed distributions and hashes; the reviewer reads values only after freeze. P3.3 changes neither this embargo nor the requirement to prepare C-train before evaluation truth. [WD:394; S308:11]

**(d) Options.** Sealing A: require all seals before truth only, allowing addendum freeze earlier; this separates scientific freeze from late seed production. Sealing B: require all positive seals before addendum freeze; this binds freeze to completed production and delays it until seed three and sealing finish. Gate A: leave Gate K to CL308's execution specification, avoiding another registration dependency while retaining its execution requirement. Gate B: require all item-9/10 execution gates, including K, before truth in the addendum, making that dependency explicit there. Gate C: require them before addendum freeze, bringing execution evidence into freeze but delaying it. Sealing B and Gate C add ordering relative to addendum freeze; Gate B restates existing pre-truth execution requirements in the addendum.

**(e) Links.** P9 integrity handling and the single-read integration barrier.

**(f) Request.** Choose one sealing and one gate option; give an ordered sequence distinguishing scientific addendum freeze, producer pin, individual seals and final reader release. Identify what can proceed while a prerequisite is pending, reasons, choice-changing facts and missing receipts.

### P4 — Placement and scope of the search qualifier

**(a) Decision.** Locate the independence qualifier in high/low search sentences and decide whether the √14 sentence also receives it.

**(b) Governing text.** “WOMD 再加"假定场景彼此独立"。” [R1546:37] The exact three source sentences are reproduced above. [N03:15,21,27]

**(c) Verified facts.** The ruling does not distinguish sentence position or explicitly specify the √14 sentence. High/low sentences end in a parenthetical nominal-band label; the √14 sentence concerns displacement scale. [R1546:35–38; P:104–118]

**(d) Options.** Placement A: inside the parentheses — “(nominal 98.75% lower limits, treating scenarios as independent)” — attaches the condition to the limits. B: after the parentheses, before the period, attaches it to the whole sentence. C: a separate following sentence preserves the quoted sentence verbatim and states the assumption separately. Scope A: no qualifier on √14, distinguishing its geometric content. Scope B: add it there too, giving all three search sentences the same explicit qualification. These are independent choices; none changes thresholds.

**(e) Links.** P3.1 for consistency across retest/search; P5 for when a sentence may be used.

**(f) Request.** Select placement and scope, provide exact final text including punctuation, and explain reasons, choice-changing facts and missing information.

### P5 — Missing bands in the search reading

**(a) Decision.** All-six-bands completeness first, or logical evaluation of each priority predicate?

**(b) Governing text.** Addendum 03: “两个方法、三颗种子的六条所需带中任一缺失或为 NA，只报数值。” [N03:11; nuPlan] The current WOMD general rule says “若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。” [WD:282] The 15:46 ruling preserves search thresholds/order, changes the wording and explicitly retains l>0.50 and u≤0.20, without settling WOMD's missing-band rule. [R1546:35–38; P:132]

**(c) Verified facts.** For a method's “all three” predicate, a known failure makes it false and all three known successes make it true. Across methods, one true method proves the high predicate. An unknown band supplies no success and does not permit bypassing an undecidable earlier predicate. All three seeds' usability must still pass. These distinctions are in the earlier WOMD packet and general draft rule; prior-answer text is not reproduced. [P25:45–47; A25C:20; A25F:16–19; WD:281–282]

**(d) Options.** A: retain the special completeness precondition; any missing required band yields numbers only even when the other method's three lower bounds exceed 0.50. This matches nuPlan's frozen search handling but forgoes a logically established high predicate. B: retain WOMD's general witness rule; that same configuration can use the high sentence, but an undecidable high predicate blocks the low branch. This retains determined predicates with incomplete data but differs from nuPlan's completeness rule. Neither treats missing as favorable or as a failed usability gate that can be ignored.

**(e) Links.** P4 wording and P9's separate retest missingness; search and retest need not share identical completeness rules.

**(f) Request.** Choose A/B and give a complete decision table for missing/nonfinite bands, known successes/failures in each method, equality l=0.50/u=0.20 and unavailable gates. Preserve priority. Explain reasons, choice-changing facts and missing information.

### P6 — Auxiliary 98.75% bands and two meanings of level dependence

**(a) Decision.** Set auxiliary-band scope, revise or retain a historical label, and distinguish reading dependence from forecast-scoring dependence.

**(b) Governing text.** **15:46:** “N6 − M1、M2 − C-eval 两个描述读法定在固定 95%，同一批行的 98.75% 带列在旁边。” “两个水平给出的读法不同时，标"取决于水平"”. [R1546:30–31] **12:22:** forecasts P13/P14 are judged at 95% and 98.75%; “两者一致才记命中或不中，不一致记"取决于水平，不判分"。” [R1222:12] The historical clause calls 98.75% “只用于判分的带”. [R1222:12; WD:365]

**(c) Verified facts.** The draft's fixed 95% descriptive bands include each seed and the passing-seed mean. The ruling adds same-row 98.75% bands but leaves whether each seed also receives them unspecified. N6−M1 uses l>0/full-axis worse, u<0/full-axis better, otherwise unresolved; M2−C-eval uses positive/negative/unresolved whole-policy gain. Zero endpoints count as containing zero. The pooled reading requires at least two usable seeds; individual seed values are descriptive. [WD:275–281,291,347–352]

C-eval is fitted on other evaluation folds. M1 retains N6's action windows and step sizes but uses the full predicted-residual direction, retaining N6's correction if that direction has zero norm. M2 substitutes a donor residual prediction and reapplies the recipient's gate, so its acted-on set can change and the comparison concerns the whole donor policy. Pool by averaging usable seeds' paired gains within each scenario before shared scenario resampling, not by averaging band endpoints. Bands condition on stored fits and checkpoints and omit refitting/training uncertainty; shared fits and donor reuse are not repaired by changing the nominal level. P13 concerns N6−M1; P14 concerns M2−C-eval. [WD:224–234,258–270,275–296,347–352,382–383; D290:59–60; SUP290:19; A26C:7,15]

P13's event is a band containing zero; P14's event is an upper bound below zero. Apply each event at both levels: agreement yields hit/miss; disagreement yields no score. This is distinct from whether the positive/negative/unresolved descriptive sentence changes. For example, M2's 95% band wholly above zero and 98.75% band containing zero changes the reading, but P14 misses at both levels. This is a hypothetical illustration, not an outcome. [WD:365; P:151–158]

**(d) Options.** Scope A: auxiliary bands only for the pooled readout, limiting extra display to the decision quantity. B: also show them per seed, exposing seed-specific variability with additional bands that do not govern new readings. Label A: retain “only for scoring”, preserving historical transcription but leaving an inaccurate current-use description. B: change it to, for example, “separately extracted”, updating the description without changing scoring. Distinction A: retain current text, leaving the two uses to their separate sections. B: add a sentence explicitly differentiating them, increasing clarity and text. Decide all three independently.

**(e) Links.** P5 missingness and P3.1/P4 explicit assumption wording. No nuPlan 95% descriptive rule is inferred.

**(f) Request.** Choose scope, label and distinction; supply exact text. Specify missing auxiliary bands, zero-touching and insufficient usable seeds without changing P13/P14's scoring rule. Give reasons, choice-changing facts and missing information.

### P9 — Missing row or action key in step 1a

**(a) Decision.** Consequence when a source's genuine original winner cannot be resolved on a target perturbed ledger.

**(b) Governing text.** “缺记录或缺动作键不能当作弃权。” [N03:35; WD:141] Current WOMD text says “任何别的对账失败仍停止。” [WD:140] The nuPlan execution precedent states: “Missing input yields unavailable dependent quantities; an unexpected missing/duplicate action on a verified grid stops that affected computation and is reported.” [AM286:45; reference, not WOMD authorization]

**(c) Verified facts.** The transferred wrapper raises Stop on mismatched action identities. The working draft also has a quantity-missingness rule and a priority negative-witness branch; it has not specified which scope of stopping applies to this new join. Genuine abstention is an identified zero, whereas missing identity is not. [C168:211–216; WD:140–142,170,281–282; P:196–211]

On a correctly bound common scenario grid, original and perturbed ledgers enumerate the same legal action identities: a genuine original winner should resolve. Missing, duplicate or wrongly bound actions are integrity issues. Separately, WOMD's existing N2 zero-headroom exception requires a side with mean H=0 to reconcile to zero self-transfer; its self-transfer ratio is inapplicable and dependent ratios/bands are NA, while defined quantities remain reportable. Original H=0 with perturbed H′>0 gives R=0; H′=0 makes R and other ratios depending on H′ unavailable. This exception does not permit zero substitution for a missing key. The new join's stop/publication scope remains the choice below. [AM286:11,43–45; WD:140–141; S308:46,48–50]

**(d) Options.** A: treat it as reconciliation failure stopping the entire N2 delivery; item 10's results and diagnostic/numbers-only paths are withheld, while the failure is reported. B: stop the affected T′/S′ computation and report other quantities; the source-listed interpretation makes dependent later branches unavailable and reports numbers, retaining unaffected measurements with a declared incomplete item. C: mark affected target/amplitude T′_B/S′_B NA, report missing counts and apply the general missing-data rule; another defined negative witness may still trigger branch 2, while unresolved predicates block later branches. B and C need explicit distinction about branch-2 eligibility; neither silently drops the missing scene/source or substitutes zero, another winner or the remaining incoming source.

**(e) Links.** P3.3 key/gate prerequisites; P3.1 diagnostic wording. P5 concerns search bands rather than these join failures.

**(f) Request.** Choose A/B/C; distinguish absent input, unexpected missing action on a verified grid, duplicates and wrong binding. Specify whether stopping covers one target/amplitude, all T′/S′ or all N2; enumerate retained outputs and permissible branch-2 witnesses. Preserve the one-read rule. Give reasons, choice-changing facts and missing information.

## Unknown facts and response format

Final eligible scenario counts, actual WOMD outcomes/band availability, completion of seed three, later Gate K execution, positive-prediction seals and integrated-reader qualification are not established here. No missing-key event is asserted to have occurred. Gate K's documented yield must not be presented as a failed key check. Sources do not settle the six choices above; the frozen nuPlan addendum and unfrozen carryover checklist have different authority and scope. [REP308:7–18,151; S308:10–11; P:53–64,80–158,196–211]

Answer in English with exactly one section for each of P3.1, P3.3, P4, P5, P6 and P9. Give the choice first, then reasons, exact wording/rules, facts that would change the choice and missing facts. For any numerical threshold, state its value, equality assignment, boundary and uncomputable handling and basis; settled thresholds are not being reopened. End with **Missing facts**, distinguishing facts essential to the decision from execution checks. Do not answer the excluded pending items.
