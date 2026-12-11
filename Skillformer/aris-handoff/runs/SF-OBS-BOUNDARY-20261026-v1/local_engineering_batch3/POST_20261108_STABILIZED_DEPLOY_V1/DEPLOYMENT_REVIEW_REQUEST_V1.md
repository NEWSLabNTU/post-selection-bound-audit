# 稳定化部署链本地交付 V1 · 跨家族复审请求（实现者 Claude Opus 5.5）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`（已经用户批准写入；本包不改动它）
- **日期：** 2026-11-07（台北夜间）
- **为什么要复审：** 实现者是 Claude，按规则须经跨家族复审。用户在第二次代码复审后选了 A（`USER_REVIEW2_DECISION_VERBATIM_20261107_V1.md`），即 trainer v5 剩余的修复不单独复审，而是并入本包，在任何服务器动作之前一起审。
- **范围：** 只有本地代码、测试和 DRAFT 计划。没有连接服务器；真实 policy 没有改动；hold `read2-final-20261105-hold` 有效；服务器动作 0 次。

## 1. 交付内容

### 训练端（服务器上运行，进入 bundle）

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `formal_training_boundary_v10.py` | `35e5e0a5…` | 由 v9 精确派生：逐字核对预注册中的 4 个稳定化键；训练闭包换成 v10/v3/v5/prefix v1 |
| `formal_training_run_v10.py` | `86caaae2…` | 由 v9 精确派生：调用 trainer v5，三个回调都接上；前缀写入 `training/prefix/`；provenance 带前缀 pin |
| `formal_calibration_run_v9.py` | `1ed9b3d1…` | 由 v8 派生，只改了导入 |
| `formal_a4_calibration_plan_gate_v6.py` | `cf8a143c…` | 由 v5 派生，只改了预注册 pin |
| `a4_remote_stage_v12.py` | `c80e5540…` | 合并 v10（raw）和 v11（output_only），由 stage 参数决定 head |
| `formal_s6_train_v5.py` | `ef23c13b…` | 已经过两轮复审；本轮未改 |
| `formal_native_model_v3.py` | `d4a9a698…` | 同上 |
| `formal_prefix_artifacts_v1.py` | `05236583…` | 同上 |

### 动作链（本地 gate/runner 与远端 supervisor/remote）

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `stabilization_artifacts_v1.py` | `de2f9381…` | 新建，替代 `raw_rerun_artifacts_v1` 和 `output_only_artifacts_v1` |
| `a4_detached_supervisor_v9.py` | `73098a0b…` | 由 v7 派生 |
| `a4_detached_remote_v10.py` | `ab229c0e…` | 由 v8 派生 |
| `a4_detached_training_accept_v4.py` | `bd9beb28…` | 由 v2 派生 |
| `a4_detached_accept_v9.py` | `80a1a929…` | 由 v7 派生，并吸收 v8 的 launch stage 绑定 |
| `a4_action_common_v16.py` | `2fdfa533…` | 由 v14 派生，并吸收 v15 的 output_only 前置规则 |
| `a4_action_gate_v16.py`、`a4_action_runner_v16.py` | `afe5853a…`、`c1c54574…` | 只改了导入和远端源文件表 |
| `a4_detached_supervisor_scan_v1.py` | `a5128c97…` | 原样复制 |

派生脚本是 `derive_worker_layer_v1.py`、`derive_stage_layer_v1.py` 和 `derive_chain_layer_v1.py`，每处替换都断言恰好匹配一次。`REVIEW_PACKAGE_V1/diffs/` 里是每个派生文件相对其已复审基线的统一 diff。

### 草案与测试

- `prepare_stabilized_deploy_v1.py` 生成 `DEPLOY_DRAFTS_V1/`：共享 bundle，以及 5 个 DRAFT 计划（upload、raw launch、raw readback、output_only launch、output_only readback）。清单为 `MANIFEST_V1.json`（`a645ef69…`）。
- 训练参数、role store、codec 前驱和 limits 都从已登记的 raw rerun launch 和 Codex 的 output_only 草案原样拷贝，并断言相等。
- 测试与证据：见第 4 节。

## 2. 设计决定（相对设计 V1 与 Codex 原链的偏差）

1. **一条链服务两个 stage。** Codex 原来是 v14（raw）和 v15（output_only）两条并行链。现在合成一条 v16：
   - stage 由 launch 的 payload 或 readback 的条目名确定；
   - 条目名为 `a4_stab_bundle_20261108_v1`、`a4_{raw,output_only}_task_20261108_v1` 和 `a4_{raw,output_only}_readback_20261108_v1`。
2. **共享一个 bundle。** stage v12 已经合并，两个 stage 的 bundle 逐字节相同，因此 output_only 不再单独上传，少一次服务器动作。output_only 启动时，launch 会在服务器上再次逐文件核对 bundle 的 SHA。
3. **output_only 的前置条件取自 v15：** 本链 raw 的 readback 已登记为终态，raw 占用已释放，并且结果是同一 native plan 上的普通 COMPLETE。raw 以失败告终时，output_only 被拒绝（有测试）。
4. **前缀存储上限不进请求 limits。** plan gate v4 要求请求 limits 与 phase plan 完全相等，所以 run v10 固定按 2 × output_bytes + 1 MiB 计算（93,323,264 字节）。这部分只占服务器空间，不回传，launch 批准文本必须写明。
5. **失败时的前缀证据只是可选的原始字节。** 通过校验时标为 `FAILURE_PREFIX_EVIDENCE`；校验不过时标为 `FAILURE_PREFIX_EVIDENCE_INVALID`，并保留错误和 SHA。两种情况都不改变已认证的终态，也永远不能当训练产物用。超出上限的字节会让 readback 解码失败（READBACK_FAILED），与原来对日志的处理一致。
6. **前缀 identity 中 codec 的规则：** 只记录实际加载的 codec。run v10 只对非 raw 的 S6 head 加载 codec，所以 raw 记为 None，尽管 raw 请求里也带有 codec pin。成功和失败两条校验路径共用 `expected_identity` 这一条规则。

## 3. 自查中发现并修复的问题（送审前）

1. **codec identity 不一致（会导致真实 raw 的成功回读被误拒）。** worker 对 raw 写的是 `codec_sha256=None`，而验收端原来按 provenance 的 `codec_asset` 推算，raw 的请求本身带 codec，两边不同。worker 测试的请求里不带 codec，所以没暴露这个问题。
   - **修复：** 统一为第 2 节第 6 条的规则。
   - **新增测试：** `test_worker_to_acceptance_wsl_v1.py` 把真实 run v10 的输出直接交给验收端的校验函数。请求里两个 head 都带 codec pin；断言 raw 为 None，output_only 为实际加载的 codec SHA。
2. **验收函数遇到异常输入时可能抛出 AttributeError。** supervisor 只捕获 ValueError、OSError、KeyError 和 TypeError，AttributeError 会让它中断而不写 result。已改成先做类型检查、改用下标访问，异常输入一律抛 ValueError、KeyError 或 TypeError。
3. **测试问题：**
   - Windows 测试路径超过 260 字符（本机 LongPathsEnabled=0）。真实记录路径最长约 229 字符，仍在限内，但余量只有约 30 字符。
   - `bad_log` 负例原来是被字节记账拦下的，改为等长篡改，现在由日志校验拦下。

## 4. 测试与对抗用例

| 测试 | 环境 | 结果 | 证据 SHA |
|---|---|---|---|
| `test_worker_layer_wsl_v1.py`：真实 run v10 的成功、失败，以及篡改 boundary 规则 | WSL，服务器同款 Python 3.9.25 | 3/3 PASS | `d0b261a9…` |
| `test_worker_to_acceptance_wsl_v1.py`：真实 worker 输出 → 验收函数 | WSL | 3/3 PASS | `f2825a9b…` |
| `test_remote_failure_evidence_wsl_v1.py`：remote v10 的失败证据收集 | WSL（Linux 文件语义） | 7/7 PASS | `0afc79dc…` |
| `test_stabilized_chain_v1.py`：真实 stage v12 preflight；真实 v16 gate/runner；policy 副本；只注入 SSH Popen（13 次） | Windows Python 3.9.13 | PASS | `T18b/RESULTS.json` `2f0039da…` |

对抗用例（每条都在上表的测试中运行过）：

- **stage v12 preflight：**
  - raw 和 output_only 正例通过，均未读数组、未用 GPU；
  - 换成旧预注册 `b321a1e4` 被拒；
  - stage 参数与 spec 不一致被拒。
- **计划：** output_only 指向旧的 raw 条目，被拒。
- **policy 冲突：** 在未修改的 live policy 副本上，历史 raw 仍是 LAUNCHED，open 被拒。
- **批准范围：**
  - 缺少 unknown-process 范围，launch open 被拒；
  - 缺少新的 LOG_SCOPE，readback open 被拒。
- **前置条件：**
  - raw 尚未运行时，output_only open 被拒；
  - raw 以 WATCHDOG_KILLED 告终时，output_only open 被拒；
  - raw COMPLETE 之后，output_only 正常启动并完成回读。
- **supervisor 成功验收**（两个 stage 都测）：
  - 缺少曲线、曲线被篡改、曲线中的 checkpoint SHA 不等于最终 checkpoint、stage 不符，四种情况都被拒；
  - 曲线不计入 artifact_bytes。
- **成功回读：**
  - 曲线被篡改、缺少曲线、日志等长篡改，都得到 READBACK_FAILED，且 reconcile 被拒；
  - 正例记录 `prefix_curve_sha256`，曲线写入 RETURNED，reconcile 后占用释放。
- **失败回读**（WATCHDOG_KILLED）：
  - 有效证据，以及曲线落后失败记录 1 个验证点，标为 `FAILURE_PREFIX_EVIDENCE`；
  - attempt 不符，或曲线落后 2 个验证点，标为 `..._INVALID`，但仍能 reconcile；
  - 曲线超出上限，得到 READBACK_FAILED。
- **remote v10（Linux）：**
  - 三类文件都在上限内时全部收集；
  - 超出返回上限时按"日志 → 失败记录 → 曲线"的顺序丢弃，全部丢弃后仍超出则拒绝；
  - 曲线是符号链接，或 prefix 目录是符号链接，都不跟随，其他文件照常收集；
  - 失败记录超过 16 MiB 时跳过；
  - 结果为 COMPLETE 时不收集失败证据；
  - launch 遇到 stage=codec-1，在写任何东西之前就拒绝。
- **worker → 验收：**
  - identity 的 7 个字段，以及 checkpoint SHA、预注册、曲线字节，任一被改都会被拒；
  - 失败记录的状态被篡改、曲线落后 2 个验证点、attempt 不符，都被拒。

## 5. 第二次复审遗留 blocking 的处理

1. **失败记账覆盖整个生命周期：** 已在 trainer v5 中修复（复审后的本地修复，本包首次随部署一起送审）。
2. **失败时保留事件明细；SIGKILL 由部署链兜底：**
   - 失败回读会回传最后一次提交的前缀曲线、失败记录（如果有）和重缩放日志；
   - 被 SIGKILL 时没有失败记录，"最后已知的更新步"只能精确到最后一个验证点（每 960 步一个）。这一点如实记为限制，没有补救机制。
3. **认证与部署接线：** boundary、run、stage、supervisor、readback 都已改好；三个回调都由 run v10 传入；两个 stage 的 q、seed、lr、codec、H、节奏、预注册和 attempt 都由 `expected_identity` 与 `validate_curve` 核对。
   - **未完成：** 由两条曲线计算 U 的冻结工具不在本包，属于下一步。它必须从 policy 中已登记的 `prefix_curve_sha256` 读取两臂曲线，再调用 `candidate_u`。

## 6. 已知限制

- 所有训练测试都只在 CPU 上用 TinyModel 运行，不等于 GPU 上的真实轨迹。
- watchdog 提前退出的问题本版没有改动。
- 前缀 checkpoint 只留在服务器上，最多 93,323,264 字节，不回传。
- 本地 RETURNED 写入失败（例如路径过长）时，runner 会记为 READBACK_FAILED，但服务器状态不受影响。
- 早先两次失败的测试运行留下了 `test-evidence/SC_*` 目录，予以保留，不作为证据。

## 7. 请复审者重点看

1. 合并成一条链之后，`validate_plan`、`action_stage`、`task_config`、`dependencies` 和 `registered_raw_terminal` 的 stage 绑定是否严密。
2. 成功范围和失败可选证据的上限、丢弃顺序，以及"校验不过的证据不影响终态"这个做法是否合理。
3. `expected_identity` 的 codec 规则与 run v10 是否完全一致。
4. 共享 bundle 的做法有没有漏掉什么。
5. trainer v5 中按选项 A 并入的修复（失败记账、`ordinary_clip_count`、`.pending` 和孤儿 checkpoint 的清理）。
