VERDICT: PASS

## BLOCKING

无。按用户在本轮明确采用的分级原则，未发现阻断部署的服务器端产物发布、授权边界、成功验收或终态缺陷。本轮发现的两项漏验仅影响本地可选失败证据标签，见下节。 [用户决定](USER_FIX4_DECISION_VERBATIM_20261108_V1.md)、[复审请求](CODEX_FIX4_REVIEW_REQUEST_V1.md)

## NON-BLOCKING

### N1 — 明确卡在验证提交时，仍可多计一步

曲线落后一个验证点时，v5 已要求失败发生在该验证点当步。但计数增量仍统一以 `min(H,L+1)−b` 为上限。此时 trainer 必须先完成当前验证点的提交，才能进入下一步，因此这一支的上限应为 `L−b`。内存探针用第 8 步已提交曲线和第 10 步提交失败的记录。第 8 步之后增加两次普通裁剪的基线通过，增加三次也通过。把额外事件改为第 11 步尚未写入的重缩放，同样得到 `FAILURE_PREFIX_EVIDENCE`，尽管第 11 步还不能开始。该问题只影响可选证据标签。曲线、失败记录和日志原字节仍保存，可离线重新判定。 [stabilization_artifacts_v5.py:382](stabilization_artifacts_v5.py#L382)、[formal_s6_train_v5.py:131](DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py#L131)、[formal_s6_train_v5.py:155](DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py#L155)

### N2 — 只返回失败记录时，日志引用自身的两个约束仍漏验

记录单独回传时，非空日志的 `sha256` 只检查是否为 null，且声明的尾部字节数可以超过在途事件整个序列化行的长度。内存探针分别把非空日志引用的 SHA 改为整数 `123`，以及把尾部声明成 `len(canonical(unlogged_event))+1`。两种记录均得到 `FAILURE_PREFIX_EVIDENCE`。前一种在附上真实日志时被拒，说明漏验限于缺少交叉证据时。日志可按回传上限被省略，这两项检查仍能仅用已经保存的失败记录离线完成。尾部允许等于一整行，以保留已写完但 `fsync` 失败的合法状态。 [stabilization_artifacts_v5.py:269](stabilization_artifacts_v5.py#L269)、[stabilization_artifacts_v5.py:430](stabilization_artifacts_v5.py#L430)、[a4_detached_remote_v14.py:44](a4_detached_remote_v14.py#L44)

### 已核对的修复及边界

- 上轮 B2 的服务器端发布问题已关闭。checkpoint 和 provenance 共用临时文件写入、文件 `fsync`、替换和目录 `fsync` 路径。WSL 实际注入 provenance 写到一半的异常，确认最终 provenance 缺席、临时文件已删除、checkpoint 和失败记录仍可用。最终文件发布后仍需 worker 完成与父进程验收，方可生成成功回执。 [formal_prefix_artifacts_v3.py:71](formal_prefix_artifacts_v3.py#L71)、[formal_training_run_v14.py:291](formal_training_run_v14.py#L291)、[formal_training_run_v14.py:371](formal_training_run_v14.py#L371)、[test_fix4_worker_wsl_v1.py:681](test_fix4_worker_wsl_v1.py#L681)
- 上轮 B1、B3、B4 的原复现均已覆盖。空日志与省略日志的失败记录都能验收。日志被省略时，失败记录和 provenance 的引用仍会交叉核对，provenance 的前缀 pin 也单独检查。曲线之后的计数增量过大、失败晚于落后的验证点、收尾阶段少最后一个验证点均被拒绝。四类一致证据的 15 种非空子集均通过。 [test_fix4_worker_wsl_v1.py:694](test_fix4_worker_wsl_v1.py#L694)、[test_fix4_worker_wsl_v1.py:708](test_fix4_worker_wsl_v1.py#L708)、[test_fix4_worker_wsl_v1.py:731](test_fix4_worker_wsl_v1.py#L731)
- 终态认证在可选证据标注之前完成。失败证据标签写入 `prefix_evidence`，回传的原字节仍由 runner 按原样保存到 `RETURNED`。成功路径继续独立核对产品、曲线、GPU 观测及进程清场。N1、N2 均未进入这些判定。 [a4_detached_accept_v13.py:158](a4_detached_accept_v13.py#L158)、[a4_detached_accept_v13.py:176](a4_detached_accept_v13.py#L176)、[a4_detached_accept_v13.py:223](a4_detached_accept_v13.py#L223)、[a4_action_runner_v20.py:183](a4_action_runner_v20.py#L183)
- 远端执行审查核对了固定命令参数、独立 stdin 配置、一次性门禁、失败回读白名单与大小限制。gate 和 runner 继续要求逐字批准 provenance、曲线、失败记录和日志的读取范围。已有 Windows 全链证据显示，省略 provenance 的旧批准原文被拒，raw 和 output_only 的成功与前驱检查通过。 [a4_action_common_v20.py:488](a4_action_common_v20.py#L488)、[a4_action_runner_v20.py:65](a4_action_runner_v20.py#L65)、[a4_action_runner_v20.py:175](a4_action_runner_v20.py#L175)、[a4_detached_remote_v14.py:47](a4_detached_remote_v14.py#L47)、[T5ff/RESULTS.json](test-evidence/T5ff/RESULTS.json)
- 按 Phase 2.5 对照合同、计划和现行预注册。D0 用于优化，V0 ADE 对 V0 真值按记录计算，未见本轮引入 B 数据读取。bundle 内 trainer、评估器、模型初始化和前缀 writer 字节与上一版一致，继续使用登记的配对 seed、fp32、batch 32、AdamW、OneCycleLR、范数 5 与稳定 FP64 回退。草案 manifest 的 41 个 bundle 文件、5 份计划与 6 份任务控制，共 52 项现有 SHA 均匹配。测试使用合成 CPU 输入，未验证真实 GPU 轨迹或 U 冻结。 [formal_training_run_v14.py:132](formal_training_run_v14.py#L132)、[formal_s6_train_v5.py:79](DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py#L79)、[formal_s6_train_v2.py:37](DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v2.py#L37)、[草案 manifest](DEPLOY_DRAFTS_V5/MANIFEST_V1.json)

## 实际重跑的测试及结果

WSL 使用 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B`（Python 3.9.25）。各组外层时限 120 s，`TMPDIR=/dev/shm`，`CUDA_VISIBLE_DEVICES` 为空，未传报告输出路径。

| 测试 | 结果 |
|---|---|
| `test_fix4_worker_wsl_v1.py` | 18/18 PASS，exit 0 |
| `test_worker_to_acceptance_wsl_v5.py` | 3/3 PASS，exit 0 |
| `test_remote_failure_evidence_wsl_v5.py` | 8/8 PASS，exit 0 |

另用 Windows `python.exe -I -B` 从 stdin 运行只读内存探针，确认 15 种一致证据子集均通过，并复现 N1、N2。Windows 全链测试仅静态核对并查阅已有 T5ff 证据，未重跑。

## 复审者身份

Codex（OpenAI，GPT-6 家族），相对实现者 Claude Opus 5.5（Anthropic）为**已知跨家族**。使用现有 Codex 会话，**非 fresh**。复审未连接服务器，policy、预注册和合同的 SHA-256 与审查前一致。唯一持久写入为本回执。本结论不解锁任何服务器动作。
