# compute_u_v3: review note (2026-11-13)

中文摘要：
- **为什么要新工具：** 修订 v5 §5.3（用户 2026-11-10 批准）规定 U 只能由交接产生，须用单独复审的新版 U 工具，规则逐字不变；compute_u_v2 的结果只作参考。
- **做法：** 在实时账本上重算 amended_state，并要求与 11:01Z 的交接快照逐字节相同；只在 SELECT_L/SELECT_Q 时计算；两条 U run 必须是登记的 seed-1001 一对，且被接受的尝试都为 PASS。曲线经已复审的核验路径取得：qout1001 走 241 重跑读回的 reverify；qraw1001 在原站点单独进程里走 reverify 加 v5.4 认证接受（新辅助工具 u_original_curve_v1.py）。逐项核对哈希钉、身份、完整网格、与认证行一致，以及认证请求中的候选、head、seed 和学习率。U 规则逐字执行，规则原文在运行时与预注册比对。
- **复审前试跑结果：U_UNDETERMINED。** 两条 run 在每个候选 t_k 处都至少有一条最后四分之一段改进 ≥1%（19,200 处：qout1001 8.15%，qraw1001 6.33%）。按 DD5 D3，E 不能开始，只能由用户决定预注册修订。正式结果在本工具复审通过后重跑产生。
- **请复审判断：** 工具是否忠实实现修订 v5 §5.2–5.3 与登记规则；核验路径是否完整；有无漏洞。

## 1. Requirement
- Amendment v5 §5.2-5.3 (AMENDMENT_REQUEST.md:1240-1243, user-approved 2026-11-10): the handoff tool binds each run's accepted attempt; when a candidate is selected it gives the candidate's two seed-1001 runs' accepted attempts "and their prefix curve pins". "U 只由这一交接产生": a new U tool, separately reviewed, rule verbatim (U_RULE_VERBATIM), accepts only the handoff, computes only on a selection; compute_u_v2's result on the original readback is reference only.
- Registered rule: preregistration.json (0fa06289…) unresolved/training_updates_optimizer_scheduler_precision/decision/updates_U (line 403). A4 reuse: the selected candidate's seed-1001 raw and output_only runs are the A4 calibration runs (AMENDMENT_REQUEST.md:958-960).
- Handoff: amended_state_v1 (reviewed) output on the live policy, snapshot RERUN_V1_241/STATE_CHECKS/AMENDED_live_after_qout1003r1_20261113T1101Z.json (4b8cbdd9…): outcome SELECT_Q; u_runs raw_waypoint=qraw1001 (accepted attempt "original", class PASS), output_only_frozen_D=qout1001 (accepted a4_dr_qout1001, readback a4_dr_qout1001_r1, class PASS). It carries no file pins (amended_state_v1.py handoff()).

## 2. Design (compute_u_v3.py, u_original_curve_v1.py)
1. Pins: the reviewed modules used are pinned by SHA-256 (amended_state_v1, classify_attempt_v1 at both sites, original_certification_v1 at both sites, a4_action_common_v24) and the new original-site helper (HELPER_SHA256).
2. The registered U text is read from the current preregistration at run time (strict JSON) and must equal U_RULE_VERBATIM.
3. The handoff is regenerated with amended_state_v1.decide on the live policy and serialized exactly as amended_state_v1.main writes; it must equal the given snapshot byte for byte (a stale or edited snapshot is refused; tested: the 08:15Z state file is refused).
4. Outcome SELECT_L/SELECT_Q only; handoff.candidate equals it; u_runs equal the registered pair <c>raw1001/<c>out1001; both accepted attempts PASS.
5. Curves (the §5.2 pins, resolved by the tool through reviewed paths):
   - rerun attempt: classify_attempt_v1.reverify(live policy, readback) (re-runs the runner's acceptor on stdout.bin; RETURNED/ must equal the verified artifact set); verified outcome COMPLETE; readback target entry == the accepted entry;
   - original attempt: u_original_curve_v1.py run as a subprocess in the original-site folder (the classifier there is byte-identical and requires its own process), which runs reverify and, because the original outcome is UNRESOLVED, original_certification_v1.certified_acceptance (raises unless every v5.4 condition holds); it exports the verified row, the curve bytes (base64, SHA-checked), the request training fields and the original selection.
6. Per run (compute_u_v2.load_curve conditions, plus request binding): row COMPLETE, no evidence failure, gate pass; curve SHA == the row's pin for training/prefix/prefix_curve.json; schema skillformer_calibration_prefix_v1, status CALIBRATION_PREFIX_ONLY; identity head, seed 1001, updates 19,200, interval 960; validations exactly the 960-step grid to 19,200, finite non-negative; validations == the row's; authenticated request training.diagnostic_variant == candidate, head, seed 1001, learning_rate == identity learning_rate.
7. Rule: evaluate() is compute_u_v2.evaluate verbatim; statuses COMPUTED_PENDING_STAGE2_BUDGET / PENDING_RULING_ON_UNDEFINED_RATIO / U_UNDETERMINED as in v2; final_U null (user's stage-2 budget decision).
8. Output: schema skillformer_u_rule_application_v3, canonical JSON with no clock values (reproducible), recording sources (sites, readback entries and SHAs, certification record SHA), the original 6 h screening selection as reference only (§5.1), disclosures (cross-site pair; eligible_for_u=false default vs the registered A4 reuse; pins resolved by the tool), and tool SHAs.

## 3. Adversarial case table (self-check)
| # | Case | Expected | How |
|---|---|---|---|
| 1 | snapshot stale or edited | refuse | byte compare with regenerated handoff (tested on the 08:15Z state: REFUSED) |
| 2 | outcome NEXT_ATTEMPT/STOP/REPORT_USER | refuse, no U | SELECTIONS lookup |
| 3 | u_runs not the seed-1001 pair, or other candidate's runs | refuse | exact dict equality |
| 4 | accepted attempt class not PASS | refuse | check_handoff |
| 5 | a reviewed module or the helper edited | refuse | SHA pins before any import/run |
| 6 | registered U text changed or tool text drifted | refuse | run-time comparison with preregistration |
| 7 | curve bytes differ from the readback pin | refuse | SHA == evidence_sha256 pin |
| 8 | wrong head/seed/updates/interval in curve | refuse | identity check |
| 9 | incomplete or reordered 960 grid; non-finite/negative ADE | refuse | grid and finite_nonneg checks |
| 10 | curve validations differ from verified row | refuse | equality |
| 11 | run trained as another candidate/head/seed/rate | refuse | authenticated request check |
| 12 | rerun readback for another launch | refuse | target entry == accepted entry |
| 13 | rerun readback not COMPLETE | refuse | outcome check |
| 14 | original readback not certifiable | refuse | certified_acceptance raises in helper; helper exit != 0 |
| 15 | helper output tampered between write and read | refuse | export schema/run/helper SHA; curve SHA re-check |
| 16 | duplicate JSON keys or NaN in snapshot, prereg, curve, export | refuse | strict_json |
| 17 | zero denominator | UNDEFINED, user ruling | as v2 |
| 18 | output file exists | refuse | exclusive create |

## 4. Pre-review dry run (not the U source)
U_V3_PREREVIEW_DRYRUN_1.json (b580466d…), 2026-11-13T12:42Z, tool d7024fc6…, helper 3816ff94…: status **U_UNDETERMINED**, selected Q, qualifying t_k none, undefined none.

| t_k | from | qout1001 improvement | qraw1001 improvement | result |
|---|---|---|---|---|
| 3,840 | 2,880 | +15.91 % | +26.35 % | does not qualify |
| 7,680 | 5,760 | +13.86 % | +10.85 % | does not qualify |
| 11,520 | 8,640 | +10.73 % | +14.16 % | does not qualify |
| 15,360 | 11,520 | +10.91 % | −3.25 % (disclosed) | does not qualify |
| 19,200 | 14,400 | +8.15 % | +6.33 % | does not qualify |

Curves: qraw1001 c28ec27a… (243 original, certified completion; identity lr 3e-4, q full), qout1001 d54436ab… (241 rerun). The original 6 h screening selected no candidate (B, L, Q all not passed) — reference only.
Consequence under DD5 D3 (DELEGATED_DECISIONS_V5.md:63-67): U_UNDETERMINED means batch E cannot start; moving forward needs a preregistration amendment decided by the user; no gate ruling substitutes. This review concerns the tool only; the amendment is a separate user matter.
