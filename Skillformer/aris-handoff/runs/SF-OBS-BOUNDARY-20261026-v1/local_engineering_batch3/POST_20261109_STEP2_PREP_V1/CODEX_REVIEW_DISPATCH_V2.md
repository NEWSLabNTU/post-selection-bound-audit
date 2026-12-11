【请发到上一轮复审（gpt-6.1-sol）的同一个 Codex 会话中，作为第 2 轮复审；不要发到咨询会话】

# 第 2 轮复审：第 2 步准备材料的阻断项修复（v2）

合同 `SF-OBS-BOUNDARY-20261026-v1`。作者：Claude Opus 5.5（Anthropic），2026-11-09 晚。由用户转交。请在回复开头写明你的模型名称和推理强度。

- **范围：** 只读。不要运行训练，不要连接服务器，不要修改文件，不要修改合同、预注册或 policy。
- **上一轮：** 你的第 1 轮回复已原样存档于 `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（`c87af698…b222`），结论 VERDICT: BLOCK，共 7 项。
- **本轮新增的背景：** 用户已把 7 项协议决定授权给 Claude 作出（原话："这七项要决定的事情，我授权由你来你结合fable和astra的建议来决定。继续推进。"），决定记录见下表。决定本身属于用户授权，**不需要你在选项之间做选择**。请复审的是：修复是否到位，决定记录有没有超出授权范围，有没有减少既有义务，有没有与登记原文冲突。
- 现在可以阅读咨询材料（`CONSULT_FABLE_ATTEMPT1/`、`CODEX_CONSULT_ATTEMPT1/`），用来核对决定记录的引用是否准确。

## 修复对照

| 第 1 轮阻断项 | 修复 | 新文件（路径相对于 `.../local_engineering_batch3/`） |
|---|---|---|
| 1 U 工具拒绝合法的零值 | v2：接受有限的零；分母为零的候选标为 `UNDEFINED_PENDING_RULING`，其余候选照常计算；未定义候选小于最小合格值时，状态为 `PENDING_RULING_ON_UNDEFINED_RATIO`；输入必须是登记的 readback（entry `a4_diagb_readback_1109`，计划 SHA `be477b2a…`）且 outcome 为 COMPLETE；测试拆开覆盖 | `POST_20261108_DIAG_BATCH_V1/compute_u_v2.py`，`test_compute_u_v2.py` |
| 2 估算口径 | v2：只用已验收 COMPLETE 的端到端时间；固定部分 F = E − T，覆盖加载、post-load、setup、FLOPs、step-0；U 小于 H 时给出上下界；等待与并发分开统计（区间并集）；codec-2 串行计入；run ID 范围有校验；对各个合格的 t_k 给出情景 | `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v2.py`，`test_estimate_grid_budget_v2.py` |
| 3 修订草案 | v2：逐点列出被删学习率的证据（1e-3 标为推断，D2 无法判断并披露）；L-b 标为拟议偏离；各选项写全 joint、回退、A4 的取值；A/B/C/D 四个决定分开；第五节披露完整保留；写明 AMENDMENT 各版本的 SHA | `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V2.md` |
| 4 执行链遗漏 | 设计 v2 补上：common v24 的投影、显式 attention（trainer v7）、验收 v15、codec v3（codec-2 的生产与验收）、joint 的 codec 检查、逐项核验 10 个 value、端到端测试清单 | `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V2.md` |
| 5 分批与回传 | 设计 v2：写明 72 h 不保证跑完、截止时的 NOT_STARTED 处理、executor 单一占用因而串行、回传上限按封套逐项核算、保留每个学习率的 checkpoint 引用 | 同上 |
| 6 选择规则 | 采用严格读法：缺种子的学习率没有登记均值；待决事项限定为必需作业清单、均值并列、失败后暂停（已按授权决定） | `STEP2_AMENDMENT_DRAFT_V2.md` 第五节；`DELEGATED_DECISIONS_V1.md` D4 |
| 7 停止与放行条件 | `warm_stop_v2.py`：用固定的 PID、/proc 起始时钟、进程组 = 会话 = PID、uid、完整命令行核对身份，不符就不发信号；对整个进程组发信号（procps `/bin/kill`）；以组内为空作为成功标准；之后独立探测确认。清单 v2：每个远端动作之前都有 VPN、授权、新鲜 ps；时钟登记后另取 readback 证据；按 `verified.outcome`、`reconcile_state`、final check 判断结果 | `POST_20261108_DIAG_BATCH_V1/warm_stop_v2.py`；`POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V2.md` |

## 文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V1.md` | `e9a5ccad6da4e3e445f62b068946ea5237985e40644f959a2b048877ffbc5cde` |
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V2.md` | `26b9d9a4a8f518788c3f82b84cb24fb8ab2f9a3673abd8da18122eaa07103275` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V2.md` | `ae2c6d3c878080b5a26a36314ac2a2c8882312ac902a7e4f121a38f3b39a66ab` |
| `POST_20261108_DIAG_BATCH_V1/compute_u_v2.py` | `539258d974dbb5424750adcd046b997748c804b0a782bae54c5ff94bc7bd0cde` |
| `POST_20261108_DIAG_BATCH_V1/test_compute_u_v2.py` | `350ab2c5dc3d765acb271f404abf202c27db1c6ab008e1ebe8e56c92fd491c6c` |
| `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v2.py` | `acdbd09968848f636efaf1f622a1c4c9d7d689c69cb887c289303f315333aad6` |
| `POST_20261109_STEP2_PREP_V1/test_estimate_grid_budget_v2.py` | `79037ad4efd862f55662dd77f71766841a2f3f2ef28c2d1e5a9f851352b0756e` |
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v2.py` | `ba92f93fb8b952b4ad05b27b11f3e82b9366768e7d4ab9e8debdf27f7bca8a8d` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V2.md` | `b9cb5ec5dcd54fdd2b45139b79e63ec7c03f9ed5445d14fc7a1df42a17d9a04d` |
| 服务器测试 computeu2（22 项，1 项跳过）+ estimate2（4 项）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/v2004/METHOD_RECORD.json` | `d66222e7c065800b43027f6a61f44f8b4dabd51a54080768831db0a857a07bc9` |
| stop v2 自测（dummy 进程组：错误起始时钟、错误 PID、只核对、停止、再停）：`POST_20261108_DIAG_BATCH_V1/SERVER_SANITY/warmstop_selftest_t2048/METHOD_RECORD.json` | `2d26a2591e4a73f587b825b654336534b5f8c052e289737c0620cea415c02f25` |
| 第一次自测，发信号失败（dash 内置的 kill 不接受负的组号），已保留：`.../warmstop_selftest_t2041/METHOD_RECORD.json`，残留的 dummy 已用修复后的版本停掉（同目录 `LEFTOVER_STOP_RECORD.json`） | `2f289d477234ca3c69446a05322e109e3520b3d0a896d2d20d45eb8f9ad0c5d3` |
| 两个真实预热进程的只读身份核对（IDENTITY_VERIFIED，未发信号）：`.../warmstop_check_w0658/`、`.../warmstop_check_w0728/` | `2ae93e22…`、`afedce9d…` |
| 参考：`aris-handoff/AMENDMENT_REQUEST.md` | `107bb4d6e2bc6e17c6d2e6b914994adc6cfed4e1a4281b53fa412e3e2eb49158` |
| 参考：`aris-handoff/config/preregistration.json`（未改） | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

另外有两项事实，已在服务器上只读核实，写进了修订草案 v2 第一节与综合方案：
- v1 的 stop 匹配，在服务器上实测两个都是 NO_MATCH；
- roadgraph 第 0 层的注意力从第 100 步起就饱和，Q/K RMS 约 20–27，最小熵为 0。

## 请复审

1. 第 1 轮的 7 项是否都已修好？修复本身有没有引入新的问题？
2. `DELEGATED_DECISIONS_V1.md`：
   - 是否在用户授权和两份咨询建议的范围之内？
   - 有没有减少既有义务？
   - 有没有把本应保留给用户的事项（预注册写入、Q 下 joint 的身份变更、规模确认、删除、B）写成已经决定？
3. `STEP2_AMENDMENT_DRAFT_V2.md` 与登记原文、修订申请第四、五节是否一致？
4. `FORMAL_GRID_CHAIN_DESIGN_V2.md` 是否还有遗漏，会让正式网格或批次 E 在实现后跑不起来？

请在回复末尾给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`。如有阻断项，逐条写明文件、行号或章节、原因和修正方法。
