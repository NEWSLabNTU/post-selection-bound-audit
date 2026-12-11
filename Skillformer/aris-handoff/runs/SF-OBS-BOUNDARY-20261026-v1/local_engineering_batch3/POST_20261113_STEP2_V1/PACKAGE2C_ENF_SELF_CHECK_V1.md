# Package 2c (E-nf) design: self-check v1 (2026-11-14)

中文摘要：送设计复审之前，我用对抗用例逐条检查 PACKAGE2C_ENF_DESIGN_V1.md。查出 2 处问题，已改进设计正文：
- 回执上限写错：远程的单条回执上限是 64 KiB，不是 1 MiB；报告估计约 12 KB，放得下。
- stage v21 的 run_scope 要有 E-nf 分支：v20 的写法会去读训练块，还要求有 codec-1。

其余用例都由现有规则覆盖。

## 1. Claims checked against code
| claim | checked in | result |
|---|---|---|
| the loader accepts only four keys and requires role in auth.roles | formal_data_load_v5.authenticated_manifest lines 30-60; formal_data_load_v3.AUTHORIZATION_KEYS | holds; calibration_pilot with roles ["V0"] gives V0 only |
| the training common_gate refuses roles other than ["D0","V0"] | formal_training_boundary_v17.common_gate line 178 | holds |
| the stage-1 return cap per run is META_CAP | a4_detached_remote_v18.py line 80: META_CAP = 64 << 10 | 64 KiB (design corrected from 1 MiB) |
| accept v17 binds a COMPLETE run to the training receipt schema v3 and the checkpoint | a4_detached_accept_v17.complete_receipt | holds, so an enf branch is needed (accept v18) |
| gate v26 ledger_step drives ledger rows at stage 1; runner registers launches in the ledger | a4_action_gate_v26 lines 238-263; runner register_launches | holds, so enf branches are needed (gate v27, runner v27) |
| stage v20 run_scope reads the training block and codec | a4_remote_stage_v20 run_scope | holds, so an enf branch is needed (design corrected) |
| the run id "enf" and attempt s2n_k1_enf satisfy stage's endswith rule | stage v20 line 319 | holds |

## 2. Adversarial cases
| # | case | expected |
|---|---|---|
| 1 | the enf policy presented to a training request | boundary v17 common_gate refuses (roles) |
| 2 | the enf request asks for D0 | enf_gate refuses data_artifacts other than {V0}; the loader refuses D0 independently |
| 3 | a target path outside an E task root, or a symlink | enf_gate refuses the layout; the worker refuses non-regular files |
| 4 | a checkpoint replaced on the server after the plan | SHA mismatch: UNEVALUABLE_PIN_MISMATCH for that target; others continue |
| 5 | a pickled object payload in a checkpoint | torch.load(weights_only=True) refuses, so UNEVALUABLE_ERROR; nothing executes |
| 6 | a target on the path not taken | enf_gate refuses (locked path only) |
| 7 | E still has a PENDING row | prepare_enf_v1 refuses |
| 8 | deadline during counting | no report, failed action; a partial count is never produced |
| 9 | the report over 64 KiB | parent acceptance refuses; no partial receipt |
| 10 | the E-nf receipt presented as an E run's receipt, or the reverse | accept v18 refuses (schema and branch by plan purpose) |
| 11 | the worker writes into a run's training directory | forbidden by design; test 3 lists directories before and after |
| 12 | E batches launched through chain v27 | not allowed: common v27 serves purpose enf_readonly_eval only; E stays on chain v26 / stage v20 |
| 13 | a second E-nf action for the same plan | a new attempt id s2n_k2_enf under a new approval; the first entry is kept write-once |
| 14 | the E requests of two batches disagree on model-source content | prepare_enf_v1 refuses (content compared after relocation, as edet_report_v3) |

## 3. Open points for the reviewer
1. Reusing the calibration_pilot key with roles ["V0"] instead of a new loader key (decision 8.1).
2. The report inside the stage-1 receipt instead of a C7-style readback (decision 8.2).
