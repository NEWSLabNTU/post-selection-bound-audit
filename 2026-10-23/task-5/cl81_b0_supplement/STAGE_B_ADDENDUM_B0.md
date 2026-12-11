# CL v0.76.2 阶段 B 附言（B-0 版本）：第 6 批 r2 → 第 7 批补证（服务器，只读产物，写域仅控制目录）

状态：DRAFT_FOR_APPROVAL。本附言与 `cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md`（c045bb80…）阶段 B 条款一并生效；两者冲突时以本附言为准。启动粘贴行：「批准 CL v0.76.2 阶段 B（B-0 版本 fa3c6266）」。未见该行不连接服务器。

## 1. 版本绑定（用户 10/29 11:14 选择）
- 工具 `supplement_committed.py` `fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e`；配置 `SUPPLEMENT_CONFIG_v1_B0.json` `2f0ac88873d00173d5b5500896316c7831ce316318e437adfe85daee59e98241`；清单 `PAYLOAD_MANIFEST_B0.json` `81bc83a0ebd34bf4e6019e4b68d53860cdec019ae280087d45de5bc53ffe4df2`；16 文件暂存集 `cl81_b0_supplement\deploy\task_CL76_supplement_v1\`，逐文件 SHA 以 `CL81_REPORT.md` §4.3 为绑定。旧版 f7b0efb9 / 81332d9c 不部署。
- 退出码语义：layer (a) 失败 → 1（BLOCKED）；layer (a) 通过后产物进程引用命中 → 4（BLOCKED_PRODUCT_REFERENCED，不进外壳、run 报告无 result）；`driver_version` 记录 `cl76-supplement-v1-b0`。

## 2. 部署前检查（只读 SSH；先 `nvidia-smi`；`-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`）
- 远端目标目录 `P/code/task_CL76_supplement_v1/`：**不存在** → 可创建并部署；**存在** → 列出全部文件与 SHA、mtime，核是否有进程引用该目录（只读 /proc 扫描），**停下报告**，不覆盖、不删除任何已有内容，等用户裁定。
- 驱动与其他写入任务：确认无 `serial_driver` 进程、无 ACTIVE 预占（RPC `status`）；有则停。
- 账本只经 RPC `status`；第 6 批 r2、第 7 批的产物目录与 `tree_state` 与登记一致（COMMITTED 回执），不一致即停。

## 3. 部署与核验
- 只传 16 文件 + 配置到目标目录；部署后远端逐文件 `sha256sum` 与 `PAYLOAD_MANIFEST_B0.json` 逐一比对，任一不符即停并报告（不重传、不改）。
- 写域仅 `supplement/<token>/run-*`（控制目录）；产物目录只读；按 v0.76.2 的 Landlock/只读作用域执行。

## 4. 执行
- 按 v0.76.2 阶段 B 的预检与步骤：第 6 批 r2 先行；CONSISTENT 或 DIFFERENCES_REGISTERED 后才做第 7 批；任一批 BLOCKED（退出码 1）、BLOCKED_PRODUCT_REFERENCED（退出码 4）、(c7) 不过、进程非 0 退出或输出缺字段 → 停止整个补证并报告，不现场改代码、不重试。
- 证据边界：这是本工具**第一次**真实 H5 读取（阶段 A 的 (iii) 真实 H5 夹具未做），失败即停，不描述为重复确认。
- 产物映射结果（CONSISTENT / DIFFERENCES_REGISTERED）只是「差异已解释、待裁定」，不是训练集冻结或接受。

## 5. 历史裁定引用（纠正 CL81_REPORT.md 待裁定 #17 的「仍未决」）
阶段 A 报告的未决项 1、2、4、5 已由用户 10/28 19:00 裁定（研究日志 §47.14），对工具两个版本均适用，B-0 只增加进程引用检查、不改这些条款。执行方须在阶段 B 报告中按阶段 A 报告的编号逐项引用下列原文：
- 「继承的 BOUND_FOR_STAGE_B 不代替阶段 B 授权」（阶段 B 授权即本附言的粘贴行）；
- 「S 侧距离以绑定场景 SHA / 锚点 / track 的只读补充证据补齐，null 不写成已核数值」；
- 「阶段 B 是本工具首次真实 H5 集成验证，失败即停」；
- 「命名、独立登记簿、无 --ruling 等差异合理」。
未决项 3（外壳前进程引用检查）由 B-0 落实，引用 CL81_REPORT.md §4.2。

## 6. 交付
`cl81_b0_supplement\STAGE_B_REPORT.md`：部署前检查原文、逐文件 SHA 核验、两批的 SUPPLEMENT_<token>.json 与本机 `SUPPLEMENT_LEDGER.jsonl`、退出码、耗时、(c1)–(c7) 结果、证据边界、历史裁定引用；交付后停。
