# compute_u_v4: review note, v2 (2026-11-14; resubmission after CODEX_REVIEW_ATTEMPT10)

中文摘要：
- v2 回应第 1 轮复审 CODEX_REVIEW_ATTEMPT10（BLOCK，1 项阻断，见第 0 节）：任何最后一次尝试被接受（完成或失败）的行，在给出任何结论之前都先核验证据，稳定性停止不再只凭历史；缺失、不一致或无法核验的证据一律拒绝，不宣称不稳定。精确阈值 G == 0.01 现有独立测试。
- **为什么要新工具：** 修订 v6.1（用户 2026-11-13 决定，方法复审 PASS）把 U 的确定方法改为完整调度加倍检验，并规定由新版 U 工具（单独复审）计算；已批准的 u_approval_check_v2 只接受这个工具的 v4 输出契约。
- **做法：** H 端沿用已复审的 compute_u_v3 路径（交接重算并逐字节比对、重跑读回 reverify、原批次在原站点单独进程做 v5.4 认证接受），从种子 1001 推广到六条；2H 端只读 U 前校准批次的冻结尝试历史，类别由已批准的 eng_gates_v2.classify_calibration 给出，每个通过行的证据由 artifacts v8 重新核验，重算的门槛输入须与历史逐位相同；判定按第 4、5 条；输出严格是 v4 契约；第 8–10 条写入单独报告。
- **证据：** 241 测试 computeu4 5/5 通过（两种 U 路径都被已批准的 u_approval_check_v2 接受，判定与其重算一致，停止与拒绝按预期）；H 端在真实数据上的试跑（最终字节）六条全部通过，m(19,200) 见第 4 节。2H 端要等校准批次跑完才有真实数据，因此本工具在真实数据上算出 U 是批次之后的事。
- **请复审判断：** 是否忠实实现修订 v6.1 第 1–7 条；H 端核验路径是否完整；2H 端是否只信任重新核验过的证据；输出是否严格符合 v4 契约；有无漏洞。

## 0. Response to CODEX_REVIEW_ATTEMPT10
| item | change | evidence |
|---|---|---|
| Blocking 1: stability stops bypassed raw-evidence verification | calibration_arm now verifies every row whose last attempt is accepted (stage 2 COMPLETE_ACCEPTED or FAILED_ACCEPTED) BEFORE deciding any outcome (verify_row). Completed: request bound to the attempt, completion receipt for that request, observed checkpoint = the receipt's, artifacts v8 complete_run_evidence ACCEPTED, recomputed gate inputs bit-equal to the history's, so a PASS or a gate failure is the classifier's verdict on verified inputs. Failed: request bound, no receipt, artifacts v8 failed_run_evidence ACCEPTED (failure record, curve, log, provenance when returned, recorder files, observed checkpoint), verified failure projection bit-equal to the history's, so a NUMERIC stop rests on its verified record. Missing, inconsistent or unverifiable evidence refuses (no output, no instability asserted); a history that is itself an evidence problem refuses. Operational states (not started, transport, unknown, awaiting, incomplete evidence) carry no evidence and stay report or pending states; evidence supplied for them is refused. | t241u4b computeu4 5/5: history-only gate change to failure refused; NUMERIC history with successful raw evidence refused; NUMERIC history with missing evidence refused; genuine gate failure (rescaled steps) and genuine NUMERIC failure (trainer-written record) give STOPPED_REPORT with verified COMPLETE / FAILED |
| Non-blocking 1: exact-threshold claim | new decide case m_H 100.0, m_2H 99.0: G == 0.01 exactly, U = 38,400 (asserted); the former case is renamed near_0.01 (its G is 0.009999999999999933, U = 19,200); the note no longer claims the old case tested equality | t241u4b decide table |
| Non-blocking 2-3 | no change needed | — |

## 1. Requirement
- Amendment v6.1 (AMENDMENT_REQUEST.md lines 1392-1435; verbatim excerpt AMENDMENT_V6_ENTRY_EXCERPT_V2.md, sha256 96ddd879...; user-decided 2026-11-13T13:51:50Z "Adopt, U_max 38,400"; Codex method review PASS, CODEX_REVIEW_ATTEMPT7). Tool section: "H 端沿用 compute_u_v3 的已复审核验路径读取六条被接受尝试；2H 端读取本校准批次的已接受证据；按第 4–6 条计算 m、g、G、门槛与 U；输出确定、可复现。"
- Contract: u_approval_check_v2 (aedd54ac..., approved in package 1, CODEX_REVIEW_ATTEMPT9 PASS) accepts only schema skillformer_u_rule_application_v4 with exactly {schema, status, selected_candidate, U, U_max, rule, per_seed, per_head_G, h_arm, calibration_arm, amendment_excerpt, tool}, recomputes g/G/status/U from per_seed, requires six pins in each arm, binds the excerpt bytes, and pins the tool's SHA (COMPUTE_U_V4_SHA256, a placeholder until this tool is frozen).

## 2. Design (compute_u_v4.py)
1. **Pins.**
   - compute_u_v3 (d7024fc6..., reviewed ATTEMPT5) and, through it, its own pins (amended_state_v1, classify_attempt_v1 at both sites, original_certification_v1 at both sites, a4_action_common_v24, the original-site helper).
   - The package-1 modules it imports: failure_kind_v1, e_roster_v1, e_attempt_schema_v1, eng_gates_v2, stabilization_artifacts_v8, at their approved SHAs.
   - The excerpt.
   - Each module must be imported from the package-1 folder.
2. **Rule source.** The excerpt is the rule source. The preregistration's updates_U text is the old rule, which v6.1 rewrites only in the step-2 preregistration write. It is therefore not compared, but the preregistration file's SHA is bound: every calibration provenance must name it.
3. **H arm (item 2).**
   - Regenerate the handoff: compute_u_v3.regenerate_handoff, with amended_state_v1 on the live policy, byte-compared to the snapshot. The outcome must be SELECT_Q and the handoff candidate Q.
   - The six runs qraw1001-1003 and qout1001-1003 must each have a PASS accepted attempt.
   - Per run, compute_u_v3's export: rerun_export (reverify), or original_export (the original-site helper in its own process, reverify plus the v5.4 certified acceptance).
   - load_h_curve applies compute_u_v3.load_curve's conditions with the run's own seed: row COMPLETE, no evidence failure, gate pass; curve SHA = the row's pin; schema and status; identity (head, seed, 19,200, 960); validations exactly the 960-step grid, equal to the row's.
   - Request binding: diagnostic_variant Q, head, seed, and learning_rate = identity rate = 3e-4.
4. **2H arm (items 3, 6, 7).** Inputs are given as a pinned bundle (skillformer_u_calibration_inputs_v1): plan, histories, rulings or null, and per row the request, the completion receipt and the returned evidence map (artifacts v8 RETURNED_PATHS).
   - Plan: strict canonical bytes; schema skillformer_ucal_plan_v1; candidate Q; binds the excerpt SHA; rows = e_roster_v1.check_calibration_rows (the six registered rows).
   - Classes: eng_gates_v2.classify_calibration(plan SHA, rows, histories, rulings), the approved item-7 classifier with item-6 gates (diagnostic_gates, horizon 38,400, alarm strictly after 7,680). Before any outcome is decided, every row whose last attempt is accepted is re-verified (v2, section 0); only then:
     - Any stop -> STOPPED_REPORT, no U; the classes are recorded per row.
     - Any pending row -> refused, no output.
     - Otherwise every row must be CAL_PASS.
   - Every row with an accepted last attempt (v2: passing and stopping rows alike): its history is validated against the identity derived from the plan row. Its last attempt's request bytes must hash to request_sha256, and the request must name this row (e_run_id), this plan, this attempt id and the row's training block (q, head, lr, seed, 38,400, qk_rms). A failed attempt is verified with failed_run_evidence and its projection compared instead (section 0).
     - The completion receipt must be ACCEPTED_BY_PARENT_SUPERVISOR for that request and attempt.
     - The returned provenance must be the one the receipt accepted.
     - artifacts v8 complete_run_evidence must ACCEPT the evidence with the receipt's checkpoint SHA and the current preregistration SHA.
     - The recomputed gate inputs must equal the attempt's gate_inputs (bitwise_equal).
     - m comes from the re-verified gate inputs.
5. **Metric (item 4):** the lowest of the 20 scheduled V0 ADE values (step 0 excluded), earliest on ties. The full grid is required (960 or 1,920 apart), and every value must be a finite, non-negative float.
6. **Decision (item 5).**
   - g = (m_H - m_2H) / m_H per head and seed; G = the median of the three seeds.
   - U = 19,200 iff both G < 0.01 strictly, else 38,400.
   - Any m_H = 0 -> STOPPED_REPORT.
   - decide() uses the same arithmetic and order as u_approval_check_v2.recompute (tested for equality).
7. **Output.**
   - The output has exactly the v4 contract keys, as canonical JSON with no clock values (deterministic, tested).
   - h_arm and calibration_arm hold six entries each: per run its pins, m, the update of m and its source, and for the 2H arm also the class and cause.
   - A separate report (skillformer_u_doubling_report_v1) binds the output's SHA and carries item 8 (argmin updates, output_only − raw differences at both lengths), the item-10 disclosures, the handoff source, the preregistration and the stop cause. It never enters the decision.
8. **Modes:**
   - `h-arm` (dry run of the H arm only; writes a report and computes no U);
   - `compute` (both arms; writes the output and the report).
   - Both write only new files.

## 3. Interfaces fixed for package 2
- C7 (calibration acceptance) must emit e_attempt_schema_v1 histories whose last attempt's attempt_id equals the request's attempt_id, with request_sha256 the request bytes' SHA and gate_inputs equal to artifacts v8 gate_projection of the accepted provenance.
- The bundle carries the readback's returned files for the accepted attempt.
- STOPPED_REPORT outputs leave per_seed and per_head_G empty; u_approval_check_v2 refuses STOPPED_REPORT before it reads them.

## 4. Evidence
- **241 test, revised bytes (t241u4b, suite computeu4): 5/5 OK** (SERVER_TESTS/t241u4b; output fetched). The cases below plus the section-0 regressions. (Round 1: t241u4a, 5/5 on the earlier bytes.)
  - decide() equals u_approval_check_v2.recompute (flat, raw slower, near 0.01, exactly 0.01 -> U_max, a negative g, m_H = 0 -> STOPPED_REPORT).
  - minimum(): earliest on ties; an incomplete grid, int values and negative values are refused.
  - End to end on six synthetic 38,400-update calibration runs (test_artifacts8_v1.Run, the producer that follows the real writers' byte contracts) and frozen histories, through the real classify_calibration and artifacts v8:
    - U = 19,200 and U = 38,400 outputs are accepted by u_approval_check_v2 with the same U;
    - the output bytes are deterministic;
    - the report binds the output SHA.
  - Stops (verified): a genuine gate failure and a genuine NUMERIC failure -> STOPPED_REPORT with the verified class (and the approval refuses it).
  - Refusals:
    - a pending row;
    - history gate inputs that differ from the re-verified evidence;
    - a request of another attempt;
    - a receipt for another request;
    - a provenance other than the receipt's;
    - a plan binding another excerpt;
    - another preregistration;
    - an observed checkpoint other than the receipt's;
    - a history-only gate change, a NUMERIC history with successful or missing raw evidence (section 0).
- **H arm on real data, revised bytes** (U_V4_H_ARM_DRYRUN_R2_20261114.json, 49b0b418...; tool 870acd65...): all six runs pass the reviewed paths, with the same values as the round-1 dry run (U_V4_H_ARM_DRYRUN_FINAL_20261114.json, tool 20fb518c...). m(19,200), with the update in brackets:
  - qraw1001 0.31474 (18,240), qraw1002 0.30186 (16,320), qraw1003 0.30615 (17,280);
  - qout1001 0.30235 (19,200), qout1002 0.28598 (18,240), qout1003 0.27355 (19,200).
  - An earlier dry run (U_V4_H_ARM_DRYRUN_20261114.json) gave the same values with the tool bytes from before a refactor that only extracted preregistration_source.
- The 2H arm has no real data until the calibration batch runs. The U on real data is computed after that batch, by this tool once frozen.

## 5. Adversarial cases
| # | case | expected | how |
|---|---|---|---|
| 1 | stale or edited handoff snapshot | refuse | compute_u_v3.regenerate_handoff byte compare |
| 2 | outcome other than SELECT_Q, or another candidate | refuse | h_arm |
| 3 | an H run missing from accepted_attempts or not PASS | refuse | h_arm |
| 4 | H curve with another seed, head, horizon, interval, an incomplete grid, a pin mismatch, or a request with another variant or rate | refuse | load_h_curve |
| 5 | calibration plan not the six registered rows, or binding another excerpt | refuse | check_calibration_rows; excerpt check (tested) |
| 6 | a stop in any row (NUMERIC, gates, user-ruling stop, other stop) | STOPPED_REPORT, no U, only on verified evidence | verify_row then classify_calibration (tested: genuine gate and NUMERIC failures) |
| 6a | a history claiming a stop the evidence does not support (gate change, NUMERIC with success or missing evidence) | refuse, no instability asserted | verify_row (tested) |
| 7 | a pending row (not run, retry, requeue, awaiting) | refuse, no output | tested |
| 8 | history says pass but evidence differs | refuse | bitwise gate compare (tested) |
| 9 | evidence of another attempt, receipt or provenance | refuse | request/receipt/provenance binding (tested) |
| 10 | calibration run under another preregistration | refuse | complete_run_evidence (tested) |
| 11 | m(19,200) = 0 | STOPPED_REPORT | decide (tested) |
| 12 | G exactly 0.01, negative g | U_max at G = 0.01 (not strictly below); negative g counted | decide (tested: 100.0 / 99.0 gives G == 0.01, U = 38,400) |
| 13 | ties in the minimum | earliest update | minimum (tested) |
| 14 | output key drift from the contract | impossible: the key set is fixed and accepted by u_approval_check_v2 | tested end to end |
| 15 | report values leaking into the decision | not possible: report_only is computed after the decision and only written to the report | code; tested that the output has no report_only |

## 6. After review
On PASS:
1. Freeze compute_u_v4 at its reviewed SHA.
2. Put that SHA into u_approval_check_v2's COMPUTE_U_V4_SHA256, which re-freezes u_approval_check_v2 and stage v19's REVIEWED pin.
3. Fold in the package-1 carry-forward wording (P1_CARRY_FORWARD_V1.md).
4. Rerun the affected suites on 241.
5. Send that small re-freeze for its own review.
