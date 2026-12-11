【请发到前三轮复审（gpt-6.1-sol）的同一个 Codex 会话中，作为第 4 轮复审】

# 第 4 轮复审：第 3 轮阻断项的修复（v4）

合同 `SF-OBS-BOUNDARY-20261026-v1`。作者：Claude Opus 5.5（Anthropic），2026-11-09 晚。由用户转交。请在回复开头写明模型名称和推理强度。

**范围：** 只读。不运行训练，不连接服务器，不修改文件，也不修改合同、预注册或 policy。第 3 轮回复已原样存档于 `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT3/RESPONSE_TEXT.md`（`7bc0d3e1…747a`）。

**作者对第 3 轮的核对结论：** 6 项全部成立，没有异议。其中第 1 项（漏写 limited_support 分支）和第 6 项（标签与传输结果矛盾）是作者自己的写法错误。所有修复都写成新版本文件，旧版本保留。

**需要如实说明的一件事：** 在第 3 轮复审返回之前，作者按用户的授权（原话："v0停不停由你决定"），用 `warm_stop_v3.py` 停掉了真实的 V0 预热进程 w0728，时间是 2026-11-09 20:40（本地）。当时的依据：
- 磁盘是机械盘，调度器为 mq-deadline，ionice 不起作用；
- D0 和 V0 两个预热进程在缓存不断被挤出时，一直从磁盘重读；
- 训练 worker 在第 5,750 步停了 8 分钟以上。

核查结果：
- TERM 当场生效（`after_term_seconds=0`），**没有走到 KILL 路径**；
- 被结束的 4 个进程都是该预热进程组的成员：timeout、warm.sh、xargs，以及正在读 V0 文件的 cat，它们的会话、uid 和路径都核对过；
- 独立复扫结果为 EMPTY，两次 SSH 的退出码都是 0；
- 前后两次探测中，另一主线的 PID 集合完全相同。

第 3 轮第 6 项指出的风险路径（KILL 绑定、过滤失败、标签矛盾）这次都没有被触发，但它们确实存在，已在 v4 中修复。记录：`POST_20261108_DIAG_BATCH_V1/SERVER_SANITY/warmstop3_stop_w0728_v0stop_20261109T204052/METHOD_RECORD.json`（`4f8d19f1…5c3`）。

## 修复对照

| 第 3 轮 | 修复 | 位置 |
|---|---|---|
| 1 D4 漏写 limited_support | 三个分支都写全：<br>• limited_support：保留预注册第 553 行的全部条件，并且没有缺失的必需作业；<br>• not_supported：所需对象依法取得，并且满足原文条件；<br>• indeterminate：其余情形。<br>`MISSING_REQUIRED_JOBS` 只阻止 limited_support。 | `DELEGATED_DECISIONS_V3.md` D4；`STEP2_AMENDMENT_DRAFT_V4.md` 第五节第 1 条 |
| 2 U 的批准来源与重试口径 | • E 的 gate 核对三样东西：compute_u_v2 的输出（状态与 qualifying_t_k）、用户确认具体 U 与规模的记录、必要时的用户裁定记录；缺任何一样或不一致就拒绝。<br>• 结果分类：NOT_STARTED 重新排入，不算重试；UNKNOWN 先确认终态与占用，在此之前不开新动作；只有带证据的 OOM 或断连按登记重试一次；传输失败只重新做 readback。<br>• Q 第一段：只要有一条经验收的失败就走 Q-b，不必等未定的 run；没有失败但有未定的 run，先收尾再判；收不了尾就停下报告。 | `DELEGATED_DECISIONS_V3.md` D3；`FORMAL_GRID_CHAIN_DESIGN_V4.md` 第二节 |
| 3 E 的验收条件 | • 学习门适用于所有 E run，包括参照 run；Q 第一段中，经验收的数值门失败或学习门失败（中位数不优于第 0 步，或恶化警报）都触发 Q-b。<br>• E-det：吞吐 = 960 / training_seconds；放行两条并行需同时满足"三条逐位一致"和"两条合计吞吐 ≥ 单条的 1.2 倍"，否则只用一条。<br>• C10：分为产品、失败前缀（CALIBRATION_PREFIX_ONLY）、无法评估三类，并列出清单。<br>• 估算工具 v4 单列 E-det 与 E-nf 的 GPU 成本（各按 1 小时计，实测后替换）。 | D3；设计 v4 第二节；`estimate_grid_budget_v4.py` |
| 4 两段验收与失败分类 | • **C7 两段验收：** 第一段核对终态、占用释放，以及产品与记录器文件的 pin，状态为 `*_PENDING_RECORDER`，不判门槛、不放行选择；第二段取回记录器并逐项核对，状态为 `*_ACCEPTED`。只有两段都通过的 run，才能用于 E 门槛、E-det、Q 锁定、正式选择和失败类型确认。适用于 E、E-det 和正式批次。<br>• **NUMERIC 共五种：** loss、梯度元素、FP64 范数、更新后的参数或 AdamW 状态、V0 预测，各带证据字段。<br>• 保留 `worker_finalization`、`parent_acceptance` 阶段，两者都归为 OTHER。<br>• 测试补齐。 | 设计 v4 的 C3、C7 和测试节 |
| 5 探测单次消费 | `warm_stop_v4.py`：<br>• 第一次 SSH 之前，独占占用 `SERVER_SANITY/probe_claims/<probe>`，同一份探测不能跨目标或模式复用；<br>• 探测记录的核对：标签 = 目录 = `INSPECTION.probe_label`；argv 最后一项等于已审探测命令 `readonly_server_probe_v2.REMOTE`；能看到 PID 加精确 `<dir>/warm.sh` 路径的那一行。 | `POST_20261108_DIAG_BATCH_V1/warm_stop_v4.py` |
| 6 KILL 与身份绑定 | v4：<br>• TERM 之前，每个成员的会话、uid、起始时间都要合规，并记入快照（PID:起始时钟）。<br>• TERM 之后，只 KILL 两类进程，而且在发信号前重读 /proc：<br>　– 快照中、起始时间未变的成员；<br>　– 快照之后新出现、父进程是仍核对得上的快照成员、会话、uid、起始时间都合规的进程。<br>• 其他进程不发信号，结果为 `STILL_PRESENT_UNVERIFIED`。<br>• 成员过滤失败时，返回 FILTER_FAILED。<br>• 判定"已停止"还要求快照成员全部消失。<br>• 只有两次 SSH 都退出 0 且标签相符时，才算成功；否则标签写明是哪一步、退出码多少、标签是什么。<br>• 同账号的另一主线与我们 uid 相同，所以从不单凭 uid 判断身份。 | 同上 |

**非阻断：** 草案 v4 已改为引用设计 v4 和估算工具 v4；版本说明里列出了每一版对应的 AMENDMENT SHA。

## 文件与 SHA-256（路径相对于 `.../local_engineering_batch3/`）

| 文件 | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V3.md` | `7c450e2f0378b94bfaacd6645442b72f53094c7fc1846e07999b9b95d4ebec90` |
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V4.md` | `f611c87f293c857b833d39435e00df1e890089e3bd740d4f5530d8a261b480e3` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V4.md` | `23779ef7600ce650f23433ab112ff6153fc9b0f7548706a17b74c3a3a956709f` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V4.md` | `eca7ac0a6fbff91634ec0d9029b5dcddf94ea9926dbf513e16a95814580c0568` |
| `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v4.py` | `0b9b78f3757fd4e299ca84fb909b67089b4705dfeda13a569a4a88530202a6be` |
| `POST_20261109_STEP2_PREP_V1/test_estimate_grid_budget_v4.py` | `6292a621a963491409005a0861e4005a3f454889cde650f3a9cc0e0cd5675d56` |
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v4.py` | `78cadb07fcac1aeba99c11d55800c012b3f3ec1b7c408ace42d9943c2ee7bffa` |
| `POST_20261108_DIAG_BATCH_V1/test_warm_stop_v4.py` | `56f6e658141fa04f4fdf9e24a6f0ac45e4dce31aac0e33d20de4cc678b1cb408` |
| 服务器测试 warmstop4（6 项，含跨目标复用和标签一致性）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/y2051/METHOD_RECORD.json` | `e7dc4c03145df955f8a3b23442bc33187b15998a2f4e0bfc809814dc7cff7c6b` |
| stop v4 的 dummy 自测，10 项全部符合预期：起始时间不符、PID 不符、扫描失败、过滤失败、只核对、TERM 停止加复扫、再次停止、无法核实时不 KILL 且 dummy 仍在、经核实的 KILL 加复扫、走了 KILL 路径（`.../SERVER_SANITY/warmstop4_selftest_t2052_ws4_20261109T205151/METHOD_RECORD.json`） | `6b687bb69c06c3e4de858ec7b172ff919363bce9947b910d100e6535bde61ef5` |
| 用 v3 停止真实 V0 预热进程的记录 | `4f8d19f1a2a61ee21ba7682551ea06ca7eb5d20a88aecaebe74ac731c3b69815` |
| 服务器测试 estimate4（4 项）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/z2058/METHOD_RECORD.json` | `9cbd388a90cdc3d64531655343c5e63609fc3b23e94750c69f7485f7fc735576` |
| v4 对真实 D0 预热进程的只读核对（check 模式，未发信号；探测记录核对通过，并已被单次占用）：`.../SERVER_SANITY/warmstop4_check_w0658_chk4_20261109T205841/METHOD_RECORD.json` | `4b52d0f7a6fcc6099e38f4d7ed54c2f73f21037ee2486a5778e461bc2510c226` |
| 参考：`aris-handoff/AMENDMENT_REQUEST.md`（新增决定记录 v3 的指针） | `0294aeaa06ad32c80741dddf9cf2c4c1903b69c4f550163f3bce9626546b57be` |
| 参考：`aris-handoff/config/preregistration.json`（未改动） | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

## 请复审

1. 第 3 轮的 6 项是否都已修好？修复本身有没有引入新的问题？
2. 用 v3 停止真实 V0 预热进程的那次动作，按其记录来看，有没有越过安全边界？
3. 设计 v4 是否还有遗漏，会导致实现之后批次 E 或正式网格跑不起来？对于本应在实现和代码复审阶段处理的细节，请标为非阻断。

请在回复末尾给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`。如有阻断项，逐条写明文件、行号或章节、原因和修正方法。
