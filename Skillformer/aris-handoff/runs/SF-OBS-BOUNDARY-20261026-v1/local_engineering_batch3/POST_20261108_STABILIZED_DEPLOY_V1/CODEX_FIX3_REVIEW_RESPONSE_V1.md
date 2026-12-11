VERDICT: BLOCK

## BLOCKING

### B1 — 第一条日志已经创建但仍为零字节时，合法前缀被拒

run v13 先以 `xb` 创建首个日志，再写入事件。若首个 `write()` 抛出异常且一个字节都没留下，生产者会记录 `count=0`、`complete_bytes=0`、`bytes=0`、`sha256=null` 和真实的 `unlogged_event`。remote 把零字节文件作为存在的证据回传，线格式解码也接受它。v4 的交叉校验此时拿 `digest(b"")` 与 `null` 比较，因而把整组标为无效，连带丢掉已提交曲线的有效标签。第 2.3 节的「完全没写入」需要覆盖「无文件」和「空文件」两种观测。 [formal_training_run_v13.py:186](formal_training_run_v13.py#L186)、[formal_training_run_v13.py:217](formal_training_run_v13.py#L217)、[a4_detached_remote_v13.py:94](a4_detached_remote_v13.py#L94)、[a4_detached_accept_v12.py:33](a4_detached_accept_v12.py#L33)、[stabilization_artifacts_v4.py:262](stabilization_artifacts_v4.py#L262)、[stabilization_artifacts_v4.py:397](stabilization_artifacts_v4.py#L397)

**复现。** 从 `test_unlogged_event_keeps_committed_curve` 的第 2 步曲线、第 3 步首次重缩放场景出发，让日志打开成功后第一次写入抛出。验收探针给真实 `failure_prefix()` 传入该形状的曲线和记录，省略日志时为 `FAILURE_PREFIX_EVIDENCE`，仅增加 `LOG_PATH: b""` 后为 `FAILURE_PREFIX_EVIDENCE_INVALID`，错误为 `rescale log differs from the failure record reference`。另确认真实证据封套编解码原样保留空字节。应按生产者已有的空日志约定比对，同时继续校验非空日志。 [test_fix3_worker_wsl_v1.py:543](test_fix3_worker_wsl_v1.py#L543)

### B2 — 直接写最终 provenance 文件会让合法的收尾失败污染整组证据

第 2.1 节把最终文件名下存在的 provenance 视为完整。worker 在已完成训练后直接用 `write_bytes()` 写入 `provenance.json`。写入途中抛出 I/O 异常时，可以留下只有前一部分的最终文件，同时 worker 的异常路径会尝试写出完整的 `worker_finalization` 失败记录。remote 按文件名和上限回传残件，验收器解析 JSON 失败后把原本可用的曲线、记录和日志一并标为无效。进程被硬杀时也可能留下同名残件，此时失败记录可能缺席。 [formal_training_run_v13.py:288](formal_training_run_v13.py#L288)、[formal_training_run_v13.py:296](formal_training_run_v13.py#L296)、[a4_detached_remote_v13.py:331](a4_detached_remote_v13.py#L331)、[stabilization_artifacts_v4.py:300](stabilization_artifacts_v4.py#L300)、[a4_detached_accept_v12.py:196](a4_detached_accept_v12.py#L196)

**复现。** 在现有 `write_fault` 注入点改为先实际写出一半 provenance 字节，再抛 `OSError`。现有测试在创建文件前就抛出，另一个测试则在全文写完后才触发截止。验收探针将同一份有效的 40 步曲线、记录和日志分别配上无 provenance、完整 provenance、截半 provenance。前两项有效，截半时得到 `FAILURE_PREFIX_EVIDENCE_INVALID`。可沿用现有先写临时文件、完成后再发布最终文件名的方式，并加上部分写入故障注入。 [test_fix3_worker_wsl_v1.py:164](test_fix3_worker_wsl_v1.py#L164)、[test_fix3_worker_wsl_v1.py:632](test_fix3_worker_wsl_v1.py#L632)、[formal_prefix_artifacts_v3.py:80](formal_prefix_artifacts_v3.py#L80)

### B3 — 原文件因上限省略后，仍可核对的引用漏验

记录与 provenance 同在时，v4 已用 provenance 事件重建原日志，也核对了失败记录里的条数和字节数。现有代码仅在原日志字节同时回传时校验失败记录的日志 SHA。因此两份证据可以对同一份日志给出不同的 SHA 并同时被标为有效。这个缺席组合会由真实回读产生，remote 按上限优先丢弃日志，之后才丢 provenance 和失败记录。provenance 单独返回时也有同类漏验，曲线 pin 可以只含 `name`，checkpoint pin 可以缺少 `bytes`，因为目前把这些检查留在与曲线的交叉比对上。 [stabilization_artifacts_v4.py:319](stabilization_artifacts_v4.py#L319)、[stabilization_artifacts_v4.py:326](stabilization_artifacts_v4.py#L326)、[stabilization_artifacts_v4.py:373](stabilization_artifacts_v4.py#L373)、[stabilization_artifacts_v4.py:383](stabilization_artifacts_v4.py#L383)、[a4_detached_remote_v13.py:43](a4_detached_remote_v13.py#L43)

**复现。** 从 `test_record_after_provenance_coexists` 的完整 40 步结果出发，只改 `failure_record.rescaled_log.sha256` 为 64 个零。验收探针保留曲线、记录和 provenance，省略日志时仍为 `FAILURE_PREFIX_EVIDENCE`，补回原日志后才拒绝。第二个探针仅传 provenance，将 `prefix.curve` 缩成只有正确的 `name`，删掉 `prefix.checkpoint.bytes`，同样被标为有效。应在前一种情况下比较重建日志与已有引用，在后一种情况下单独校验两个 pin 的必需字段和取值范围。 [test_fix3_worker_wsl_v1.py:632](test_fix3_worker_wsl_v1.py#L632)、[stabilization_artifacts_v4.py:397](stabilization_artifacts_v4.py#L397)

### B4 — 曲线与失败记录的计数和阶段约束只设了各自的上界

第 2.2 节要求曲线的两个计数不超过失败记录，但漏了提交之后最多能新增多少次裁剪。每个 update 最多计入普通裁剪或重缩放其中一项，因此两计数的增量之和不能超过曲线最后一步之后实际可能尝试的步数。另一个遗漏是「最多落后一个验证点」只在训练阶段可能发生。trainer 在每个验证点完成曲线写入后才进入下一步，全部完成才进入 `finalization`。在 `finalization`、`worker_finalization`、`parent_acceptance` 中，若曲线与记录都返回，曲线就必须到达最后一步，两项计数也必须相等。当前代码在这些阶段仍允许曲线少一个验证点。 [stabilization_artifacts_v4.py:212](stabilization_artifacts_v4.py#L212)、[stabilization_artifacts_v4.py:255](stabilization_artifacts_v4.py#L255)、[stabilization_artifacts_v4.py:356](stabilization_artifacts_v4.py#L356)、[formal_s6_train_v5.py:104](DEPLOY_DRAFTS_V4/bundle/formal_s6_train_v5.py#L104)、[formal_s6_train_v5.py:145](DEPLOY_DRAFTS_V4/bundle/formal_s6_train_v5.py#L145)、[formal_prefix_artifacts_v3.py:151](formal_prefix_artifacts_v3.py#L151)

**复现。** 第一组探针让曲线和训练失败记录都到第 10 步，曲线报告零次普通裁剪，记录报告五次，重缩放都只有第 2 步的同一事件。即使日志在场也被标为有效，而第 10 步之后至多尝试了第 11 步。第二组使用第 40 步的 `worker_finalization` 记录和只有前 19 个验证点的曲线，第 20 个验证点在第 40 步。省略 provenance 后同样被标为有效。应收紧跨文件进度约束，同时保留训练中断时确实可以少一个验证点的情形。

## NON-BLOCKING

- 上轮的回读权限缺口已关闭。新 `LOG_SCOPE` 明列 provenance，gate 和 runner 都验证该范围，交付的 Windows 证据包含拒绝旧文案的用例。命令继续使用固定参数和独立 stdin 配置，远端文件仍按白名单、目录 FD、`O_NOFOLLOW` 及字节上限读取。 [stabilization_artifacts_v4.py:54](stabilization_artifacts_v4.py#L54)、[a4_action_common_v19.py:487](a4_action_common_v19.py#L487)、[a4_action_runner_v19.py:65](a4_action_runner_v19.py#L65)、[a4_action_runner_v19.py:175](a4_action_runner_v19.py#L175)、[a4_detached_remote_v13.py:53](a4_detached_remote_v13.py#L53)、[T974/RESULTS.json](test-evidence/T974/RESULTS.json)
- 对第 2 节的四类可回传证据，代码有全部六种两两校验分支。用一致的已完成 worker 证据验证了 15 种非空子集，均能通过。上轮四个 provenance 负例、本轮的「尚未创建日志」和「半行」正例均通过 WSL 回归。模型文字宜另说明，整行已写出但 `fsync` 失败时也可能留下完整的一行未确认尾部，当前 `startswith` 允许这种情况。证据校验与认证终态保持分离。 [test_fix3_worker_wsl_v1.py:543](test_fix3_worker_wsl_v1.py#L543)、[test_fix3_worker_wsl_v1.py:568](test_fix3_worker_wsl_v1.py#L568)、[test_fix3_worker_wsl_v1.py:587](test_fix3_worker_wsl_v1.py#L587)、[a4_detached_accept_v12.py:176](a4_detached_accept_v12.py#L176)
- 按 Phase 2.5 对照了合同、计划和现行预注册。生产闭包的版本更新保留了 seed、fp32、批量 32、AdamW、OneCycleLR、范数 5 与稳定 FP64 回退。D0 用于训练，V0 ADE 按记录对 V0 真值计算，未见本轮改动引入 B 数据读取或改变指标。实测证据为 CPU 合成输入与故障注入，真实 GPU 轨迹和 U 冻结工具未纳入本次验证。 [formal_training_run_v13.py:130](formal_training_run_v13.py#L130)、[formal_s6_train_v5.py:43](DEPLOY_DRAFTS_V4/bundle/formal_s6_train_v5.py#L43)、[formal_s6_train_v5.py:91](DEPLOY_DRAFTS_V4/bundle/formal_s6_train_v5.py#L91)、[formal_s6_train_v2.py:37](DEPLOY_DRAFTS_V4/bundle/formal_s6_train_v2.py#L37)
- `a4_detached_accept_v12.py` 的开头仍描述 v11 的独立 `failure_provenance` 字段。v12 实际把 provenance 放在联合证据的 `provenance` 字段。 [a4_detached_accept_v12.py:9](a4_detached_accept_v12.py#L9)、[stabilization_artifacts_v4.py:394](stabilization_artifacts_v4.py#L394)

## 实际重跑的测试及结果

WSL 使用指定的 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B`（Python 3.9.25）。各组外层时限 120 s，设置 `TMPDIR=/dev/shm` 和空的 `CUDA_VISIBLE_DEVICES`，未传报告路径。

| 测试 | 结果 |
|---|---|
| `test_fix3_worker_wsl_v1.py` | 14/14 PASS，exit 0 |
| `test_worker_to_acceptance_wsl_v4.py` | 3/3 PASS，exit 0 |
| `test_remote_failure_evidence_wsl_v4.py` | 8/8 PASS，exit 0 |

另以 Windows `python.exe -I -B` 从 stdin 运行只读内存探针，覆盖 15 种一致证据的非空子集及 B1–B4 的验收边界。B1、B2 的写入故障触发路径通过代码核实，内存探针实测的是实际验收行为。Windows 全链测试仅静态核对，并查阅已有 T974 证据，未重跑。

## 复审者身份

Codex（OpenAI，GPT-6 家族），相对实现者 Claude Opus 5.5（Anthropic）为**已知跨家族**。本次使用现有 Codex 会话，**非 fresh**。复审期间未连接服务器，policy、预注册和合同的 SHA-256 与审查前一致。唯一持久写入为本回执。本结论不解锁任何服务器动作。
