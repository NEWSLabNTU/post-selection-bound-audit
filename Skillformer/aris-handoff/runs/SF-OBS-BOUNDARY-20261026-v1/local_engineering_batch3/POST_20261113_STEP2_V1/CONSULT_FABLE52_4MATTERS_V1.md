<!-- Consultation requested by the user 2026-11-13T12:36:53Z ("调用子智能体利用fable5.2模型来问一下看看它的意见，我先不急着敲定"). Sub-agent model: Claude Fable 5.2 (Agent tool model 'fable'); same-family (Anthropic) to the author Claude Opus 5.5; consultation only, not a review or an approval. Read-only; no server action. Verbatim final report below. -->

# Independent consultation (Fable 5.2, read-only) — four step-2 matters

Scope note: I read the contract, the preregistration blocks cited below, AMENDMENT_REQUEST.md 825-1054 and 1300-1390, DD5 in full, DD2 60-120, design v5 40-110, draft v6 60-130, the earlier fable response in full, ENGINEERING_DECISIONS_V1.md, lock_q_grid_v1.py, and WORK_LOG_241_V1.md 100-125 and 408-430. I ran nothing on any server and changed no file. Not verified by me: the L/Q diagnostic run records themselves (I rely on your brief), whether the contract ID or hash is pinned in code inventories, and the planned failure_kind_v1 module (it does not exist yet; I read its design text in P1_FIX_DESIGN_WORKFLOW_V1.json).

Paths are relative to `D:\Codex\Skillformer\aris-handoff\` unless absolute. "DD5" = `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261109_STEP2_PREP_V1\DELEGATED_DECISIONS_V5.md`; the other step-2 files are in the same batch3 folder tree.

---

## Matter 1 — Joint identity under Q

**(a) Facts**
- The frozen core is listed as: research question, estimand, three q, three heads, four data roles, six actions, native projection, primary metric, required evidence, falsification rules, claim boundary (idea-stage/docs/research_contract.md:13). Changes to it need an explicit user decision saved as a new contract version (research_contract.md:17).
- The head table defines `joint_original` by its objective (latent MSE + λ_traj × trajectory SmoothL1) with status "原项目复核" (research_contract.md:110). The same section requires all three heads to share the scene backbone (research_contract.md:106).
- The preregistration lists `joint_original` in `locked_core.heads` (config/preregistration.json:13), registers its single LR 3e-4 (preregistration.json:358-360), λ=2.0 and use_z_norm=false (preregistration.json:441-447), and gives as basis "joint_original is a replication arm" (preregistration.json:376).
- The C1 delta uses only output_only and raw (preregistration.json:551). Joint has no role in the confirmatory test.
- The amendment log already says choosing Q is an architecture deviation that must be disclosed (AMENDMENT_REQUEST.md:890), that the formal training definition is revised through a new preregistration write approved by the user (AMENDMENT_REQUEST.md:922), and that the joint identity change is outside the delegation (AMENDMENT_REQUEST.md:1030; DD5:55, DD5:183).
- Draft v6 proposes the label "共同稳定化实现下的 joint-loss 参照臂" (STEP2_AMENDMENT_DRAFT_V6.md:91). The earlier fable response proposed "原版联合损失在修订 encoder 上的复现" and noted joint had never been run (CONSULT_FABLE_ATTEMPT1/RESPONSE_TEXT.md:34, :44).
- Entry v2 will refuse Q joint rows without a pinned user decision (POST_20261113_STEP2_V1/ENGINEERING_DECISIONS_V1.md:29).

**(b) Recommendation**
- Approve: joint under Q = 3e-4 + qk_rms, same objective, λ and use_z_norm.
- Keep the machine identifier `joint_original` unchanged everywhere. Add a reporting label that never uses "replication/复现/复核" unqualified. My wording: "joint-loss reference arm (original objective, common QK-RMS-stabilized encoder)" / "原目标联合损失参照臂（共同稳定化编码器）". Draft v6's label is equivalent and fine.
- Route: preregistration amendment plus a verbatim explicit user decision, not a new contract version. In the same write, rewrite the basis sentence at preregistration.json:376 and add a recorded source-conflict note (research_contract.md:11) saying that the status cell at :110 now holds only in the qualified sense.

**(c) Reasoning (my judgment)**
- The core elements of the head are its place in the set of three and its objective. Both are unchanged.
- The contract itself demands a shared backbone (:106). Once Q is adopted for the main arms, giving joint the original encoder would break :106. So Q-on-joint is the contract-consistent reading; only the descriptive status "原项目复核" is weakened.
- Q itself, the larger change, is already being entered through the preregistration route with the contract declared unchanged (AMENDMENT_REQUEST.md:914, :922). Treating its direct consequence for joint as a contract-level change would be inconsistent.
- A new contract ID would ripple through run paths and pinned inventories at high cost for no scientific gain. I did not verify the pins.

**(d) Risks and disclosure**
- A strict reader may count the status cell as frozen core. If the user wants zero ambiguity, the alternative is a v1.1 that qualifies only that cell. This is the user's call; I rate it optional.
- Claims: the study can no longer say it replicates the original project's training or result. It can say only that the original joint objective was trained on the commonly stabilized encoder.
- The paper also cannot say the original joint recipe diverges. The 6/6 divergence evidence is for raw and output_only; joint on the unmodified encoder was never run. Disclose this as a limitation; do not fill it silently.
- Disclose: the exact QK definition, that it applies to all heads and q, the results seen at decision time (B/L/Q diagnostics, V0 only, no B), and the label change with its date.
- Joint is a required job (research_contract.md:106; DD5:144), so a joint numeric failure in the formal grid blocks `limited_support` although joint has no inferential role. Under Q, batch E covers joint with seed 1001 only, 3 runs (DELEGATED_DECISIONS_V2.md:78); the L route had 5, including full × 3 seeds (DELEGATED_DECISIONS_V2.md:73). The user may want Q parity: 2 more full-q joint runs, about 4 h. This is a proposal, not something to add automatically.

**(e) Confidence**: medium-high on approve and label; medium on "no new contract version". I would change my mind if the user or a cross-family reviewer reads :110's status column as core, or if joint under Q fails in E.

---

## Matter 2 — Narrowed OOM evidence definition

**(a) Facts**
- Registered text: "1, infrastructure failures only (OOM, disconnect), never because of results" (preregistration.json:655). The block's status is PLANNED_PENDING_USER_AUTHORIZATION (preregistration.json:648).
- DD5 retries once only an evidenced infrastructure failure; an OTHER failure without OOM/disconnect evidence stops and reports for the user (DD5:96-97). Such outcomes never switch the Q grid (lock_q_grid_v1.py:12).
- Proposed definition: only `torch.OutOfMemoryError` with the anchored prefix "CUDA out of memory", or `MemoryError`. The design text says RuntimeError "CUDA error: out of memory", CUBLAS_STATUS_ALLOC_FAILED and an OOM-killer SIGKILL go to stop-and-report (P1_FIX_DESIGN_WORKFLOW_V1.json, failure_kind section; ENGINEERING_DECISIONS_V1.md:35).
- OOM before the output directory exists is treated as missing evidence, stop and report (ENGINEERING_DECISIONS_V1.md:26).
- Our runs set a per-process cap with `torch.cuda.set_per_process_memory_fraction` (POST_20261110_FORMAL_CHAIN_V1/formal_training_run_v16.py:282).
- From step 2 on, admission depends only on free memory ≥ cap + 2,048 MiB, and other users' new processes never stop us (AMENDMENT_REQUEST.md:1381-1382).

**(b) Recommendation**
It is a faithful and conservative implementation for automatic retry, but as written it is incomplete. Keep it as tier A and add a pre-specified tier B before the E plan is approved.
- **Tier A (automatic, one retry):** exactly the proposed definition.
- **Tier B (memory-like, user-ruled):** an enumerated list — RuntimeError beginning "CUDA error: out of memory", cuBLAS/cuDNN ALLOC_FAILED, kernel OOM-kill with evidence, OOM before the output directory exists. Stop and report. The user may rule it "registered OOM", in which case it consumes the same single retry.
- Tier B rulings use only pre-listed evidence: exception type and message, exit status, and a GPU memory snapshot. They never use the run's V0 curve, head or LR.
- A tier-B event is never a stability failure and never triggers Q-b.
- Record the full OOM message and a per-process memory snapshot at failure.
- State the operational definition in the preregistration write and have the user confirm it.

**(c) Reasoning (my judgment)**
- The registered text is a limit, not a duty to retry, so retrying less is not a violation.
- But not retrying a genuine infrastructure failure in the formal grid turns it into a failed required job, which maps to `indeterminate` and blocks `limited_support` (preregistration.json:555; DD5:147). So the definition can change the study outcome. It needs disclosure and user confirmation; it is not a pure engineering detail.
- The excluded forms are the best evidence of external pressure. The per-process cap binds only PyTorch's allocator. A cuBLAS/cuDNN or raw CUDA allocation failure therefore means the physical GPU was full, which is the shared-GPU case the rule was written for.
- The included form also fires when we hit our own cap. That is a configuration problem, deterministic, and a retry will fail again. It is harmless (one wasted retry, then stop) but should be distinguishable in the record.
- With relaxed coexistence and a 2 GiB margin, tier-B events are plausible over a multi-day grid. Without tier B pre-specified, each becomes an ad hoc decision made after seeing a run.

**(d) Risks and disclosure**
- Disclose the two tiers and every invocation: which run, which evidence, who ruled.
- Check whether a cap hit differs by head. If output_only systematically needs more memory, treat it as a cap problem, not a retry matter.

**(e) Confidence**: high that the narrow definition alone is acceptable but incomplete; medium on the exact tier-B list. Real captured error strings from 241 would refine it.

---

## Matter 3 — Parallelism

**(a) Facts**
- MAX_PARALLEL_RUNS=1 (config/execution_policy.json:1780). The stage-1 envelope has max_parallel_jobs=1 and per_job_wall_hours 4, planned and resource-only (preregistration.json:653-654, :665).
- The user's earlier "up to 3" was only for the diagnostic batch (AMENDMENT_REQUEST.md:953).
- DD5 allows E at up to 2 unconditionally and formal at 2 only after E-det releases (DD5:172). E-det is 2 admitted together plus 1 solo, 960 updates each; release needs bitwise identity, pair throughput ≥ 1.2× solo, and ≥ 90% overlap; the measurement is made once (DD5:108-124; FORMAL_GRID_CHAIN_DESIGN_V5.md:64-79).
- Under Q, E-det is lock-gated: it runs at the locked grid top on (ego_only, raw, seed 1001), so only after Q stage 1 (ENGINEERING_DECISIONS_V1.md:31).
- Throughput evidence: a pair on GPU0 with role data on evo ran about 199 s per 96 updates plus one validation for each run, about 0.96 updates/s combined, at GPU utilisation 92% and load 18-41 (POST_20261110_SITE241_V1/WORK_LOG_241_V1.md:110-116). A single run later did about 10,500 updates/h, about 2.9/s, with only CL129 on GPU0 (WORK_LOG_241_V1.md:423).
- At that time 22.3 GB was free with CL129 at 10,258 MiB (WORK_LOG_241_V1.md:412, :420). Two of our runs used about 14.4 GB (WORK_LOG_241_V1.md:116).
- A run truncated by its time limit earlier cost a full amendment cycle (AMENDMENT_REQUEST.md:1056).

**(b) Recommendation**
- Authorize 2-parallel only for the E-det pair.
- Keep batch E serial, including Q stage 1.
- Allow 2 lanes later (E stage 2 at the earliest, and the formal grid) only if E-det releases them. The user states this explicitly, and the envelope is updated in the preregistration write.
- Place E-det between the Q lock and E stage 2, so its result can serve stage 2.

**(c) Reasoning (my judgment)**
- The only pair evidence shows about one third of single-run combined throughput. It is confounded, but the prior is that co-running on GPU0 gives no gain and possibly a large loss.
- DD5's unconditional "E up to 2" would apply before any E-det evidence exists, since E-det comes after stage 1. A pair that is 3× slower per run risks time-limit truncations, the most expensive failure type so far. Serial stage 1 costs about 11 h at H-length runs.
- This is stricter than DD5, so it fits "conservative option only".
- Relaxed coexistence removes stop/re-review costs but makes throughput less predictable. Per-run limits for any 2-lane batch must be computed from the pair-measured rate with margin.
- Memory is sufficient today (about 8 GB spare with two runs plus CL129). Later arrivals by others are no longer blocked, which ties back to matter 2.

**(d) Risks and disclosure**
- **Determinism:** bitwise identity is not needed for the confirmatory claim. If E-det fails it, register "seed-level reproducible" as already planned. E-det tests raw+raw; formal pairs are raw+output_only. Disclose that.
- **E-det's single-shot ratio can be inflated** if other users' load is present during the solo run and absent during the pair. That would wrongly release 2 lanes. Suggested conservative-only parameter: if the set of non-ours GPU processes differs between the two windows, release 1 or repeat under a new identity. The report already records occupancy snapshots (FORMAL_GRID_CHAIN_DESIGN_V5.md:78).
- **Transfer:** E-det runs on ego_only, the lightest q. Its ratio may not transfer to full/ego_map, which read maps. Disclose; consider checking the first 2-lane full-q batch against its expected rate before relying on it.
- **Observation only:** GPU1 was idle at WORK_LOG_241_V1.md:412, and a second lane there is far more likely to pay off than co-running on GPU0. It is excluded by the standing "GPU0 only" rule (AMENDMENT_REQUEST.md:1388), which is the user's to change, not mine.

**(e) Confidence**: high on "serial E, pair only for E-det"; medium on formal 2-lane ever being released. A clean E-det ratio ≥ 1.2 at stable load would change my view on later lanes.

---

## Matter 4 — Protection for the Q-b switch

**(a) Facts**
- Current rule: any single accepted stability failure among the six stage-1 runs moves both heads to Q-b, and the other runs need not be awaited (DD5:99-103; lock_q_grid_v1.py:31-33).
- The L branch had a protection: if output_only is stable and clearly better on V0 at a deleted high LR, that LR may not be deleted to rescue raw; "L 不足以支撑本研究，需要用户另行决定" (AMENDMENT_REQUEST.md:889). So the L protection was itself stop-and-user-decides.
- Sensitivity rules 2a/2b run over the output_only learning rates, each paired with the V0-selected raw run (preregistration.json:365-367).
- Falsification condition 2 concerns reasonable preregistered output-only tuning (research_contract.md:137). The contract speaks of registering each arm's grid (research_contract.md:114) and forbids rerunning only the favourable arm (research_contract.md:17). Draft v6 currently says both main arms use the same grid (STEP2_AMENDMENT_DRAFT_V6.md:76).
- Any failed formal run blocks `limited_support` (DD5:144-147).
- Stage 1 has not run.

**(b) Recommendation**
Add a D2-type protection now, as stop-and-report, not automatic per-head grids. Exact form:
1. Q-a: all six accepted and passing (unchanged).
2. Automatic Q-b only when accepted stability failures exist on both heads.
3. Failures on exactly one head while the other head's three runs are all ACCEPTED_PASS: return STOP_REPORT (head disagreement). No stage-2 batch can be approved until a user decision is recorded.
4. The lock must wait until all six runs are resolved, or until failures exist on both heads. This replaces "the other runs need not be waited for".
5. Pre-list the user's options and the evidence shown: (i) common Q-b with disclosure, (ii) per-head grids — failing head Q-b, passing head Q-a, same trial count. Evidence shown: per-run pass/fail class, failure update, and V0 summaries only. The decision record states that no B data exists and that the choice was not made by expected effect direction.

**(c) Reasoning (my judgment)**
- The bias risk is real in both directions. Removing 1e-3 from output_only when it is stable and best there handicaps output_only, inflates Δ_ego_only toward the predicted sign, and deletes a 2a test point. Removing it from raw when raw is best there helps the predicted Δ_full < 0. Either way a common cut can favour half of the predicted pattern, so the protection must be symmetric in heads.
- Automatic per-head grids are not justified by n=3. If both heads truly fail at rate 0.3 per run, exactly one head comes out clean about 45% of the time (my calculation: 2 × 0.7³ × (1 − 0.7³)). A 3/3 pass is weak evidence of stability (compare the 63% bound at AMENDMENT_REQUEST.md:862). Keeping a truly unstable 1e-3 for one head would probably produce formal failures and forfeit `limited_support`. Hence a human decision with the evidence in view.
- Stop-and-report mirrors the L protection, costs one extra branch in lock_q_grid_v2, and is stricter than the current automatic switch.
- It is a legitimate pre-specification: stage 1 has not run, no confirmatory training has started, and no B has been read. Record it with a timestamp before the stage-1 launch, list what has been seen (B/L/Q diagnostics), send it through review, and have the user approve it, since it alters a five-round-reviewed delegated rule.
- Per-head grids, if ever chosen, are compatible with the contract's "各臂网格" and with 2a/2b as registered. They need an explicit change of draft v6:76 and a mixed stage-2 roster.

**(d) Risks and disclosure**
- The user decides after seeing V0-only stage-1 results. Disclose that. It is the same exposure the L protection accepted.
- Stage 1 tests only q=full. Disagreement at ego_only/ego_map remains possible in stage 2, where rule 7 (stop and report) already applies.
- Whichever option is taken, publish the stage-1 table and the deleted LR with its per-head evidence.

**(e) Confidence**: high that a protection is warranted and that adding it now is legitimate; medium-high on stop-and-report over automatic per-head grids. Evidence that failure rates really differ by head would move me toward per-head grids.

---

## Cross-cutting concerns

1. **1e-4 has no evidence under Q.** L, which is 1e-4 without QK, failed (lraw1003 non-finite at update 6,978, per your brief). So "lower LR is safe" is not established for this model. The Q-a stage-2 roster is all 1e-3 plus joint at 3e-4 (DELEGATED_DECISIONS_V2.md:78), and Q-b's low-end checks are at 3e-5 (DELEGATED_DECISIONS_V2.md:79). No Q run at 1e-4 exists before the formal grid, where any failure blocks `limited_support`. The earlier fable advice accepted this gap (CONSULT_FABLE_ATTEMPT1/RESPONSE_TEXT.md:41); given L's failure I disagree. Proposal for the user: add Q coverage at 1e-4 (full × both heads, ideally 3 seeds) to E.
2. **Required-job coupling.** One numeric failure in any of 72 runs, including joint and ego_map which carry no claim weight, blocks `limited_support`. With 0/3-type screening evidence the chance of at least one formal failure is not small. This is registered and I am not proposing to change it, but the user should hold that expectation and the wording rule ("passed the predefined engineering screen") should be kept strictly.
3. **U is not computed yet.** If U < 19,200, the Q evidence at 3e-4 was gathered on a different schedule shape. E at U length is the only bridge, so do not trim E.
4. **Draft v6 is stale.** Sync joint label, the two-tier OOM definition, the parallelism envelope and the Q-b protection into one timestamped pre-run write package before stage 1 where they affect stage 1, and before the formal grid for the rest.

---

## 中文摘要

1. **joint 身份：** 建议批准（3e-4 加 qk_rms，目标、λ、use_z_norm 不变）。机器标识 `joint_original` 不改；报告标签用"原目标联合损失参照臂（共同稳定化编码器）"，不再单独称"复现/复核"。我的判断是走预注册修订加用户明确决定即可，不必出新合同版本：合同第 106 行要求三个 head 共享骨干，Q 用于 joint 正是合同一致的读法，被削弱的只是第 110 行的"原项目复核"说明，按第 11 行记一条来源冲突说明。若用户要零歧义，可另出只改这一格的 v1.1。须披露：不能再称复现原项目；原版 encoder 上的 joint 从未跑过，不能说原 joint 配方发散。另提示：Q 路线 E 中 joint 只有 seed 1001 三条，而 joint 是必需作业，可考虑补 full 的两个种子。
2. **OOM 定义：** 窄定义作为"自动重试"的口径是忠实且保守的，但不完整。不重试真正的基础设施失败会变成"必需作业失败"，推向 indeterminate，所以要披露并由用户确认。被排除的几类（CUDA error: out of memory、cuBLAS/cuDNN 分配失败、OOM-killer）恰恰是共卡外部挤占的最好证据。建议两层：A 层自动重试一次；B 层列明清单、停下报告，用户只凭预先列出的证据（不看 V0、head、LR）裁定是否算登记的 OOM，算则消耗同一次重试；B 层永不算稳定性失败，也不触发 Q-b。
3. **并行：** 只为 E-det 那一对授权 2 条并行；批次 E（含 Q 第一段）保持串行；E 第二段和正式网格只有在 E-det 放行后才用 2 条。把 E-det 放在锁网格之后、第二段之前。依据：唯一一次并行实测合计约 0.96 步/秒，单条约 2.9 步/秒（有混杂，但先验是并行不划算），而时限截断的代价很高。放宽共存后吞吐更不可预测，E-det 单次比值可能被他人负载抬高；建议两个窗口内他人 GPU 进程集合不同时只放行 1 条。
4. **Q-b 保护：** 建议现在加，形式为"停下报告"而不是自动分 head 网格：两个 head 都有失败才自动 Q-b；只有一个 head 失败、另一个 3/3 通过时停下，由用户在预先列好的选项（共同 Q-b，或分 head 网格）中决定；锁定前要等 6 条都有结论。理由：共同删 1e-3 在两个方向上都可能偏向预测模式的一半；但 3 个种子下"恰好一个 head 干净"即使两臂失败率相同（0.3）也有约 45% 概率，不足以自动保留 1e-3。第一段尚未运行，现在写入并经复审和用户批准，属于合法的事先规定。
5. **横向问题：** Q 下的 1e-4 没有任何证据（L 即 1e-4 也失败过），Q-a 的 E 清单里没有 1e-4，建议向用户提出补 1e-4 覆盖；72 条中任何一条数值失败都会挡住 limited_support，应有相应预期；U 未定，E 不应缩减；草案 v6 需同步。
