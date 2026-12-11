REVISE

# CL779 confirmation of Amendment 03 r2 and design r2

Tier 3, before signature. The nine development estimands are now identifiable, the fixed-choice gain bounds mostly follow, and the all-resample existence guard closes the main statistical gap. Three clauses still permit different scientific dispositions on the same inputs. The findings below distinguish those registration issues from conservative loss of resolution.

## MUST 1 from the review — PARTLY

**MUST. Carry the rule through every registered changed-batch comparison.** Amendment r2:9 refers all packing comparisons to section 3, but Amendment r2:14–15,20 specifies the integrity checks, count and reporting only for the formal-versus-certificate pair. The handoff expressly includes *every* registered changed-batch check (Handoff:14–17). For example, a B10 reordered batch could flip an action while its formal and singleton outputs agree. The literal section 3 count would be zero, and the flip would never have a named reference vector or a report row. For each packing comparator, specify the reference and comparison passes, validate both, and report the flip and reach status for that pair. Keep the section 5 certificate tied to the formal-versus-singleton pair. Repeat, permutation and map-order controls are already expressly preserved.

**No gap from omitting a probability threshold.** For formal winner i and new winner j, the formal top-two margin is at most p_i−p_j, which is at most |p_i−p′_i|+|p_j−p′_j|. Reach therefore holds for every consistent flip. The stored-index/first-maximum integrity check can fail independently. The design withdraws the causal interpretation and the displacement calculation follows the selected trajectories. Amendment r2:9,14–20; Design r2:8–9.

## MUST 2 from the review — PARTLY

**MUST. Limit the zero-on-abstention rule to choices held fixed.** Amendment r2:29 assigns zero reading and zero bound on abstention throughout the table. Line 33 gives H a positive bound on a replaceable window. Suppose its only replacement has formal gain −0.1 mm, e(S0)=0 and e(r)=0.2 mm. The alternate gain can be +0.1 mm. Formal H=0, alternate H=0.1 mm, and line 29's zero bound fails. The same issue would arise if the blanket rule were applied to the uncertified source abstentions of line 42. A structural no-replacement window has zero H bound. A replaceable oracle-abstention window needs line 33's bound unless abstention is certified. R_swap averages all legal replacements even if all gains are negative.

**Derivation for the remaining rows.** A fixed selected action contributes at most e(S0)+e(a) to the absolute gain change; a fixed abstention contributes zero. Averaging this inequality proves the uniform R_swap row. The common S0 loss cancels exactly in theta2–4. The resulting bounds are the selected deletion's e plus the 31-deletion mean, the selected replacement's e plus its row mean, and the selected replacement's e plus its slot deletion's e, respectively. Theta1 duplicates the selected P_del gain. These agree with Plan:24–25,32–35,305. Apply the theta contributions on the corresponding policy's fired windows with zero extension over the registered full support. H follows from the maximum inequality, including the zero option. Day and common-support seed averaging preserve all bounds. Amendment r2:28–43. **SHOULD** name the tuned, full-window policy variants, since Plan:36,83 also distinguishes fixed-threshold and forced variants. The gate's proposed minADE extension was omitted (Gate r2:38); explicit exclusion at Amendment r2:28 is scientifically sound.

**Transfer construction is sound under the branch-specific reading.** With a stored positive winner a*, a possible new winner c must overcome the formal gap within e_src(a*)+e_src(c). Its target change is bounded by the stored target gain gap plus e_dst(S0)+e_dst(c); c=a* must be included. Switching to abstention costs exactly |g_dst(a*)|. From formal abstention, a replacement can become positive only if its formal source gain is at least −[e_src(S0)+e_src(c)]; retaining abstention costs zero. Taking a maximum over this superset suffices even if its alternatives cannot all occur simultaneously. **SHOULD** introduce the two branches explicitly, include the zero alternative, and skip the replacement branch for structural windows so an implementation never indexes e at a fictitious abstention action. Amendment r2:24,42; Transfer plan:49–56.

## MUST 3 from the review — PARTLY

**RESOLVED for the endpoint formulas and existence proof.** On common finite support with B≡1, the triangle inequality for the stratified SE seminorm gives |se′−se|≤S, also on each resample. Thus se>S and every se*_r>S*_r prove positivity everywhere required. Dividing the perturbed centered numerator by the positive lower bound gives the stated Delta_r; monotonicity at the registered rank bounds q. The endpoint products at line 50 are correct on this branch. This test is sufficient and conservative; a separate lower-bound proof is unnecessary. The point range is now checked even for quantities with bands. Amendment r2:41–53; stat_inference.py:196–211,241–260.

**MUST. Distinguish a registered point-only output from a missing required band.** Amendment r2:52 sends any reading “without a stored band” to the point-only check. For example, a required band's stored result can be unavailable because a city has only one effective day, while its point is finite, positive and b=0. The point passes; no endpoint exists to certify. If the artifact is missing unexpectedly, line 44's reproduction check cannot even start. Point invariance may be reported for its own estimand. Designated point-only, registered unavailable, unexpectedly missing, failed reproduction and existence uncertified need distinct dispositions before line 63 can be used. Plan:81–85,389,398; Amendment r2:44,51–52,63–65.

**SHOULD. Evaluate validity before division and handle equality by the registered predicate.** With se*_r=S*_r, line 48 would divide by zero; with se*_r<S*_r it gives a spurious signed value. Branch to line 51 before computing Delta_r, and report unavailable fields as such. At a threshold, the strict-same-side test is safe but incomplete: [0,0] preserves the registered comparison exactly. Gate r2:43 promises the registered equality treatment; Amendment r2:52 still cannot certify this example. Test constancy of each applicable registered predicate across its range, including the frozen equality convention (Plan:384–389), or explicitly describe the stricter test as conservative. A point-only range does not require any endpoint existence proof.

## MUST 4 from the review — RESOLVED for the held-out construction

**SHOULD.** Restricting the certificate to the original theta family's point and studentized day band is valid with the same fixed actions, support and theta-specific bounds, subject to the section 5 corrections above. Explicitly reference items 2 and 4 as inputs to item 5, use held-out day contributions and its registered index bundle, and confine the statement to the day component. No two-band classification follows until the separate cluster/fallback construction exists. Items 2–4 preserve post-approval label-free construction, the pre-seal ledger budget, the single join and post-join NA dispositions. The integrity and coordinate checks themselves are label-free; settling these checks before consuming the join would avoid discovering an already-detectable failure afterward. No additional held-out read is needed to settle this review. Amendment r2:28,41–53,69–74; Plan:177–179,331,342–345,389,398–400.

## MUST 5 from the review — RESOLVED for the two-axis decision

**SHOULD.** The envelope-crossing row now reports lack of certification. Coverage is a numerical lower bound with a denominator and no “substantial” cutoff. Make the success sentence conditional on the comparisons actually tested: identify b as the bound for the point estimate; give endpoint ranges separately and name only registered thresholds for that quantity. For a point-only result the sentence should identify the point. Carry a failed seed's integrity status into dependent three-seed means and transfer directions. Amendment r2:24,52,57–67; Design r2:7,11. The missing-band branch above is the remaining route to an unsupported success sentence.

## Remaining items

- **Batch wording — RESOLVED.** Full groups of 128 followed by the actual final group, no empty or cross-window group, and the investigation deadline are explicit. Amendment r2:7–10.
- **Controls — PARTLY (SHOULD).** The whole-shard rebuild and corrupted-index controls now test the relevant arrays. Real perturbations need no empirical witness. The promised predetermined counterexample to a b-only endpoint bound is still missing: an inward-crossing classification fixture need not exercise recomputation of se or q. Supply a fixed synthetic series/perturbation whose recomputed endpoint moves by more than b. Also specify beta for the near-equal-day fixture: with beta=0 and se*>0 it must pass existence however close the days are. Hold the positive-gain-versus-abstention inequality and all other competitors clear in the two-action margin fixture. Gate r2:55; Design r2:9; Amendment r2:24,45–52.
- **Attribution — RESOLVED.** Design r2:10 separates the synthetic multiples from the AutoBot endpoint-envelope measurements. The measured upper extreme and absence of undefined resamples are reported in CL772 report:245–247. These multiples describe allowable endpoint movement; they are not observed differences between packings.

## Reading record

The dispatch digest and matching PASS receipt agree. Required C01–C07 were read at the seven digests specified by the dispatch. Amendment r2, Design r2, and Gate r2 above denote C04, C05 and C03 respectively. Additional files opened for this confirmation, relative to the workspace:

- cl779_wayformer_amendment_03_packing/CLAIMS_DISPATCH_CL779_CODEX_CONFIRM_AMENDMENT03_r2.txt
- cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md (Plan)
- cl715_autobot_single_sample_ledger/records/PLAN_CL715_ADDENDUM_03_CROSS_SEED.md (Transfer plan)
- cl715_autobot_single_sample_ledger/REPORT_CL772_SUPP02_20261129.md (CL772 report)
- cl775_cl715_close_rulings_2213/HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md (Handoff)
- cl162_policy_pipeline_code/code/inputs/stat_inference.py

Review used document inspection and algebra. No subagents or experimental runs. No protected input was opened.
