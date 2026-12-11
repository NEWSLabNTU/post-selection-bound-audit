# 部署链第一次复审后的修复 · 跨家族重审请求（ARIS 规则下唯一一次重审）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`，未改动
- **上一轮复审：** `API_DEPLOY_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（`cf3e4e36…`），结论保持 hold，3 项 blocking
- **核实记录：** `DEPLOY_REVIEW1_VERIFICATION_V1.md`，3 项 blocking 均属实
- **实现者：** Claude Opus 5.5
- **用户批准：** 按 3 条修复方案执行（"Fix with this plan"）
- **本包范围：** 只改本地代码、测试和 DRAFT。没有服务器动作，真实 policy 未改，hold 有效。

## 1. Blocking 修复

### B1 前缀存储上限现在真正执行

- **`formal_prefix_artifacts_v2.py`：** 整个前缀目录受 `storage_cap(cap_bytes)` 约束，即 2 × cap + 1 MiB（曲线）+ 16 MiB（失败记录）。
  - 每次写 checkpoint、曲线或失败记录**之前**，先检查"当前目录占用（包括残留的 pending 文件）+ 新字节数"是否超限，所以替换过程中的峰值也受约束，而不只是最终大小。
  - 超限时在写入前就拒绝，已提交的前缀保持可读。
  - 失败记录单独设 16 MiB 上限。
  - 非有限浮点写成 `"NaN"`、`"+inf"`、`"-inf"`，保证失败记录总能序列化。
- **`formal_training_run_v11.py`：** 失败记录不再重复完整的重缩放事件，改为引用已逐条 fsync 的日志，字段是 `{name, count, bytes, sha256, events_match_log}`。
  - 删掉了原来事后统计目录大小的检查。
  - H=19200 时的完整失败历史实测为 1,505,273 字节，在 16 MiB 之内。
- **存储上限的数值：** 110,100,480 字节，由 output_bytes = 46,137,344 算出。
  - `stabilization_artifacts_v2.storage_scope()` 生成对应的原文。
  - common v17 要求 task-launch 的批准文本中逐字包含这段原文，缺少就拒绝 open（有测试）。
  - WSL 测试断言两端公式结果相等。

### B2 worker 收尾阶段的失败记账

- run v11 在 `train_s6` 返回之后，用一个 `try/except BaseException` 包住其余全部步骤：日志一致性检查、`read_prefix`、截止时间检查、`recheck`、checkpoint 序列化与比对、provenance 写出与输出预算检查、写文件。
- 其中任何一步失败，都会按完成后的历史写入 `phase="worker_finalization"` 的失败记录，然后重新抛出原异常。写记录本身出错时，只打印到 stderr，不掩盖原异常。
- 训练开始前 worker 自身的失败（加载数据、加载 codec、GPU post_load 观测）发生在输出目录创建之前，所以不会有失败记录，错误由 stderr 和终态带回。这与之前的行为一致。
- **测试：** 用真实 run v11 注入 4 种故障，每一种都留下有效的失败记录，可被 artifacts v2 校验，且 losses 40 行、validations 20 个。
  - 训练后的截止时间
  - `recheck`
  - 输出预算超限
  - 写 provenance 失败

### B3 失败证据的校验收紧

`stabilization_artifacts_v2.validate_prefix_failure(curve, record, log, …)` 做以下检查：

- **字段：** 失败记录的字段集合必须精确相等，多一个或少一个都拒绝。
- **loss 行：** 每行恰好包含 update、loss、learning_rate_used、beta1_used，数值有限，update 依次为 1..last。
- **验证进度：**
  - 验证点的个数必须等于 last // interval；如果是在验证进行中失败，允许少 1 个。
  - 只有最后一个验证点、且只在 training 阶段，允许是非有限的标记值。
- **阶段与进度一致：** setup 和 FLOPs 测量阶段必须是 0 步；两个收尾阶段必须已完成全部更新，且有 20 个验证点。
- **其余字段：** ordinary_clip_count、accounting、计时，以及日志引用（条数、字节、SHA 一致，`events_match_log` 为 True）都要校验。
- **日志：** 回传的日志必须与失败记录中的引用逐字节一致。事件的步数不得超过 min(H, last + 1)，其中 +1 是正在进行的那一步。
  - 没有失败记录时（例如被 kill），只校验完整行，末尾不完整的行记为 `partial_tail_bytes`。
  - 日志条数不得少于已提交曲线中的 `rescaled_count`。
- 原来的矛盾夹具（事件在第 9560 步，最后完成第 4801 步）改为负例，结果是 `..._INVALID`；正例改用第 100 步的事件。
- 校验不过的证据只标为 INVALID，不改变已认证的终态（复审已认可这一点）。

## 2. Non-blocking 的处理

1. **成功时交叉核对计数：** 曲线中的 `rescaled_count` 和 `ordinary_clip_count` 必须与 result 一致。
2. **超限行为分两种：** 服务器上的可选文件超限时，在收集阶段跳过；回传 wire 中的超限产物，在本地验收时失败。这一区别已写入 remote v11 的文档字符串。
3. **U 冻结工具与 raw 失败的后果：**
   - 不在本包；
   - raw 失败时，本链会在 output_only 之前停下，不支持所有"两条前缀"的恢复情形；
   - 后续的 U 工具须单独复审，并且要区分成功曲线（顶层的 `prefix_curve_sha256`）和失败曲线（`prefix_evidence`）这两种存放位置。
4. **证据范围：** 仍只有 CPU 加 TinyModel，没有改变。

## 3. 文件与派生

- **派生脚本：** `derive_fix1_layer_v1.py` 生成以下文件，每处替换都断言恰好匹配一次：
  - prefix v2、run v11、boundary v11、calibration v10、stage v13；
  - 链：supervisor v10、remote v11、training_accept v5、accept v10、common/gate/runner v17。
- **对照 diff：** `REVIEW_PACKAGE_FIX1_V1/diffs/` 是每个文件相对第一轮送审版本的统一 diff。
- **草案：** `prepare_stabilized_deploy_v2.py` 生成 `DEPLOY_DRAFTS_V2/MANIFEST_V1.json`（`cae135b6…`）。

| 文件 | SHA-256 |
|---|---|
| `formal_prefix_artifacts_v2.py` | `55c8fd3f…` |
| `formal_training_run_v11.py` | `63ac0f72…` |
| `formal_training_boundary_v11.py` / `formal_calibration_run_v10.py` / `a4_remote_stage_v13.py` | `74a8132b…` / `7e6644f6…` / `d5099bf8…` |
| `stabilization_artifacts_v2.py` | `0c109611…` |
| supervisor v10 / remote v11 / training_accept v5 / accept v10 | `f2fd6b6d…` / `b327506d…` / `27f7fdf9…` / `bfbbc164…` |
| common / gate / runner v17 | `8a38cf40…` / `97b00145…` / `4e449a6a…` |

## 4. 测试（全部 PASS）

| 测试 | 环境 | 证据 SHA |
|---|---|---|
| `test_fix1_worker_wsl_v1.py`：B1 的峰值占用、写入前拒绝、中断提交后再写失败记录、H=19200 历史的大小、NaN 标记；B2 的 4 种故障；B3 的真实失败输出与 10 种矛盾篡改 | WSL Python 3.9.25 | `57901449…` |
| `test_worker_to_acceptance_wsl_v2.py`：真实 worker 的成功与失败输出，交给 artifacts v2 校验（raw 带 codec pin） | WSL | `1ad4e5f4…` |
| `test_remote_failure_evidence_wsl_v2.py`：remote v11 收集失败证据 | WSL | `0afc79dc…` |
| `test_stabilized_chain_v2.py`：真实 stage v13 preflight，真实 v17 gate/runner，policy 副本，只注入 SSH Popen（15 次） | Windows Python 3.9.13 | `Te88/RESULTS.json` `51c9a279…` |

第 1 行中 B3 的 10 种篡改分别是：
- 未来步的事件；
- 缺少 worker_seconds、缺少 ordinary_clip_count、缺少 accounting；
- loss 行不完整；
- 验证进度不符；
- 阶段与进度不符；
- `events_match_log` 为假；
- 日志与引用不一致；
- 末尾不完整的日志行（应被接受）。

全链测试相对上一轮新增：
- launch 缺少存储范围原文时被拒；
- 失败回读里，未来步事件得到 INVALID；
- 没有失败记录、日志末尾不完整时，判为有效，并报告 `partial_tail_bytes`=10。

上一轮的全部对抗用例照常运行，并且都通过。

## 5. 请重审者核对

1. B1：所有写入路径的峰值是否都受约束。
2. B2：异常边界是否覆盖了 `train_s6` 返回后的每一步。
3. B3：校验是否与 run v11 实际写出的记录完全一致，有没有新的误拒或漏拒。
4. 本轮修复有没有破坏上一轮已确认正确的部分。
