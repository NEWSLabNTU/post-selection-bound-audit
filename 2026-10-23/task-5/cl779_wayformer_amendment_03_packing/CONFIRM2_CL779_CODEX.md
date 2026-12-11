REVISE

# CL779 second confirmation, Amendment 03 r3 and design r3

Tier 3 document review before signature. The accounting of packing comparisons, abstentions and failed seeds is now consistent. One success condition still needs to be explicit in the normative amendment. One synthetic control needs a stronger fixture specification.

## Three previous MUST items

1. **MUST — RESOLVED. All packing comparisons.** The reference is the formal pass. Both passes in every registered packing comparison receive the action-alignment and recomputed first-maximum checks. A B10-only flip therefore appears in its own comparison count even when formal and singleton outputs agree. Only formal versus singleton supplies the scientific displacement bound. Repeat, fixed-permutation and map-order controls keep their identity checks. Amendment r3:9,14–20; Plan:71–72.
2. **MUST — RESOLVED. Abstention and zero bounds.** For a sole replacement with formal gain −0.1 mm, e(S0)=0 and e(r)=0.2 mm, line 33 now assigns a 0.2 mm bound even though formal H=0. This covers alternate H=+0.1 mm. Fixed fitted-policy abstention contributes zero; a structural window has no replacement. On eligible windows R_swap retains its uniform mean, including negative gains. Amendment r3:24,28–41.
3. **MUST — PARTLY. Band status is resolved; the point-success branch is ambiguous.** Section 5.5 assigns distinct dispositions to a registered point-only reading, a recorded unusable band, a missing required artifact and a usable band. Missing artifacts and failed reproduction stop; neither can reach a success row. Section 5.8 defines a comparison-level constancy test and explicitly makes class (d) certification conditional on all relevant comparisons passing. Its next sentence says classes (a) and (b) “are certified on the point alone” without imposing the corresponding condition for those classes. Section 6 then licenses an unchanged-point sentence. Amendment r3:44,51–52,63–66.

   **Counterexample.** A class (b) reading has a recorded one-day city stratum and finite point +0.1 mm. Let b=0.2 mm and let the registered point predicate be strict positivity. The admissible range [−0.1,+0.3] contains both predicate values. The band status and reason remain reportable, and the point movement is bounded, but the unchanged-point sentence is unsupported. The same logic applies to a point-only comparison against any registered threshold. Bind both classes explicitly: certify the point **only if** the point and its range are defined on the registered support and every applicable point predicate is constant on that range. Otherwise report the available point/bound and the inconclusive or unavailable status. Preserve the class (b) band reason in either outcome. This makes the intended reading of the opening sentence executable and removes the competing unconditional reading. Amendment r3:46,50,52,64–65; stat_inference.py:203–211; Plan:398.

## Seven previous SHOULD items

| Item | Disposition | Evidence and consequence |
|---|---|---|
| Primary policy variants | **SHOULD — RESOLVED** | Full-window tuned, nested out-of-fold H_cv, G_direct and P_del are named. Fixed-threshold and forced variants are excluded. Amendment r3:28–29; Plan:36,83. |
| Check existence before division | **SHOULD — RESOLVED** | For usable reproduced bands, failure of the original or any resample SE lower bound stops the reading before computing Delta_r. Equality cannot cause division by zero. Amendment r3:44,47–51. |
| Registered equality convention | **SHOULD — RESOLVED** | Constancy of the actual predicate handles the singleton interval at a threshold: its value is constant even for a strict predicate. The remaining issue is applying the test as a condition of point-only success, above. Amendment r3:52; Plan:384–389. |
| Held-out inputs, day scope and pre-join order | **SHOULD — PARTLY** | Both ledger checks precede the unique join. Theta uses held-out day contributions and its registered index bundle. The claim is confined to the day component, with the cluster/fallback procedure deferred. The cross-reference still starts at item 4, which aggregates an already-defined beta_w. Add item 2 (lines 29–41) for the theta-specific per-window bounds with the held-out fixed actions. This is a reference correction; the formulas themselves are available. Amendment r3:36–43,72–75; Plan:398. |
| Point bound, endpoint ranges and success sentences | **SHOULD — PARTLY** | The two success rows now distinguish the point bound b from endpoint ranges and name only registered thresholds. Add the fixed-policy-choice and fixed-Delta qualification to the stand-alone point sentence too, as required by section 5.9. Its entry condition needs the MUST correction above. Amendment r3:52–53,63–65. |
| Failed seed in dependent results | **SHOULD — RESOLVED** | A failed source or target disqualifies its transfer direction; a failed contributor disqualifies the three-system mean. The individual-seed reporting stop is retained. Amendment r3:42,52,57. |
| Synthetic controls | **SHOULD — PARTLY** | Design r3:9 now asks for an actual recomputed endpoint movement greater than b, clears the independent abstention and competitor conditions in the winner fixture, and specifies positive-beta and zero-beta versions of the SE fixture. Two details for the control author are given below. |

**SHOULD — Synthetic controls, continued.** In fixture (b), compare the perturbed upper endpoint U′ with **the formal upper endpoint U**: assert |U′−U|>b and inclusion of U′ in the strict upper-end range. Testing only U′ outside theta±b can succeed even when U′=U. The leading clause already requests endpoint movement, so preserve that as a tested property. In fixture (d), equalizing two drawn days in one city need not make the stratified SE vanish. A second city can retain widely dispersed draws with zero beta, keeping se*_r>S*_r. Specify a registered draw for which all other within-city contributions vanish (or directly construct and verify se*_r≤S*_r). The zero-beta companion must begin with a usable band and positive SE in **every** registered draw. This makes the expected failure and pass follow from the fixtures. Design r3:9; Amendment r3:47–51; stat_inference.py:235–249.

## Other checks on the revised clauses

- **SHOULD — RESOLVED. Transfer branches A and B.** This distinct request in the prior confirmation is also closed. In A, c=a* preserves the destination packing-error term even if the source choice stays fixed. A switch to abstention costs exactly the magnitude of the formal destination gain. In B, retaining abstention contributes zero; any feasible replacement is covered by its absolute formal destination gain plus its destination gain-error bound. Structural windows exit before either branch indexes a replacement. Amendment r3:42.
- **NIT — Design summary.** Bring the design's claim and outcome summary into line with the two success rows and the missing-artifact status. Qualify “any flip enters e” as referring to the formal-versus-singleton pair; B10-only flips are reported on their own pair. The normative amendment already makes this distinction. Design r3:7–8,11; Amendment r3:20,63–66.

## Reading record

The dispatch SHA-256 matched the supplied digest. The matching receipt ends in RESULT: PASS. C01–C07 were read in full and matched their dispatch bindings. “Amendment r3” and “Design r3” above are C04 and C05. Additional files opened for this confirmation, relative to the workspace:

- cl779_wayformer_amendment_03_packing/CLAIMS_DISPATCH_CL779_CODEX_CONFIRM2_AMENDMENT03_r3.txt
- cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md (Plan)
- cl162_policy_pipeline_code/code/inputs/stat_inference.py

The examples are algebraic. No experiment or protected-data access was used. Only this confirmation was written.
