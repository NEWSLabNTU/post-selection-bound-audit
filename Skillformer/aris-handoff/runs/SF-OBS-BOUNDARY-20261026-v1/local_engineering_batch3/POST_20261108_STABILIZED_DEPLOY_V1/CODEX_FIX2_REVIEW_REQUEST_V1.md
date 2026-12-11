# 交给 Codex：部署链第二次修复的跨家族复审（只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`
- **实现者：** Claude Opus 5.5。复审者须是 Codex（GPT 家族），即已知的跨家族复审。
- **用户决定（原话）：** "Fix, Codex reviews"。重审仍有 2 项 blocking；用户选择修复后交 Codex 复审，不再发第三次 API 复审。
- **你只做复审：**
  - 不连接服务器，不改 policy、预注册或合同，不修改任何已交付文件；
  - 可以在 WSL 中用服务器同款 env（`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`）在本地重跑测试；
  - 唯一允许写入的是下面指定的复审结论文件。

## 请先读

1. `API_DEPLOY_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`：上一轮重审原文，2 项 blocking 和 4 项 non-blocking。
2. `DEPLOY_REVIEW2_VERIFICATION_V1.md`：Claude 的核实，确认各项意见属实。
3. `DEPLOYMENT_FIX1_REVIEW_REQUEST_V1.md` 和 `DEPLOYMENT_REVIEW_REQUEST_V1.md`：整条部署链的背景。
4. 本目录的派生脚本 `derive_fix2_layer_v1.py`；`REVIEW_PACKAGE_FIX2_V1/diffs/` 是每个文件相对重审送审版本的 diff。

## 本轮修复

### B3：失败证据的内部一致性（`stabilization_artifacts_v3.py`，`8868a3de…`）

- **计数一致：** 曲线的 `rescaled_count` 和 `ordinary_clip_count` 都不得超过失败记录中的对应值，有没有日志都要检查。
- **按时间核对日志：** 只要日志被回传、且曲线存在，曲线最后一个验证点及之前的事件条数必须恰好等于曲线的 `rescaled_count`。
- **计数上界：** 两个裁剪计数之和不超过已达到的进度。失败记录用 min(H, last + 1)；曲线用它最后一个验证点。
- **accounting：** 必须符合 trainer v5 的精确结构：`measure_flops` 的 6 个键，收尾后再加 `actual_updates` 和 `training_flops_proxy`，并且数值自洽。
- **各阶段可用的字段：**
  - setup：accounting 与训练耗时都必须为空；
  - FLOPs 测量阶段：只允许已测得的那部分；
  - 训练开始之后：accounting 和训练耗时必须存在；
  - `worker_finalization` 和 `parent_acceptance`：accounting 必须是收尾后的完整版本，`job_seconds` 为空（因为不是 trainer 写的记录）。
- **非有限的验证值：** 只允许出现在被评估的那一步，即 `update == last_completed_update`。

### B2：父进程验收阶段（`formal_training_run_v12.py`，`7e29243b…`；`formal_prefix_artifacts_v3.py`，`0f2e4005…`）

- **回执算进 worker 的预算。** `completion_receipt()` 这一个函数同时供 worker 和父进程使用，worker 在预算里计入完全相同的回执字节，所以父进程不会再因为字节数拒绝一个 worker 已接受的候选。
- **父进程失败也写记录。** `accept_candidate` 中任何失败（预算、截止时间、回执写入）都会通过 `PrefixWriter.attach()`，在已有的前缀目录中写入 `parent_acceptance` 失败记录。内容取自 worker 的 provenance，同样受上限约束；只写一次，不覆盖已有记录。
- **non-blocking 1：** 写失败记录本身出错时，改为捕获 `BaseException` 并打印，原异常照常抛出。

### 同类缺口的推广（自查新增，复审未直接提出）

worker 写完 provenance 之后，stage 或 supervisor 层面的任何失败同样会丢失已完成的历史。为此：

- remote v12 在任务失败时，额外把 `training/provenance.json` 作为可选证据回传。上限为 min(44 MiB, output_bytes)；超出返回上限时，排在日志之后丢弃。
- accept v11 用 `validate_failure_provenance` 单独校验：canonical 格式、attempt、training_request、预注册、完整的 loss 和验证、计数、收尾后的 accounting。
- 结果写在 `prefix_evidence.failure_provenance` 下；无效时只标为 INVALID，不影响终态。

### 其余 non-blocking

- 测试改为直接断言常量 110100480。
- 存储原文改为说明：前缀 checkpoint 从不回传；曲线和失败记录只作为经批准的回读证据回传。

### 版本级联

boundary v12、calibration v11、stage v14（只改闭包名称和 SHA）；链升到 v18（supervisor v11、remote v12、training_accept v6、accept v11、common/gate/runner v18）；草案为 `DEPLOY_DRAFTS_V3/MANIFEST_V1.json`（`96d2d15f…`）。

## 测试（Claude 已运行，全部 PASS；请自行重跑核对）

| 测试 | 证据 |
|---|---|
| `test_fix2_worker_wsl_v1.py`（WSL，11 项） | `test-evidence/WSL_fix2_worker_wsl_v1_FIX2.json`（`254c0ce7…`） |
| `test_worker_to_acceptance_wsl_v3.py`（WSL，3 项） | `test-evidence/WSL_worker_to_acceptance_wsl_v3_FIX2.json`（`56a24c43…`） |
| `test_remote_failure_evidence_wsl_v3.py`（WSL，8 项） | `test-evidence/WSL_remote_failure_evidence_wsl_v3_FIX2.json`（`a947c912…`） |
| `test_stabilized_chain_v3.py`（Windows：真实 gate/runner，policy 副本，只注入 SSH Popen） | `test-evidence/T073/RESULTS.json`（`14ff747d…`） |

重审提出的负例都已加入：
- 曲线计数高于失败记录（分有日志和无日志两种）；
- 曲线的普通裁剪数高于失败记录；
- 唯一的事件被移到曲线之后，而曲线已把它计入；
- 训练阶段 accounting 为空或缺失；
- 普通裁剪数超出进度；
- 非有限值出现在最后完成的步之前；
- 训练开始后缺少训练耗时；
- trainer 阶段缺少 `job_seconds`；
- 收尾阶段 accounting 不完整，或 `job_seconds` 被错误填写。

另外加入了三类测试：
- **正例：** 正在进行的那一步上的事件；在失败那一步出现的非有限验证值；中断的评估。
- **父进程：**
  - 回执预算由 worker 拦下；
  - 回执写入失败、父进程截止时间、父进程预算三种故障，都留下 `parent_acceptance` 记录，且没有 completion；
  - 正常成功时不留失败记录。
- **failure provenance：** 正例；5 种篡改加 1 种非 canonical 格式都被拒；回读侧的有效与无效两种情形；remote 的丢弃顺序。

## 请按 ARIS Phase 2.5 的标准复审

1. 代码是否正确实现了所述方法和预注册。
2. 计划中的超参数和限额是否都体现在代码里。
3. 是否存在逻辑错误：损失、数据划分、评估遗漏、泄漏、指标错配。
4. 评估指标是否对真值计算，而不是对另一个模型的输出。
5. seed、结果路径、日志与失败处理是否足以支持可复现的实验。

范围限制与 Phase 2.5 原文相同：
- 不提出 SHA 或指纹绑定方案；
- 不提出没有当前缺陷作为依据的投机性机制；
- 只关注本仓库实际会出现的情况；
- 认为正确的地方请直接说明，不要为了有意见而硬找问题。

会执行远端命令的代码（remote、runner）按严格的信任边界标准审查。

## 输出

请写入 `CODEX_FIX2_REVIEW_RESPONSE_V1.md`（新文件，`x` 模式）。内容包括：

- 第一行为 `VERDICT: PASS` 或 `VERDICT: BLOCK`；
- **BLOCKING**：每一条给出文件、位置、可复现路径；
- **NON-BLOCKING**；
- **你实际重跑过的测试及结果**；
- **复审者身份**：Codex / GPT 家族，即已知跨家族。

按 ARIS 规则，复审分数不解锁任何服务器动作；之后的 upload、launch、readback 每一步都须用户单独批准。
