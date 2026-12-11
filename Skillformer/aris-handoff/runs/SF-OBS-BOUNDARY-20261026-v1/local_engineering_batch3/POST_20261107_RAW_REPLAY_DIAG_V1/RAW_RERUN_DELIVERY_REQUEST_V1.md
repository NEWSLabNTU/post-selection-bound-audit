# Claude 复审请求 — trainer v4 的 A4 正式 raw 重跑包

合同 `SF-OBS-BOUNDARY-20261026-v1`。本交付准备 A4 的正式 raw 校准臂（`diagnostic_observation=false`，`not_confirmatory=true`），仍是最终 U 之前的 A4 校准。所有运行草案为 `DRAFT`。请记录审查者身份、模型家族、是否 fresh，并区分 blocking 与 non-blocking。

## 已写入的预注册

Claude 写入包 PASS SHA-256 `f772e417e0161a00f43b42d318d0c23242a8c3f00a58899ad8b3a88a28eb16a6`。单次 apply 和独立 verify 均 exit 0。真实 SHA 从 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809` 变为 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`，保留 CRLF，插入外字节一致。按 N17 已登记 tracker 和 AMENDMENT。审核新包时请核对 boundary v9 的实际 preregistration control、phase plan、request、policy 投影全部固定新 SHA。

## 新包与原生产参数

| 项 | 本地草案 |
| --- | --- |
| 39 项静态包 `a4_raw_bundle_20261107_v1` | [上传草案](RAW_RERUN_V1/UPLOAD_DRAFT.json) · [静态包清单](RAW_RERUN_V1/STATIC_BUNDLE_MANIFEST.json) |
| 脱离式任务 `a4_raw_task_20261107_v1` | [启动草案](RAW_RERUN_V1/LAUNCH_DRAFT.json) · [训练请求](RAW_RERUN_V1/training_request.json) · [任务投影](RAW_RERUN_V1/task_policy.json) |
| 独立回读 `a4_raw_readback_20261107_v1` | [回读草案](RAW_RERUN_V1/READBACK_DRAFT.json) · [批准范围草案](RAW_RERUN_V1/APPROVAL_SCOPES_DRAFT.md) |

- 源基准是原正式 raw action plan SHA-256 `083274ee60af3280e0490419b93d843fe53e4c4b943593b521520eac52c7258a`。复用 D0/V0 四份清单、已冻结 K、已验收 codec-1、full/raw、seed 1001、LR 3e-4、H=19,200 和 20 个验证点。训练限额沿用 36,000 s、44 MiB output、60 MiB 原任务 return、7,168 MiB GPU cap 和 2,048 MiB 空闲余量。独立回读为 120 s、64 MiB，以容纳 44 MiB 产品的 base64 与证据。实际启动和读取均待分开批准。
- 新 phase plan 只换 `preregistration_sha256`。计划 gate v5 把新 phase 中这一字段还原为旧 pin 后，要求整个 canonical plan 的 SHA 与历史原始 native phase 完全一致。原 gate v4 随后核对旧 codec plan、producer request 和 completion 的原字节。新任务的实际配置始终读取 `b321a1e4…`。stage v10 校验 historical codec provenance 必须引用 `d9d617a7…`，并保留 checkpoint、provenance、completion、角色、模型源码和生产模块的既有校验。该差异只适用于这一组固定前驱和这个 raw 计划。[字段变更表](RAW_RERUN_V1/BINDING_DIFF.json)
- 训练主模块按上一轮复审的原 SHA 装入 `formal_s6_train_v4.py`、`formal_training_boundary_v9.py`、`formal_training_run_v9.py` 和 `formal_calibration_run_v8.py`。旧包和旧动作证据保留。本链只接 raw。phase 中保留用于配对的既有 output_only 定义。

## 执行与回读

- 动作链 v14 继承 v11 的时间、全锁、证据、前驱和一次性语义。PIDFD 使用已复审 v3。supervisor v7 保留 v6 的 unknown 延长扫描与 TERM 写入余量，并使用原训练产物验收路径。N12 的四字段原文进入 launch 和 readback 审批门禁。watchdog 继续使用 v3 census，受保护 cmdline 的拒绝信号检查照旧。
- 成功时核对 checkpoint、provenance、completion 和两个 GPU 观测。若清零次数大于 0，`training/gradient_norm_zeroed.jsonl` 是受限的额外原字节产物。其计数、内容、SHA 和大小必须与 provenance 完全一致，并计入 44 MiB。无事件时要求无该文件。日志及曲线核验通过后才接受 COMPLETE。已认证的失败可携带同路径的可选原字节，标记 `FAILURE_RAW_BYTES`，含可能的未完成行；它不参与成功和科学判定。运行中或未认证终态不会从该路径回传。N15 的 provenance 重复存放维持已审 trainer 字节，仍受现有预算约束。
- launch 只在 exact upload PASS、角色聚合 PASS 和 codec 验收前驱闭合后可开。readback 必须由最终 launch plan 和已登记 marker 绑定。进程独立扫描与原终态凭据仍决定占用释放。`read2-final-20261105-hold` 有效。

## 本地验证

- 真实 stage v10 `--preflight-only` 在本地完成，旧 preregistration 反例被拒绝。测试只读已验收 codec 的本地证据，并哈希 checkpoint 文件，没有反序列化。D0/V0 数组和 GPU 未使用。
- 真实 gate/runner 在 policy 副本上，5 次注入 SSH Popen，覆盖 39 项 upload 验收、launch、正常回读、日志篡改、失败后部分日志保留。缺 N12 原文和缺日志读取原文都在 open 被拒。真实 supervisor 的完成验收在本地夹具上核对了清零日志和产物的字节记账。测试证据 [RESULTS.json](test-evidence/RR_18e5b1a7d47c8c20/RESULTS.json)，SHA-256 `fbda95064bcaf832e853ae6ba31abf97110636deed352f229adf765581cac8dc`。
- 本轮训练器未上 GPU。实际远端握手和性能待另外批准后验证。真实 policy SHA-256 `b9a11b97064724b1eaa3cf4429c9dcf345719643695d5559cb36b69465a9e9e4`，三个新条目均未 init 或 open。已复审 WSL 证据见前轮 N11。

审核对象的逐文件 SHA 见 `RAW_RERUN_DELIVERY_MANIFEST_V1.json`。
