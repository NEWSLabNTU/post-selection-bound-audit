# 交接：新统筹会话「科研（4）」

级别 1 - 写错的代价是新会话按错误的归属、进度或排卡做统筹，或越界读文件；恢复途径是按本文件所列原件、台账快照和台账末尾重核，本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-06 17:42，会话「科研（3）」（统筹）。它接替的交接件是 [C01]。提交检查用审查工具 v6 [C02]。T5 = `D:\Codex\2026-10-23\task-5`。本文件夹里的台账快照 [C03] 收的是台账自 2026-12-05 23:16 到 2026-12-06 17:35 的全部条目，是本文件第 3–5 节的原始依据。

## 0 你是谁，为什么换会话

- 会话名：科研（4）。负责人按这个名字称呼你；你接替「科研（3）」做统筹 [N01]。
- 负责人 2026-12-06 17:36 的原话：“我觉得本会话上下文已经很长了，文本也压缩过很多次了，是否考虑新开一个会话接续后面的工作？新会话名字可以叫`科研（4）`，来接替此统筹会话，或者说把任务分出去，你来决定。” 科研（3）的决定：整体交给你，不拆分；各线的审查与执行本来就在各自会话里，统筹只有一份 [N01]。
- 职责与「科研（3）」相同（见 [C01] 第 0 节）：负责人转来交付时，独立精读、逐条核对、重算、把关，告诉他怎么回复、发给哪个会话；同步台账、研究日志、论文写作备忘和记忆；提出跨线问题、排卡与关键路径。你不连服务器，不执行。派发通常由各线的负责会话写，负责人明确授权时你才写 [N01]。
- 回复负责人用中文；论文和 skill 用英文 [N02]。

## 1 第一步之前：一定不能打开的东西

[C01] 第 1 节的 A 到 G 七条和“第 1 节补充”四条全部照旧，从你的第一条命令起生效，请先完整读一遍那一节再动手 [N02]。12-06 新增：

- `T5\cl992s_wayformer_womd_sealed_prior` 不打开（审查（6）的封存先验，名字也命中 A 条）[N02]。
- 别的会话的 SSH 日志编号文件夹不打开。17:21 MTR WOMD 执行会话在包装器返回编号前写死编号，误开了另一会话的 #6125；做法是先读包装器打印的 `[ssh_log] #N`，再只打开自己的 `N_*` [N03]。
- 在设备上不要做跨很多文件夹的递归 grep（12-06 17:3x 科研（3）在 `cl829_mtr_formal_training_entry\exec` 下递归 grep 超时 120 秒）；只在点名的子文件夹里列，加 timeout [N03]。

## 2 负责人的长期规则（[C01] 第 2 节全部照旧；下面是 12-06 新增的原话，时间为台北时间）

- 12-06 12:34：“这个问题我说过不止一遍了，论文不需要写这些，也没人这么做。做科研是为了找到更准确的因果/更好的方法，效果，而不是追求事先就知道某个方法一定好。” 含义：不要把“事后决定事项的披露”当作风险或要求提出 [N02]。
- 12-06 12:34：“因为我们要投ICML2027，所以我们的课题和结论必须是跨模型，跨数据集的，也就是说，要在5个模型2个数据集上实现，所以说我觉得论文的主结论和主要贡献，在5个模型上都要有实现。” 截稿：ICML 2027 全文 2027-01-22 AoE，摘要 01-14 [N02]。
- 12-06 11:55：“要不要先直接去问那三条线的规则是否已经冻结，是否已经推送，先把实际情况问清楚之后再决定，而不是先决定后想结果和代价。” 做法：先向负责会话问清事实，再给建议 [N02]。
- 12-06 14:39：“关键路径表特别重要，做准确的话能减少后续的修补。” 15:27 对 Wayformer WOMD：“这个很紧张，必须要尽快进行，争取今天就启动。” [N02]
- 12-06 14:24：AutoBot WOMD 读数“先计入台账和写作备忘录里面，要求一字不差，0误差”。已入台账 14:26 条与备忘 8.20 [N02]。
- 他问“发给哪个会话”时，按交付文件里的收件行和交接文件核，给出会话名；拿不准就说拿不准，不要猜（科研（3）16:07 把「CL462 接续任务」误当成审查（5），16:10 更正）[N03]。
- 派发转给某执行会话前，先想到额度：Codex 会话额度低时换新会话（16:13「CL462 接续任务」只剩约 4%，S3 改交新会话）[N03]。

## 3 会话名册（按 12-06 的台账快照 [C03] 与本会话所见）

- **Wayformer 装批修订审查（6）**：接替审查（5）做 Wayformer 研究审查，现管 Wayformer WOMD 训练线（签字包 r3、S2、S3、训练登记 v1.0 冻结件）[N04]。
- **Wayformer 装批修订审查（5）**：仍在答 Wayformer nuPlan 的问题（08 证书、CL807 07/08 接卡）[N04]。
- **CL462 接续任务**（Codex，额度约 4%）：142 上 Wayformer nuPlan 08 证书与 CL807 07/08 的执行方。负责人已请审查（5）替它写接续交接 [N04]。
- **Wayformer WOMD 建缓存执行**（新开）：CL992-S3 缓存构建的执行方 [N04]。
- **Wayformer 装批修订审查（4）**：MTR 两条线的审查（CL829 线）。执行方：**MTR nuPlan 执行会话**（142 GPU1）与 **MTR WOMD 执行会话**（241 GPU1）[N04]。
- **NDPNet和DenseTNT训练准备（2）**：NDPNet/DenseTNT 自己的统筹（12-06 13:00 接手）[N04]。
- **留出线7b**：AutoBot nuPlan 留出集第二轮 7b 的整条线 [N04]。
- **AutoBot WOMD读真值审查**（Codex）与 CL298：AutoBot WOMD 正式读取的终态交付已由统筹接受 [C11]，读数打开见 4.1 [C12]。
- 其余（CL286、模态翻转做强、防错架构、植入信号对照）：本会话 12-06 没有碰，状态请向各线问 [N04]。

## 4 各线进度（服务器状态都是执行方读数；时间都是估计，依据写在台账条目里）

**4.1 AutoBot WOMD：读数已打开，结果在台账与备忘**
- 正式读取终态已接受（CL978）；登记读数已打开（CL990，READINGS.json 1bfb444a…）；原值入台账 14:26 条与写作备忘 8.20 [N05]。
- 剩下的是写作与组会。周一 12-07 组会（繁体）稿统筹提过可以写，负责人还没要 [N05]。

**4.2 AutoBot nuPlan 留出集（留出线7b）**
- 盲终拟合三颗：06 已完成，07 约 17:04，08 约 20:07（留出线7b 回报，15:33 条转述）。之后是 7b 批准包的跨模型族终审 → 负责人批 7b → 场景转换约 3.5 小时、写 H5 约 34 分钟 [N05]。
- 7b 批准前不读、不列留出数据与结果（第 1 节补充）[N02]。

**4.3 Wayformer nuPlan（审查（5）/ CL462 接续任务）**
- 06 已登记打分（CL983，第 69 号访问）；07 处置 settled/include；08 证书在 142 MIG 上，审查（5）预计约 21:30 交卡 [N05]。
- MIG 之后：CL807 07 噪声生产（每颗约 46.35 小时，约 12-08 19:51 完）→ CL807 08（约 12-10 18:12 完）。CL807 07 要“可用并放行后”接卡；放行单是否备好，统筹 16:07 已请审查（5）答，回复未见 [N05]。
- 07/08 的 F3 与打分放行后约 6 小时 19 分；看任何 Wayformer 策略收益之前先锁 Δ_WF [N05]。

**4.4 Wayformer WOMD（审查（6））：今天的主线**
- S1 签在 r3（1ade79da…）上，第 9 条那句保留 [C04]。S2 定稿（乙案、CL807 在先）[C05]：MIG 次序 = 08 证书 → 审计 → CL807 07/08 → WOMD 一颗；GPU1 在 MTR nuPlan 06 训完后先给 WOMD；种子 06 开在先空出的设备，07 开在另一份，08 开在之后先空出的那份；GPU1 上最后一颗 WOMD 训完前不给 MTR nuPlan 07 [N05]。
- S3 缓存构建：派发 [C06] 加补充 01 [C07] 已交「Wayformer WOMD 建缓存执行」。phase A 17:12 交付 [C08]，有 6 个停报项，phase B 未启动，等审查（6）书面接受。统筹 17:22 的意见：全部是工程项，S1 限速基准改看 MTR nuPlan 06 与 CL807 07（08 证书今晚结束），S2 接受 p2agg，S3/S4 补只读路径，S5/S6 照执行方规则。转发文字已给负责人，是否已转未知 [N05]。
- 训练登记 v1.0 冻结前必须处理：phase A 报告第 16 条（登记写 00008 参考 4/472 跳过，CL211 登记运行实际只跳过 1 个）和第 17 条（OneCycleLR 是否被正式入口的 `entry_lr_adapter.py` 改写）[N05]。
- 训练时间（统筹脚本，只算训练，每颗 65.5–78.7 小时）：WOMD 三颗约 12-13 11:42 至 12-14 19:24 训完；前提是缓存在 GPU1 空出前就绪 [N05]。

**4.5 MTR（审查（4））**
- nuPlan：06 在 142 GPU1，17:32 第 29/40 轮，执行方线性外推约 12-08 02:51 训完。06 终态后做一次无标签吞吐实测（总占卡上限 45 分钟），用 `derived_r3/launch_tp_a1.sh`，评估精度已改为 highest（审查（4）17:35 条），测完 GPU1 交 Wayformer WOMD [N05]。
- 硬件修订 [C09]（负责人 16:06 同意）：07 在 GPU1，排在 GPU1 上最后一颗 WOMD 之后；08 在 MIG 7g.40gb 上，排在 MIG 上那颗 WOMD 之后，先做 60–90 分钟 MIG 确定性验收；三颗评估前向同一卡型；附录逐颗写训练卡型。统筹估 MTR nuPlan 三颗约 12-18 至 12-19 训完（MIG 速度未测）[N05]。
- WOMD：06 在 241 GPU1，16:52 第 22 轮，约 12-07 15:38 训完；07/08 由串行驱动自动接续，约 12-11 训完。驱动没有停靠点，吞吐短测改到 08 训完、账本生产前，用 06 的 epoch40 权重做（负责人选“先不测”，执行方落盘 OWNER_RULING_20261206_1718_WOMD_QUEUE.md）。执行方 17:21 误开 #6125 后停报，统筹建议继续准备 [N05]。
- 吞吐实测派发 [C10] 两线各执行自己的主机段 [N05]。

**4.6 NDPNet / DenseTNT（NDPNet和DenseTNT训练准备（2））**
- DenseTNT 06 全量账本 14:58:52 在 133 启动，负责人亲自放行；它的 1 小时与 6 小时读数就是 DenseTNT 的吞吐读数 [N05]。
- 第三颗（08）放行单要在 12-07 19:30 前签（DenseTNT 07 最早训完时刻）；统筹建议同意可选项“交卡实测”[N05]。
- nuPlan 两模型：只靠 118 训练约到 12-31，赶 1-22 极难；等只读摸查回来再请负责人定（负责人 15:46“好的”）[N05]。

**4.7 CL417：已结案**（11:34 条）[N05]。

## 5 未了的事（统筹意见，请你自己重排）

1. 审查（6）对 S3 phase A 的书面接受 → phase B 自启；之后把关训练登记 v1.0 冻结件（附 WALK/EVIDENCE，推送前；按负责人偏好，冻结类建议跨模型族终审）。
2. 今晚约 21:30 CL807 07 接 MIG：确认放行单已签，MIG 不空等；「CL462 接续任务」的接续交接（审查（5））。
3. NDPNet 第三颗放行单，12-07 19:30 前到时先核再交负责人。
4. **五模型两数据集的关键路径表**（负责人点名最重要）：训练部分已有（15:33 条初表，16:02、16:07 条改过排法）；真正的卡点是训练后的推理与噪声对照，吞吐都没测。读数到来的次序：DenseTNT 133（1 h / 6 h）、MTR nuPlan（约 12-08 03:00 后）、NDPNet“交卡实测”、MTR WOMD（约 12-11 后）。读数一到，按 H = N/(3600·r) 排 142、241、118、133 的推理卡；若 1-22 前做不完，在看到任何噪声输出之前请负责人定范围，不提前缩。
5. 留出线 7b：盲终拟合 07/08 回执、7b 批准包终审。
6. Wayformer nuPlan 07/08 的 F3 与打分、锁 Δ_WF。
7. 周一组会稿（繁体，只写实质结果）：负责人还没要，提一句即可。
8. 研究日志：科研（3）已写到第 170 节（到 12-06 17:3x）。记忆 `/areas/research-lines-status-1204.md` 写之前先重读。

## 6 「科研（3）」今天犯过的错（请自己设防）

- 说“台账里没有 MTR 签字 B 的记录”，其实 00:30、00:35 两条都有；说欠备忘 8.16/8.17，其实 8.18 已覆盖。
- 先定建议、后问事实（负责人 11:55 纠正）；又一次把“事后决定事项的披露”当风险提出（负责人 12:34 纠正）。
- CL986 的访问块漏了 241 `phase_b_s3`，靠补充 CL987 补上。
- 15:33 推荐的池化排法（MIG 今晚先接 MTR nuPlan 07）重算后不是最好；同时把“缓存早半天、WOMD 早约 3 天”说大了，那是脚本规则让 MTR 在缓存未就绪时抢走 GPU1 造成的。15:52 更正。
- 15:52 推荐 MTR 08 上 MIG 时，没有先核 MTR 的“同数据集不混卡型”规定（CL824 r2 决定二），负责人 15:56 在这个未核前提上裁了一次；审查（4）15:59 指出后，16:02 摆出代价，16:06 负责人才定。根子同 [C01] 第 6 节：拿排法结论之前没把它依赖的现行限制读出来。
- 16:07 把 S2 要转的「CL462 接续会话」推断成审查（5），16:10 更正。

## 7 你的第一步

1. 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下。
2. 调用 skill research-core，再按 delivery-gate-procedure 第 0 节恢复状态：先台账（Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU，12-06 的条目在快照 [C03]，17:35 之后的在文档末尾），再记忆和研究日志（13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk，第 167–170 节），再写作备忘（Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`，8.20 是 AutoBot WOMD 读数）[N06]。
3. 申请 T5 文件夹权限（只申请 `D:\Codex\2026-10-23\task-5`；设备上连接的是 `D:\Codex`）。
4. 先回负责人一句：已接手，第 5 节第 1、2 项今晚有时间点（S3 接受、21:30 CL807 07 接卡）。然后等他转来交付；不要先开一轮全面复核。

工具用法：审查工具 v6 的入口是 `python3 -B gate_all.py 草稿 --t5 ROOT --expect-sha 摘要` [C02]；`--expect-sha` 的摘要抄自已经返回的工具结果，不与计算它的命令放在同一批；交出去的摘要是提交检查填时间之后的那个。台账写入用 insertText + endOfSegmentLocation {tabId:"t.0"} + requiredRevisionId，时间抄自紧邻上一次的 `TZ=Asia/Taipei date`；别的会话也在写，revision 冲突就重读再写。台账整读结果约 10 MB，存成文件后用脚本解析 `content.revisionId` 与 `content.tabs[0]` [N06]。

```claims
C01 | sha | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 115f54cd931da0492e6c43ad42a2d6eb30687a863ce924de5c3820dee1f04757
C02 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C03 | sha | T5\cl994_handoff_keyan_4\LEDGER_SNAPSHOT_20261206_1737.txt | 69af6bc884f659078ed3687aed203677f129b9747202cef4b91dd4683871ba0e
C04 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C05 | sha | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C06 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C07 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | a2f0ee9d7093bcdbfa047fdb6e3c3117d6009e395e4795a9c21b10ecc4d7fd36
C09 | sha | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866
C10 | sha | T5\cl858_handoff_wayformer_review_4\schedule_20261206\DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694
C11 | sha | T5\cl978_keyan3_gate_cl436_formal_terminal\GATE_CL978_CL436_FORMAL_TERMINAL.md | ff60744e43d2838fe1ee7031e36f0ab78f5069465fbefb20f0a45866b8e9a69f
C12 | sha | T5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md | 6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51
N01 | nocode | name, role and the decision to hand over whole, set by the owner's message of 2026-12-06 17:36 in this chat, quoted in section 0; no statement about code
N02 | nocode | owner's standing rules and rulings of 2026-12-06 as recorded in his saved preferences and in the hypothesis ledger entries of that day (snapshot C03); times are given inline
N03 | nocode | the outgoing coordinator's own observed mistakes and procedures of 2026-12-06, each recorded in the ledger entries named inline
N04 | nocode | session names and roles as they appear in the deliveries the owner forwarded on 2026-12-06 and in the ledger snapshot C03; no statement about code
N05 | nocode | line status, estimates and open items as recorded in the ledger entries of 2026-12-06 (snapshot C03, entries named inline); server states are executor readings; schedule times are estimates
N06 | nocode | locations of the ledger, journal and memo documents, and tool usage notes from research-core section 6 and this session's practice
```
