# 交给 Codex：部署链第四次修复的跨家族复审（只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`，未改动
- **上一轮：** `CODEX_FIX3_REVIEW_RESPONSE_V1.md`（`cc9d114d…`），BLOCK，4 项；Claude 核实为全部属实，并归为三类（`CODEX_FIX3_VERIFICATION_V1.md`）。
- **用户决定（原话）：** "Fix + propose rule"，记录见 `USER_FIX4_DECISION_VERBATIM_20261108_V1.md`（`64f5eb88…`）。
- **实现者：** Claude Opus 5.5。
- **只读要求：** 不连接服务器，不改 policy、预注册或合同，不修改任何已交付文件。可以在 WSL 本地重跑测试。唯一允许的写入是 `CODEX_FIX4_REVIEW_RESPONSE_V1.md`。

## 1. 本轮起使用的分级原则（用户本人采用，不是作者自定）

> 如果问题**只影响本地对可选失败证据的标签**（原始字节已保存在 RETURNED 目录、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 **NON-BLOCKING**，在部署之后通过离线重新判定修复。服务器端生产者的问题、授权范围问题、成功验收与终态问题，仍按 **BLOCKING** 处理。

请按此原则分级。拿不准是否属于"只影响标签"时，请写明理由，由用户裁定。

## 2. 按类修复（`derive_fix4_layer_v1.py`；diff 见 `REVIEW_PACKAGE_FIX4_V1/diffs/`）

### A 类：原子发布（上一轮 B2）

`formal_training_run_v14.py`（`9982e00e…`）改用 prefix v3 已有的 `_atomic_write` 发布 `checkpoint.pt` 和 `provenance.json`：先写 pending 文件，fsync，`os.replace`，再对目录做 fsync。整个系统只保留这一份实现。最终文件名下不会再出现半个文件；写入失败时，pending 文件会被删除。日志本身就是逐条追加的格式，它的末尾半行由证据模型处理。

### B 类：对缺席证据的多个声明必须一致（上一轮 B1、B3）

`stabilization_artifacts_v5.py`（`65a2c8ef…`）：

- **空日志：** 空日志文件和"没有日志文件"携带同一个声明（无字节）。比对时，空内容对应的 SHA 一律视为 None。
- **失败记录与 provenance 互相比对：** 两者同时存在时，即使日志没有回传，失败记录中日志引用的条数、字节数和 SHA，也要与 provenance 事件列表重建出的日志一致。
- **事件列表的来源：** 有日志时用日志的完整行；没有日志时用 provenance 的事件列表。曲线"某个验证点之前的事件条数"这一声明，与这份列表比对。
- **pin 单独校验：** provenance 的曲线 pin 必须恰好包含 name、bytes（0 < bytes ≤ 1 MiB）和 sha256（64 位十六进制）；checkpoint pin 必须恰好包含 name、sha256、bytes > 0 和 best_update，并且与 provenance 的 checkpoint SHA 和最佳步一致。

### C 类：进度增量（上一轮 B4）

设曲线停在第 b 步，失败记录停在第 L 步：

- 两个计数的增量都 ≥ 0，且增量之和 ≤ min(H, L+1) − b；
- 曲线落后 1 个点，只允许在训练阶段，并且失败记录最后一个验证点必须就在第 L 步，也就是那个验证点自身的提交失败；
- 在收尾类阶段，L = H，所以增量必为 0，曲线必须完整。

### non-blocking

- 模型说明补上了"整行已写出但 fsync 失败"这种合法的末尾情形；
- accept v13 过时的文档字符串已更正。

### 版本级联

boundary v14、calibration v13、stage v16，以及链 v20：supervisor v13、remote v14、training_accept v8、accept v13、common/gate/runner v20。草案为 `DEPLOY_DRAFTS_V5/MANIFEST_V1.json`（`83153e31…`）。

## 3. 测试中发现并修正的两处问题（如实列出）

1. **全链测试中有一个不可能的夹具。** `lag_one` 写的是"最后完成第 4801 步、曲线落后 1 个点"；而按模型，落后只可能发生在验证点自身的提交失败时，此时最后完成的应是第 4800 步。fix3 的规则太宽，没有暴露这一点；C 类规则把它拒了。夹具已改为 4800。
2. **一个时序相关的不稳定测试**，从 fix2 起就存在。`test_receipt_counted_by_worker` 用两次运行的产物大小推算预算，而 provenance 中的计时浮点数会让两次长度不同，偶尔失败（本轮复现过一次）。已改为确定性写法：把回执替换成一个本身就超过剩余预算的字节串。修改后连续重复运行 3 次加正式取证运行 1 次，全部通过。

## 4. 测试（全部 PASS；请自行重跑核对）

| 测试 | 证据 |
|---|---|
| `test_fix4_worker_wsl_v1.py`（WSL，18 项） | `test-evidence/WSL_fix4_worker_wsl_v1_FIX4.json`（`3749011c…`） |
| `test_worker_to_acceptance_wsl_v5.py`（WSL，3 项） | `test-evidence/WSL_worker_to_acceptance_wsl_v5_FIX4.json`（`eb5fd700…`） |
| `test_remote_failure_evidence_wsl_v5.py`（WSL，8 项） | `test-evidence/WSL_remote_failure_evidence_wsl_v5_FIX4.json`（`a947c912…`） |
| `test_stabilized_chain_v5.py`（Windows，真实 gate/runner，policy 副本，只注入 SSH Popen） | `test-evidence/T5ff/RESULTS.json`（`e2226393…`） |

本轮新增的用例，均用真实 worker：

- **A 类：** pending provenance 只写了一半就失败。最终文件不存在，pending 文件已删除，checkpoint 完整；worker 收尾阶段的失败记录有效。
- **B 类：**
  - 日志文件已创建、但第一次写入一个字节都没写出：带空日志和不带日志两种情况都判为有效；
  - 日志省略时，把失败记录的日志 SHA 改成全零，仍被拒，因为它与 provenance 不一致；
  - provenance 的曲线 pin 只剩 name、checkpoint pin 缺 bytes、曲线 pin 的 SHA 非法，三种情况都被拒。
- **C 类：**
  - 曲线之后只尝试了 1 步，却多出 2 次裁剪：被拒；
  - 训练中、在失败那一步落后 1 个点：有效；
  - 失败发生在验证点之后的那一步，曲线却落后：被拒；
  - 收尾阶段曲线缺最后一个验证点：被拒。

此前各轮的对抗用例全部重跑，均通过。

## 5. 已知限制

- 仍然只有 CPU 加 TinyModel；
- 被 SIGKILL 时，最后已知的进度只能精确到最后一个验证点；
- U 冻结工具未实现；
- raw 失败时，本链不会继续跑 output_only。

## 6. 请按 ARIS Phase 2.5 复审

审查标准与范围限制同 `CODEX_FIX2_REVIEW_REQUEST_V1.md`，并采用第 1 节的分级原则。结论写入 `CODEX_FIX4_REVIEW_RESPONSE_V1.md`：

- 第一行为 `VERDICT: PASS` 或 `VERDICT: BLOCK`；
- **BLOCKING**：每条附文件、位置、可复现路径，并说明为何不属于"只影响标签"；
- **NON-BLOCKING**：标签类问题请注明可以离线修复；
- **你实际重跑过的测试**；
- **复审者身份**（注明是否 fresh 会话）。

复审结论不解锁任何服务器动作。
