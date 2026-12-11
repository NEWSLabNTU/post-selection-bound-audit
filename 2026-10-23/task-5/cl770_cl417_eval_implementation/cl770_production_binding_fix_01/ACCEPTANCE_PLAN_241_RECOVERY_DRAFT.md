# CL770 生产绑定现场验收计划草稿

Action: none

Tier 3。先按确切字节独立审查本稿和未来操作材料。以下是尚待授权的验证计划，已有 241 CPU 合成接受按原锁继承。入口会检查在目标宿主上的实际环境和持久证据。[C01][C02][C03][N01]

| 性质 | 草稿入口、来源与验收对象 | 正例 | 只改一个前提的反例 | 当前状态 |
|---|---|---|---|---|
| 实际模型、身份与 P4 参数 | `probe_241_DRAFT.sh`、`run_241_operation_DRAFT.sh` → `production_entry.py` → `formal_model.py:model/smoke`。原 CL131 适配器、实际权重、highest、deterministic、CUBLAS :4096:8、宿主 GPU UUID/BDF 与 CUDA 逻辑 0。[C01][C03][C04] | 每臂用已批准 checkpoint 和生成历史 NPZ 得到严格加载与前向记录，绑定 run、epoch 100、step、config，现场算力与显存各有证据。 | 只换 epoch 的终态元数据，身份门拒绝。另将同一宿主设备绑定替换为不同 UUID，须在模型前停。 | 本机静态已验证，待现场与单独授权。 |
| CL135 与 CL143 自检 | `identity` → 原 CL135 check、403 比较，CL131 invariants，CL143 原 A/B 组、批位和 R0/R0'，继而原生 full ledger B128。按冻结 P4，T5 轨迹 ≤1e−5 m、分数 ≤1e−6、Top-1 同；置换／翻转轨迹 ≤1e−3 m、Top-1 同。[C01][C03][C04][C05] | 在历史字段投影上走实际输入，重复位一致，记录幅度与跳过。仅扰动变化保留披露。 | 只改一组 R0' 的一个比特，完整性停止；独立反例只改单条 CL135 输入身份则拒绝。 | 入口和源字节已定位，自检未在目标生产分支执行。 |
| 候选与现场材料 | `formal_model.py:input_anchors` 与 `formal_phases.py:phase_config`，对 CL652/CL767 的历史范围和冻结末轮比较；真实平台、完整暴露、预承诺分别绑定。 [C01][C03][C06] | 两份原件端点、平台、M_Y 全部暴露校验、候选对应确认，第二对跨臂同用途但配方及删表对应其首对臂。 | 只换一个候选的 cut SHA，验收失败。 | 待获得准确原件、审批与采证。 |
| 固定登记、B3、联合 F3、评分与恢复 | 受限 worker 按 `f3` 和 `scoring` 分两次单臂审批。故障 `offline_reconcile` 另查 spent 与持久化收据。独立核原 F3/score/store/T6、B3、P6，最后写者关闭。[C01][C02][C03][C06] | 以经专批的一次性隔离验收范围覆盖受限真实入口时序。先用生成真值走相同次序与真实无标签输入，之后正式读另审。A1 原反序列化的范围明确披露。 | 只换登记用途或固定登记根的一个字段，读前拒绝；另只改转换特征摘要，保存已花和原始打分，恢复支不得打开 H5。 | 当前仅代码和静态路线。目标故障路径、三处 P6、B3 和真实一次性动作待各自审批。[C01][C03] |
| 现场阶段和可公开证据 | 目标机先从原包装器执行定点只读探针，随后独立批准每个阶段。模型 smoke 只读真实权重/代码与生成历史；P4 另外核准历史字段投影，F3 才读 matched 场景并消费对应 H5，评分再消费独立用途。[C01][C03][C06] | 每阶段保留设备/实际进程、批准与源 SHA、状态，首对决定仅出一位，P6 在全部写者退出后关闭。 | 只去掉算力批准，虽显存有余仍拒绝；另只替换 A1 期望身份摘要，A2 未消费。 | 静态已定位进程与读域，待目标执行和独立把关。 |

每个未来正反例的前提、输入、批准和运行脚本版本在发包前定稿。受保护对象的拒读用隔离夹具或哨兵验证，不能以真实保护路径作负例。实际目标环境运行获得的证据归入其签认范围，当前包保留旧 CPU 矩阵及其接受，无新现场 PASS。[C01][C02][C03][N01]


## R1 的目标预验收

原五项性质继续作为完整现场计划。新增的每一行以同一个目标驱动、生产入口和源码锁为准，涵盖入口和初次失败后的重入，首次发包前须把本计划与生成输入、各阶段操作和输出域一并核 SHA。当前这些是 241 待审草稿。[C93][C94][C95][C96][N01]

| 验收性质 | 执行和期望来源 | 正例 | 单前提反例 |
|---|---|---|---|
| 原评分成功路径和 post-score 重入 | `target_recovery_cases.py` 的 `healthy_score`、`seed_failure`、`recover`，随后运行最终源码中的 `production_entry.py`。期望取补充性质、原 stage 回执生产与原转换接口。[C93][C95][C96] | 健康生成路径完成原生 score/store/T6/reconcile/seal；独立生成的匹配场景跑原入口父子，评分持久化后在转换调用点引入单次受控失败。之后用未经替换的最终入口恢复，原转换通过。 | 对同一失败夹具只更改失败记录的前置 T6 引用。公共前置路径仍走到，恢复拒绝。 |
| 入口确认原身份与固定登记 | 同一驱动的 `bad_identity`、`bad_persisted`、`bad_consumption`。期望取原评分/store schema 与 `AccessLedger` 持久消费规则。[C93][C95][C96] | 评分前四件、失败 writer/私有流、原评分/store 的六件和原 registry 三件逐一保全且摘要相同。 | 各自用独立隔离副本，只改 arm、store 摘要、或原 spent 状态一个字段。分别拒绝，恢复目标根无结果，登记计数不变。 |
| 独立三状态 | `recover`、`decision_after_recovery`、`release_after_recovery` 走最终入口。期望为旧 WALK 的输出交复审及原 seal/P6 消费序。[C93][C94][C95][C96] | 独立恢复产物可读、正式链不消费、无最终发布。完整健康链后另核完整 seal、原盲态入口与最后写者。 | 有同样的离线产物，只拿掉原正式 reconcile 成功回执；独立 decision 或最终关闭操作必须拒绝。 |
| 读域与原件保护 | `target_recovery_cases.py` 预读绑定与事后比对，只在 `TARGET_FIXTURE_CONTRACT.json` 指定的生成路径执行，仍使用各阶段独立批准。[C93][C95][C96] [C93][C95][C96] | 生成环境中一次评分消费只新增原 scoring 凭据，带故障的原件保留，恢复无新增 claim。保存环境、父子出处、路径、fault 标志、原始公开状态及文件摘要。 | 只换一个保存文件的摘要，或只用相同内容的另一输出根文件；拒绝并保留原件。 |

目标驱动的 `seed_failure` 将生成评分子进程的转换调用换成一次固定错误，前提是同一真实子进程已写原生评分与 T6。此替换只用于造故障，重入及正常路径均不替换模型状态、转换、守卫、公共前置路径或批准逻辑。收到目标专项签批后，先核生成素材与既有受审合成来源，准备健康和故障两份隔离根。每次发包均冻结目标操作原件，初次评分与恢复的中间原始证据取得后再发下一份恢复签认。独立负例用各自生成副本。测试驱动待目标静态复核和首次运行，本轮 241 暂无新回执。[C93][C95][C96][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01.md | 0f5c6e00533ab335f98e24e7b898e3532a145f993890ce36659c1f8e86ad3204
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/GATE_CL770_TARGET_CPU_01.md | 292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7
C03 | sha | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/PRODUCTION_SOURCE_LOCK_r2.json | 3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172
C04 | line | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "不自动阻塞打分或改模型"
C05 | sha | cl143_t3_supplement/cl143_t3.py | ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85
C06 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/EVIDENCE_CL417_EVAL_REAL_ENTRY_DRAFT.md | 33d25ebc5d5696b4199e60460aba84b26f24df361c9dbd16d1057fe70183c870
N01 | nocode | Planned cases and limits for the future independent reviewer; no target execution is asserted.
C93 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md | 9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897
C94 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23
C95 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/PRODUCTION_SOURCE_LOCK_r3.json | 85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a
C96 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/target_recovery_cases.py | 1f7e5400d458e1794ef3b679d0890f43aab02383011c6d25ca3e05a937ab0f3b
```
