# 交给 Codex：部署链第三次修复的跨家族复审（只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`，未改动
- **上一轮：** `CODEX_FIX2_REVIEW_RESPONSE_V1.md`（`86297d66…`），BLOCK，3 项；Claude 核实为全部属实（`CODEX_FIX2_VERIFICATION_V1.md`）。
- **用户决定（原话）：** "按照你的建議來，但是記住，你作為的我的科研合夥人，你必須獨立思考，實事求是，細緻負責。" 即：补全 provenance 回传（不撤回），修复在途事件问题，修完后交 Codex 复审。
- **实现者：** Claude Opus 5.5。
- **只读要求：** 不连接服务器，不改 policy、预注册或合同，不修改任何已交付文件。可以在 WSL 本地重跑测试。唯一允许的写入是 `CODEX_FIX3_REVIEW_RESPONSE_V1.md`。

## 1. 先说清楚：问题出在哪里

上一轮 3 项 blocking 中，B1 和 B2 都出自 Claude 在 fix2 中自行加入的 provenance 回传：
- 回读的批准范围没有覆盖它；
- 校验的深度远不及成功路径。

B3 是失败证据模型本身漏掉了一种合法状态：事件已进入内存，但还没写入日志。

本轮的做法是先把整个证据模型重新推一遍，再改代码。推导结果见第 2 节。

## 2. 失败证据模型（Claude 的独立推导）

### 2.1 失败时服务器上可能存在的证据

| 证据 | 何时存在 | 是否回传 |
|---|---|---|
| 日志 `gradient_norm_rescaled.jsonl` | 至少有一个事件开始写入。末尾可能有半行：在被 kill 或写入失败时 | 可选，上限 44 MiB |
| 曲线 `prefix/prefix_curve.json` | 第一个验证点提交之后 | 可选，上限 1 MiB |
| 前缀 checkpoint | 与曲线同时存在 | 不回传，只回传曲线里记录的 SHA |
| 失败记录 `prefix/failure_record.json` | Python 层的失败处理执行了：trainer 各阶段、worker 收尾、父进程验收 | 可选，上限 16 MiB |
| provenance `provenance.json` | worker 已完整跑完，provenance 是它最后写出的文件 | 可选，上限 min(44 MiB, output_bytes)。本轮已列入 LOG_SCOPE |

### 2.2 两两之间必须成立的关系

只要两件证据同时被回传，就要校验它们之间的关系：

- **曲线与失败记录：**
  - 曲线的验证点是失败记录验证点的前缀；
  - 曲线最多落后 1 个点，即那次被中断的提交；
  - 曲线的两个计数不超过失败记录中的对应值。
- **曲线与日志：** 步号不超过曲线最后一个验证点的事件条数，必须正好等于曲线的 `rescaled_count`。
- **失败记录与日志：**
  - 失败记录中的日志引用写明：已 fsync 的字节和条数（`complete_bytes`、`count`），以及整个文件的字节数和 SHA；
  - 末尾半行只能是 `unlogged_event` 序列化结果的前缀；
  - `rescaled_count = count + [存在 unlogged_event]`；
  - `unlogged_event` 只能出现在训练阶段，步号等于 last + 1，并通过完整的事件校验。
- **provenance 与曲线：** worker 已跑完，所以曲线必须是最终曲线：与 provenance 中的 pin 逐字节一致，验证点、最佳步和计数都相等，checkpoint 元数据也一致。
- **provenance 与失败记录：**
  - 两者能共存，只能是 worker 收尾阶段或父进程验收阶段的失败记录；
  - 此时失败记录中的历史（loss、验证点、两个计数、accounting、训练耗时）必须与 provenance 完全相等，且没有在途事件。
- **provenance 与日志：** 日志必须逐字节等于 provenance 事件列表的序列化结果。

### 2.3 合法的在途状态（内存中已有、尚未持久化的东西）

逐项排查 trainer v5 的执行顺序：

- **验证点：** 先加入内存，再提交曲线。所以曲线最多落后 1 个点，已处理。
- **重缩放事件：** 先加入内存（trainer 第 147 行），再调用 `record_rescaled`，在写入前就可能因截止时间、预算或写入失败而中断。分两种情况：
  - 完全没写入：`unlogged_event`；
  - 写入到一半：末尾半行，必须是该事件序列化结果的前缀。
  这正是上一轮的 B3。本轮新增了"写入一半"的情形，这是 Codex 没有直接提出、由推导得出的。
- **普通裁剪计数：** 可能包含正在进行的那一步，上界 last + 1 已覆盖。
- **loss 行：** 在 optimizer 更新之后才加入，不存在在途状态。

### 2.4 判定原则

- 每件证据先单独校验，再与其他每件交叉校验。
- 合法的在途状态予以接受。
- 其他任何不一致，都判整组证据无效：既然互相矛盾，就无法知道哪一件是对的。
- 无效证据只标为 INVALID，原始字节保留，永远不改变已认证的终态。

## 3. 修复对应（`derive_fix3_layer_v1.py`；diff 见 `REVIEW_PACKAGE_FIX3_V1/diffs/`）

- **上一轮 B1：** `LOG_SCOPE` 的原文明确列入 `training/provenance.json`；common v19 要求 readback 的批准文本逐字包含它。旧版原文（没有 provenance）会被拒，有测试。
- **上一轮 B2：**
  - `_provenance()` 的校验深度与成功路径相同：
    - 身份：attempt、training_request、codec_asset、预注册、schema、status；
    - `validate_curve`：20 个有限的验证点、最早最小值、head/q/seed/lr、batch、精度、调度器步数；
    - loss 行：恰好 4 个键、数值有限、步号连续；
    - 事件列表：按事件规则逐条校验，且与 provenance 自己的日志 pin 一致；
    - 计数上界；
    - 收尾后的 accounting；
    - 训练耗时；
    - 前缀 pin：checkpoint SHA 等于 provenance 的 checkpoint SHA，名称对应最佳步。
  - provenance 不再单独判定，而是并入同一个验证函数，参与第 2.2 节的全部交叉校验。
- **上一轮 B3：**
  - run v13 的 `bounded_failure` 记录 `complete_bytes`、`count` 和 `unlogged_event`，并在文件存在时就读取它。v12 只在 count>0 时才读，首次写入就失败时会漏掉已写出的部分字节，这是本轮自查发现的另一处问题。
  - 验收端按第 2.2 节的规则校验。
- **新文件 SHA：**
  - `stabilization_artifacts_v4.py` `5fde4ffc…`
  - `formal_training_run_v13.py` `a13d0464…`
  - boundary v13 `5ed5650c…`
  - calibration v12 `c20fe6a4…`
  - stage v15 `93a8d023…`
  - supervisor v12 `f65548df…`
  - remote v13 `c42a5d13…`
  - training_accept v7 `956e7757…`
  - accept v12 `90f28bec…`
  - common/gate/runner v19：`1f375931…` / `0696babd…` / `72791b01…`
  - prefix 沿用 v3（`0f2e4005…`）
  - 草案 `DEPLOY_DRAFTS_V4/MANIFEST_V1.json`（`25a82537…`）

## 4. 测试（全部 PASS；请自行重跑核对）

| 测试 | 证据 |
|---|---|
| `test_fix3_worker_wsl_v1.py`（WSL，14 项） | `test-evidence/WSL_fix3_worker_wsl_v1_FIX3.json`（`b726adef…`） |
| `test_worker_to_acceptance_wsl_v4.py`（WSL，3 项） | `test-evidence/WSL_worker_to_acceptance_wsl_v4_FIX3.json`（`b46cb13e…`） |
| `test_remote_failure_evidence_wsl_v4.py`（WSL，8 项） | `test-evidence/WSL_remote_failure_evidence_wsl_v4_FIX3.json`（`a947c912…`） |
| `test_stabilized_chain_v4.py`（Windows，真实 gate/runner，policy 副本，只注入 SSH Popen） | `test-evidence/T974/RESULTS.json`（`f005ca86…`） |

本轮新增的用例：

- **在途事件（上一轮 B3 的原路径，用真实 worker）：**
  - 第 2 步验证点已提交；第 3 步发生溢出，截止时间在 `record_rescaled` 写入之前触发。验收结果为有效。
  - 4 种篡改被拒：在途事件步号越界、缺少计数、出现在训练之后、日志声称已写入该事件。
- **写入一半（用真实 worker）：** 第 3 步的事件只写了半行就失败，判为有效；半行换成不是该事件前缀的字节后被拒。
- **provenance：**
  - 真实成功产生的 provenance，加上曲线和日志，判为有效；
  - Codex 的 4 个探针全部被拒：删除 loss、V0 改为 "NaN"、best_update 改为 999、事件步号改为 999（分别测了重新计算 pin 和不重新计算 pin 两种情况）；
  - 另外 3 种篡改被拒：best_V0 不符、codec_asset 不符、缺少训练耗时；
  - 曲线与 provenance 不符、日志与 provenance 不符，被拒；
  - trainer 阶段的失败记录与 provenance 共存，被拒。
- **provenance 写出后的失败（用真实 worker）：** worker 收尾阶段的失败记录与 provenance 共存，判为有效；把其中一行 loss 改掉后被拒。
- **父进程三种故障：** 现在连同 provenance 一起做联合校验，均有效。
- **回读范围：** 旧版 LOG_SCOPE 原文被拒。

此前各轮的对抗用例全部重跑，均通过。

## 5. 已知限制（如实列出）

- 仍然只有 CPU 加 TinyModel，没有真实 GPU 轨迹。
- 被 SIGKILL 时没有失败记录，最后已知的进度只能精确到最后一个验证点。
- U 冻结工具未实现。
- raw 失败时，本链不会继续跑 output_only。

## 6. 请按 ARIS Phase 2.5 复审

审查标准、范围限制、输出格式与上一轮请求（`CODEX_FIX2_REVIEW_REQUEST_V1.md` 第"请按 ARIS Phase 2.5 的标准复审"及"输出"两节）相同，结论写入 `CODEX_FIX3_REVIEW_RESPONSE_V1.md`：

- 第一行为 `VERDICT: PASS` 或 `VERDICT: BLOCK`；
- **BLOCKING**：每条附文件、位置、可复现路径；
- **NON-BLOCKING**；
- **你实际重跑过的测试**；
- **复审者身份**。

特别请核对第 2 节的模型：有没有遗漏的证据组合、错误的约束（会误拒合法状态，或漏拒矛盾），以及代码是否与模型一致。

复审结论不解锁任何服务器动作。
