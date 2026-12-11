# Package 2b implementation: self-check v2, after code review round 1 (2026-11-15)

中文摘要：
- 代码复审第 1 轮（CODEX_REVIEW_ATTEMPT21）为 BLOCK，1 项阻断，核实成立。E-det 的单跑批次和成对批次各有自己的任务目录和代码包，所以生成的请求里 q_lock 路径和 model_sources 路径不同，虽然文件字节完全一样。确定性报告把这种不同当成配置不同，判"证据无效"，三元组于是"不完整"，第二段的 Q2 被阻断。
- 修法在 edet_report_v3（生成脚本改出）：这两个字段改为按内容（文件名加 SHA）比较，前提是先核实每个路径恰好在它自己批次规定的位置；出处记录里的 model_sources 必须与本条请求的完全一致；其余字段照旧逐项完全比较。
- 新的回归套件 p2bedet：用真实的生成器在不同批次名下生成单跑和成对批次，在生成的请求字节上构造合成的已验收证据，报告、三元组状态和 Q2 准备都不打补丁。
  - 结果一致：放行 2 条，可以两条并行；
  - 吞吐不够：放行 1 条，两条被拒、一条可以；
  - 改模型内容、改锁、改训练配置、模型路径放错位置：都被配置检查拒绝。
- 推广：负面用例要断言拒绝的原因，不能只看"被拒"。修测试时我发现自己的负面用例一度因为夹具错误、在更早的检查就被拒了。现在 p2bedet、p2bprep、life2b 的拒绝都核对原因文字。
- 修改前的字节存档在 P2B_PRE_EDIT_R1/。最终字节上 5 个 2b 套件全部通过（t241p2b11）。

## 1. Finding B1, verified and fixed
**Verified.** prepare_step2_v2 gives each batch its own task root and bundle:
- q_lock.path = <task root>/q_lock.json;
- model_sources are rebased into <entry>_bundle.

edet_report_v2/v3 compared whole requests minus {attempt_id, e_run_id, output_dir}, and provenance model_sources exactly. So the solo and pair requests could never compare equal. The reviewer reproduced this with the extracted comparison.

**Fix** (P2B_BUILD_PARTS/derive_edet_report_v3.py; edet_report_v3.py re-derived, 890421a5...):
- `_batch_roles` records each run's place: task root = the folder of the run's pinned request path in its batch spec; module_root = the batch spec's module_root.
- `_located` normalizes a request for comparison. It keeps every field except the per-run keys. model_sources and q_lock are reduced to {file, sha256}, and only after checking:
  - each model source path == module_root + "/" + its file name;
  - the lock path == task root + "/q_lock.json".
  A path anywhere else is refused.
- Provenance: when requests carry model_sources, each provenance's model_sources must equal its own request's exactly (the producer copies them). Their cross-run equality then follows from the content comparison of the requests. Every other PROVENANCE_SAME key and the input controls are compared exactly as before.
- Unchanged: release rule (a)-(c), timing, bitwise comparison, evidence acceptance.

**Not loosened:**
- the lock bytes and model bytes are still compared (SHA);
- codec, data artifacts, plan, limits and the whole training block are compared exactly;
- the relocation check binds each path to its own batch's layout.

## 2. Regression (suite p2bedet, P2B/test_p2b_edet_v1.py)
- **Fixture.** test_p2b_prepare_v1's plan, ledger and registered Q-b lock; Q1c and E-det rows settled in the ledger.
- **Generation.** The pair batch (Edet_Qb, max_parallel 2) and the solo batch (max_parallel 1) come from prepare_step2_v2 under distinct entries.
- **Evidence.** Synthetic accepted evidence (test_artifacts8_v1.Run, as edet2) on the generated request bytes and specs: provenance training_request, codec_asset and model_sources come from the request, as the producer writes them.
- **No patch** anywhere in determinism_report, triple_state or prepare's Q2 path.

| case | result |
|---|---|
| matching evidence | report bitwise, release 2; triple COMPLETE_VALID; Q2b generated at two lanes |
| pair throughput below 1.2 x single | COMPLETE_VALID release 1; Q2b at two lanes refused, at one lane generated |
| solo model source SHA changed | not_established ("the requests differ outside the per-run keys"); Q2b refused at one lane |
| solo Q lock SHA changed | same |
| solo training configuration changed (shared_resource_timing) | same |
| solo model source moved outside its module_root (same SHA) | not_established ("... is not in its batch's module_root"); Q2b refused |

## 3. Generalization
- **Refusal reasons are asserted.** During the fix, the first p2bedet run had a fixture error (provenance codec_asset): every negative case "passed" because evidence acceptance refused earlier. Negatives now assert the expected reason:
  - p2bedet: the configuration check;
  - p2bprep: "no Q lock is registered", "not on the locked path", "needs its closeout or a pinned proceed record", "E-det is PENDING";
  - life2b: "not launchable", "launchable|requeue-eligible".
- **The other patched positive test.** p2bprep test_6, which patches the report, remains as a declared patch for the prepare path. The unpatched path is now covered by p2bedet.
- **Other cross-batch comparisons.** I searched for any other comparison across batches. E-det is the only place where requests of different batches are compared, so the fix is complete.

## 4. Records
- t241p2b7: p2bedet first run (fixture error found); the other four suites passed.
- t241p2b8, t241p2b9: diagnosis and fixture fix.
- t241p2b10: all five suites passed.
- t241p2b11: final bytes after the tightened assertions, all five suites passed (p2bedet 3, p2bunit 8, p2bledger 3, p2bprep 4, life2b 4).
- Each run followed a fresh read-only probe and INSPECTION.json (s241p_p2b7 to p2b11).
- 2a regression t241p2b5 (all 2a suites) stands; no 2a byte changed (sha256sum -c, 13 OK).
- PRE-EDIT bytes: P2B_PRE_EDIT_R1/ (derive_edet_report_v3.py, edet_report_v3.py, test_p2b_prepare_v1.py, test_p2b_lifecycle_v1.py).
- Non-blocking items 1-5 of round 1 need no change: C10 remains a declared follow-up (stage v21 with its own review).
