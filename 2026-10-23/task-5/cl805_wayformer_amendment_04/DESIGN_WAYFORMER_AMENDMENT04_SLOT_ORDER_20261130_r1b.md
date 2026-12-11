# DESIGN r1: Wayformer Amendment 04, slot order (synchronised permutation gate; noise controls read on re-sorted inputs) - one page

Tier 3 - if this is wrong we register a permutation gate that cannot fail or a noise-control reading that measures a different quantity in the two models, before the first Wayformer noise forward and label; recovered before the owner signs the exact bytes, since no Wayformer noise forward, scoring or label exists for this question.
Action: none
Written 2026-11-30 18:04 by the reviewer session "Wayformer装批修订审查"; skills release `T5\cl635_skills_release_active`. Draft under design: Amendment 04 r1 [C01]. Owner's rulings: 14:35 and 14:54 on the permutation part (recorded in the ledger), 17:50 on the noise part [C06]. Sealed probabilities: digest in the handoff message, path withheld.

1. **Claim.** Paper sentences served: (a) "The Wayformer ledger is numerically equivalent under any reordering of the agent slots once the model's slot-index parameter is reordered with them, and every ledger input is in native slot order"; (b) the registered noise-control sentences (search reading at 0.1 m, retest branches at 0.1 m), read for Wayformer on inputs that native preprocessing would give for the perturbed positions with slot membership fixed, so that the two models' noise floors are one estimand. Strongest version: both models' noise readings at 0.1 m rest on native-order inputs, with the order mismatch and the slot-boundary crossings disclosed per amplitude for both models.
2. **Rivals.** (i) The synchronised gate passes because the permutation was never applied: separated by the execution witness (amendment section 2 item 3: at least two valid agents moved, output not bit-identical). (ii) The gate passes but ledger inputs are out of native order (so the gate says nothing about what was scored): separated by the full-ledger rank check (section 2 item 5). (iii) Wayformer's noise floor is raised by the slot-index mismatch rather than by the perturbation: separated by reading S as primary with R paired draw by draw and the paired difference band (section 3 item 5). (iv) The cross-model difference in noise floors reflects different estimands: removed by S, given AutoBot has no agent-index parameter (facts 1 to 3). (v) Re-sorting is still not the native input where an agent crosses the boundary: not separated; disclosed per amplitude for both models (section 4), no reselection. (vi) A re-sort bug that silently changes content: blocked by zero-amplitude S = R bit for bit and check T on every positive-amplitude input (section 3 item 6) [N01].
3. **Controls.** Positive: the unsynchronised witness must change the output (fails if the reorder is a no-op); the rank check must flag a stored input with two adjacent valid slots swapped (the executor's fixture). Negative: at zero amplitude S must equal R bit for bit; the synchronised permutation must stay within 1e-3 m with identical Top-1 (rehearsal: 16/16, largest 3.82e-6 m).
4. **Resolution.** The gate is a per-run tolerance (1e-3 m against a measured repeat difference of 0 and a synchronised difference of 3.82e-6 m). The noise readings keep their registered resolution (nominal 98.75% city-stratified day bands, 10,000 resamples); the paired S minus R difference shares the resamples, so its band is narrower than either version's band (inference; pairing removes the common day effect).
5. **Outcome table** (primary reading = S at 0.1 m; branches as registered).

| Region | Sentence the paper may write | Next step | My probability (sealed) |
|---|---|---|---|
| Gate passes on every checkpoint, witness and rank check clean | sentence (a) | score | in the sealed file |
| Gate or witness or rank check holds on a checkpoint | none for that checkpoint until the cause is found | investigate before interpretation (v1.0 line 71) | in the sealed file |
| S and R in the same branch for every sentence reading | the registered branch sentence, both versions in the table | none | in the sealed file |
| S and R in different branches | the S-branch sentence plus the fixed disclosure sentence of section 3 item 4 | report both; no reselection | in the sealed file |

   The last two regions give the same main sentence by design (the primary reading decides it; the secondary is disclosed). The owner ruled this at 17:50 [C06].
6. **Strongest construction.** Carried in from the rehearsal: the fixed permutation's failure is explained by the slot-index parameter (synchronised diagnostic), so the gate tests the pipeline, not the model's training distribution; Fable's coverage (under-filled and deletion inputs) and copy binding; the owner's witness rule (no 1e-3 m line on the unsynchronised run) and tie rule; re-sort instead of exclusion (keeps the registered draw count of v1.0 line 262 and does not select small perturbations).
7. **Cost.** Gate: about 16 forwards per speed-list input per checkpoint (two per order). Noise: the S version doubles the noise forwards; at the formal 20261006 rate of 510.20 actions per second that is about 13.6 h per seed and 41 h for three seeds (estimate from 25,003,788 extra forwards per seed). No added label access. AutoBot boundary measurement: on processors, label-free, under supplement 07 [C07].

```claims
C01 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r1.md | 008edf3d181f1160a974e3d777f15d709ad7d552a39446b190401c1b12ecb30b
C02 | sha | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\i2.json | f0cd28c61c80facb8deff6740565158d7c3147d601843c1246d31fde84c314a9
C03 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_S20261006_FORMAL_20261130.md | 9 | contains "510.20"
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 262 | contains "与单对象保留同一搜索次数"
N01 | nocode | describes checks the amendment registers for code not yet written
C06 | ruling | T5\cl805_wayformer_amendment_04\RULINGS_2026-11-30_1750_amendment04_noise.md | 7 | contains "不重排的登记版作次要读数并列"
C07 | sha | T5\cl805_wayformer_amendment_04\SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY.md | 36bc76682998d98a7bfb31e5a57c77fc110f6890e017a324ae9220ad08e5e0b5
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "T5、置换或改批超差先调查后解释"
```
