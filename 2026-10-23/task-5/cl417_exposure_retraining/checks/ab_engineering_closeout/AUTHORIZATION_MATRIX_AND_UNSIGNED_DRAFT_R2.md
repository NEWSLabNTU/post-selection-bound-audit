# CL417 影子应用与负责人批准草稿
Tier 1 - 供负责人审阅的未签材料。
Action: none

**未签、未批准、不可执行。** 本页只供统筹与负责人补全真实身份、路径和摘要。批准人应为拥有该线启停决定权的负责人，或有书面委托的代理。S1–S6 保持原裁定。

## 依据和最小载体

| 项目 | 现行依据及适用身份 | 谁确认与最小载体 |
|---|---|---|
| 正式形状的影子应用 | `entry_config.py` 的 formal 分支要求 `formal_run_application` 的路径与 SHA。`entry_ledger.py:236–242,259–281` 读取文件、核 SHA、JSON schema `cl99-formal-run-application-v1`、`autobot_training` 阶段/额度和该影子 `run_identity` 的唯一一致配置行。原软件规则约束实际 shadow train 身份与配置。[C01][C02] | 执行方据获审预算和最终影子路径生成独立 JSON，负责人审定一条具体运行行，并将文件 SHA 纳入 shadow lock 和 deployment manifest。此段软件校验没有验签公钥或第三方身份逻辑。 |
| 被接受的纯合成输入 | `entry_samples.py:83–116` 绑定 artifact identity、打开的文件、已接受的状态及 `acceptance.basis.path/sha256`。也要冻结 H5、源/arm 索引与成员。[C03] | 负责人对纯合成输入和实际原件出具影子专用接受依据，明确用途、影子身份、H5/索引/成员 SHA 和出处。执行方核原件并将真实 `path+sha256` 写入冻结根记录。 |
| 研究及启动权限 | 主裁定第四节要求 v3、M_Y 起动前另行放行。补充 01 将 S1–S6 确认，内容是运行次序、比较和评分。GPU 影子 A/B 的独立单次批准直接来自 `GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md` 第 8 行及已接受 A/B 方案。[C04][C05][C06][C11] | 用户/负责人按精确影子身份、站点、入口、预算与 lock 摘要确认一次。此授权仅覆盖本影子动作，无正式臂、评分或下一次启动权。 |
| 影子工具材料与审批绑定 | `staged/verify_deploy.py:14–15,75–79,122–128` 要求六个动态成员、文件 SHA 以及 `frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 非空。文件名和非空检查来自影子工具。`shared_common.py:47–60` 核 `site_lock.json` 和独立 `approval.json` 的 SHA、状态、动作、身份。`watch_shared.py` 另有启动后 shadow release 门。[C07][C08][C10] | 统筹确认同一位拥有权限的负责人是否可分别确认素材接受及单次启动，保持两个独立绑定。文件仅在真实签署/批准后写入有效值。独立版本和摘要由 SHA 区分，并保留签署/同意原始证据。 |
| “独立签署依据”的出处 | 前次 `GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md` 第 7 行明确要求“独立签署依据”。先前共享调度裁定第 7 行要求影子应用绑定及签署依据。已核原管辖文本与 S1–S6 没有指定第三方独立签名人。既有可执行工具检查材料身份与字节。[C04][C05][C06][C07][C09] | 由统筹确认“独立”适用于影子依据及其独立材料绑定，并指明实际有权签署的人。若另有强制第三方授权条款，请给精确条款、当前裁定及载体。已阅资料不足以确认该额外要求。 |

未读到的精确依据为源码注释引用的 CL v0.99 §1.1、§4.6 及 23:14 第 5 点原件位置。当前软件段落和已绑定裁定支持上述结论。该缺口保持记录，若主张新增第三方条件，应先补精确引用。正式签署件和保护数据不属于核对范围。[C01][C03][C04][C05][C06]

## 可交负责人填写的文本

> 我以〔实际身份和授权来源〕确认以下影子包只用于 CL417 合成 GPU A/B。身份〔真实新影子 ID〕、站点 241 GPU1、锁定入口及 SHA〔真实值〕、site lock SHA〔真实值〕、受审合成 H5/源索引/arm 索引/冻结成员和根记录 SHA〔逐件真实值〕、影子应用 SHA〔真实值〕、进程退出机制和验证回执〔真实值〕。本文件授权范围为这一次影子演练，保持候选、S1–S6 与生产 HOLD。最多 GPU 单卡 45 分钟，2 分钟留给退出，写入上限 6 GiB。锁和前提一致后独占持久化尝试账才消费，回执不明保留 UNKNOWN，零重发。日期〔台北时间〕，负责人〔真实署名或原始审批引用〕。

前置完成顺序为先确定影子输入接受依据和正式形状的应用，再将资产和场地证据纳入最终锁，最后由负责人确认动作并独立提供与锁摘要一致的批准回执。相关 shadow release 按 watcher 原时序，在对应 watcher 起动后另发。本页无有效摘要、签署、release 或启动许可。

### 机器载体模板

`control/approval.json` 由批准时的真实材料生成，键精确为 `action`（值 `LAB_AB_ONE_ATTEMPT`）、`attempt_id`、`lock_sha256`。将该 JSON 的实际 SHA 与 site lock SHA 作为入口的分立参数。原始审批文本、确认身份和时间留档，模板不可代签。

`frozen/formal_application.json` 由最终配置生成，顶层为 schema、stage_name、formal_stage_cap_bytes、runs。唯一影子行中填写 run_identity、devices、budget_reservation_bytes、budget_save_hard_limit_bytes、budget_log_reserve_bytes、budget_recovery_copy_reserve_bytes、budget_failure_retention_reserve_bytes、budget_verification_reserve_bytes、output_dir、controlled_stop、load_num_workers、gpu_allocator_limit_mib、seed。所有数值从同一获审配置读取。完成后通过软件的逐字段绑定并纳入真实摘要表。[C01][C02]

```claims
C01 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c
C02 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_config.py | b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d
C03 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C04 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C05 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C06 | sha | GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md | 2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662
C07 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
C08 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/shared_common.py | bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a
C09 | sha | RULING_CL417_SHARED_GPU_SCHEDULING.md | d2783190bdc9f2d6e1bd86c094f834379b1ae21a6cecef14aa96f456f5f1fafd
C10 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/watch_shared.py | 5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9
C11 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
```
