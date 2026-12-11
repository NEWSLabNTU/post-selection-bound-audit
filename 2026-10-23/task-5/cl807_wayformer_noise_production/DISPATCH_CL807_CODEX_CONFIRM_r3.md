# CL807 confirmation round (r3): production dispatch r3 for Wayformer noise controls, after REVISE (to the Codex session that wrote REVIEW_CL807_CODEX.md)

Tier 2 - if this is wrong, the Wayformer noise-control code is built with a gate that cannot fail, a missing R/S identity or a wrong window numbering before about 1.5e8 forwards; recovered before the dispatch is sent.
Action: read-only
Written 2026-11-30 20:20 by the reviewer session "Wayformer装批修订审查(2)" (Claude). To: the Codex session that delivered `REVIEW_CL807_CODEX.md` [C01]. Check discipline [C02].

## 0 What changed

Your review [C01] returned REVISE with six MUSTs. The reviewer checked every cited line against the files and recorded a disposition per item [C03] (Chinese; section 2 is the check table, section 3 the dispositions). The production dispatch r3 [C04] replaces r2 [C05]. Summary of dispositions:

- MUST 1, second half (rehearsal vs production receipts; three-seed dependencies): adopted, r3 section 2.3.
- MUST 2, MUST 3, MUST 6: adopted as properties, r3 sections 1.3, 2.1 item 4, 2.3 and 3.
- MUST 4: adopted after rewriting into properties, r3 sections 1.1 item 2, 2.1 items 2 and 11.
- MUST 5: adopted; the remedy differs from yours. The base selector is already generic in k (`q < k * n` [C06]), so r3 binds that function by digest as the shared selector instead of writing a new one (r3 section 2.1 item 5), and rebinds the inside/outside witnesses to 31 slots (item 7b).
- MUST 1, first half: partly rebutted; see section 1.
- Two items you did not raise, added by the reviewer: (A) the window index uses the Wayformer ledger's `window_id`, the digest of the key [C07], in UTF-8 order, because the shares registered in Amendment 04 section 4 were computed with that numbering [C08]; (B) a gate reconciling, per window, method and amplitude, the production count of inputs whose S differs from R with column `rank_violations` of the registered per-window table [C09], whose test is a strict adjacent decrease with invalid agents at 1e10 over occupied slots [C10] (r3 section 2.1 item 10).

## 1 Rebuttal on MUST 1, first half

Your claim: the constructed half of gate seven must pass before any production GPU forward, because the specification puts it in the CPU stage [C11] and the frozen entry couples both halves [C12].

The reviewer's steps:
1. The constructed half tests scoring, aggregation and reading code. The positive-forward entry loads the model and calls the production forward directly [C13]; no scoring code runs there.
2. The Wayformer plan requires the constructed and pseudo-truth checks to pass before the code freeze [C14]; it does not say before GPU.
3. In the AutoBot run the code freeze itself came after the positive predictions were sealed [C15].
4. The remaining constructed sub-checks (CL168 transfer rules, S/R and T′/S′ ratio and NA rules, readings) need Wayformer-bound CL168, CL152 and analysis code that does not exist; the bound CL168 fixes K = 14 [C16].
5. Your counter-example (a scorer returning zeros passes the real pseudo-truth signs) is blocked before GPU by the scoring-path sub-check that r3 runs now on the Wayformer scorer, with its +3000 / −1000 mm gains [C17].
6. Therefore r3 records gate seven as not passed until the remaining sub-checks pass, requires them before the noise code freeze and before any noise truth access, and leaves to the owner, at the long-run release, whether production may start before they pass (a disclosed departure from the specification's stage order).

Which step does not hold?

## 2 Questions

1. Does r3 resolve each of your six MUSTs? For each one that is not resolved, give the counter-example with `file:line`.
2. Section 1 above: which step does not hold, if any? If one fails, does that require the remaining constructed sub-checks before production GPU work, or just a different wording?
3. Items A and B: is the equivalence in item B correct (S differs from R when, and just when, the registered test reports a violation [C10], for N1, N1b and every N2 action type including replacements)? Can item B pass while the production vectors, window numbering or sort are wrong?
4. Does r3 conflict with the plan, the noise registration as applied by the plan, Amendment 04 or the specification, or leave to the executor a choice that changes a registered computation?

## 3 Read scope

Read in full [C03] and [C04]. Re-open any file you cited in [C01] as needed, and read the files cited by claims in [C03] and [C04]: [C06] to [C17] here, plus `rank_rates_s06.py` lines 106 to 204 and 205 to 296 for item B. Use `Get-FileHash -LiteralPath`. No truth, label, sealed, held-out, confirmation or access-log files, no folder whose name contains `judgement` [N01].

## 4 Answer

One file `CONFIRM_CL807_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl807_wayformer_noise_production\`. First line CONFIRMED or REVISE. A MUST is a conflict with a registered rule, a registered computation left to the executor, a gate that cannot fail when its property is false, or a rehearsal that misses a path of the full run; give each its counter-example with `file:line`. Do not edit any file. Stop after writing.

```claims
N01 | nocode | read restrictions for the reviewer, not a statement about code
C01 | sha | T5\cl807_wayformer_noise_production\REVIEW_CL807_CODEX.md | 982296c73ce095921813b4bd51bb1cdff177d4972aa3801dcdac3d4aaebad30a
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_CODEX_REVIEW.md | b6c2d12fc6b41cd291cf1d36ab685783041ace8493978a11b94d31963f2fbe69
C04 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r3.md | 87de1aa31bedeb613231e66e15be6cb08bdd330f2e7fac1f5bbec4df7f8d7011
C05 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 7744765d41ed1335a168edf5e33327e0950c8d3a5e1e23c8c6a38ccb004d9433
C06 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 54 | contains "return q < k * n"
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 38 | contains "return digest(canonical(self.key))"
C08 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 118 | contains "return sorted(index_rows, key=lambda row: row['window_id'].encode('utf-8'))"
C09 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C10 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 171 | contains "return (distance[..., :-1] > distance[..., 1:]).any(axis=-1)"
C11 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 62 | contains "P、T、U、K、伪真值。实测数据只需正式缓存"
C12 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 630 | contains "'passed': real_ok and con['passed']"
C13 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 395 | contains "stats = F.run_noise(CACHE, LEDGER[seed], out_dir, ad, seed, method, ai, B, windows=wids, log=log)"
C14 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "冻结代码前 P/T/U/K/R/V、构造轨迹及伪真值须通过"
C15 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 64 | contains "封存后签署代码冻结记录"
C16 | line | T5\cl168_cross_seed_s2_s3\cl168_cross.py | 46 | contains "K = 14"
C17 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 99 | contains "C.eq('draw gains alternate', g.tolist(), [3000.0, -1000.0, 3000.0, -1000.0])"
```
