# 交接：新统筹会话「科研（5）」

级别 1 - 写错的代价是新会话按错误的归属、进度或排卡做统筹，或越界读文件；恢复途径是按本文件所列原件、台账快照和台账末尾重核，本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-06 23:24，会话「科研（4）」（统筹）。它接替的交接件是 [C01]，[C01] 又接替 [C02]。提交检查用审查工具 v6 [C03]。T5 = `D:\Codex\2026-10-23\task-5`。本文件夹里的台账快照 [C04] 收的是台账自 2026-12-06 17:43 条到 23:15 条的全部条目（Drive 文本导出，转义已还原），是本文件第 3–5 节的原始依据。

## 0 你是谁，为什么换会话

- 会话名：科研（5）。负责人按这个名字称呼你；你接替「科研（4）」做统筹 [N01]。
- 负责人 2026-12-06 23:20 的原话：“我觉得本会话上下文已经很长了，文本也压缩过很多次了，是否考虑新开一个会话接续后面的工作？新会话名字可以叫`科研（5）`，来接替此统筹会话，在新会话开场的时候，可以让它先去把你前几轮没核对的给补核，然后把你前几轮犯的错误和教训也转告给它，另外务必要让他更新对目前各线和总体的精确进度。” [N01]
- 职责与前两任相同（[C01] 第 0 节）：负责人转来交付时，独立精读、逐条核对、重算、把关，告诉他怎么回复、发给哪个会话；同步台账、研究日志、论文写作备忘和记忆；提出跨线问题、排卡与关键路径。你不连服务器，不执行。派发通常由各线的负责会话写 [N01]。
- 负责人每轮都要你真正调用 research-core（常加 Claude Science），首轮就逐条精读，回复用中文，路径和摘要放在同一个 bash 代码块里，会话名要叫对 [N02]。

## 1 第一步之前：一定不能打开的东西

[C02] 第 1 节的 A 到 G 七条、“第 1 节补充”四条，以及 [C01] 第 1 节 12-06 新增的三条，全部照旧，从你的第一条命令起生效；请先完整读这两节再动手 [N02]。12-06 晚间补充：

- 不要在 T5 根目录用通配符找文件。科研（4）23:0x 想按文件名模式在 T5 根找切分登记报告，被工具拒绝，什么都没列出来；正确做法是问负责这条线的会话，或让负责人给路径 [N03]。
- `T5\cl995_push_blindfit_seals\verify` 是公开仓库的完整克隆，里面有带受保护名字的路径，不要在里面列目录或 grep [N03]。
- 负责人 12-06 的裁定：“_s 结尾的文件夹不打开”只指小写 _s（T5 的封存/判定文件夹）；CL807 在 142 上的 *_R / *_S 分片文件夹可以按名字和修改时间列，文件不打开 [N02]。

## 2 负责人 12-06 晚间的话（[C01]、[C02] 第 2 节照旧）

- 22:02（留出线7b 转存）：封存推送“就记`2026-12-06T21:20:48+08:00`就行”，不需要 GitHub 收到时刻 [N02]。
- 22:18：Codex 额度耗尽，跨模型族终审改为在终端调用 OpenAI API [N02]。
- 22:30 前后：Wayformer 08 装批比较“08 纳入（include）”；CL992-S3 phase B 期间 CL807 的提交速度只记录、不动作（磁盘、内存、MTR 规则照常） [N02]。
- 22:36：统筹编造摘要后 48 位，负责人原话：“这是个很严重的问题，你作为统筹方怎么能犯这种错误？” [N02]
- 23:12：负责人签 7b（批准记录草稿第 3 版 [C12] 与第 12 项声明），签署记录 [C13] [N02]。
- 241 的 SSH 频率不要过高（负责人对 241 各线的嘱咐） [N02]。

## 3 会话名册（12-06 晚间所见）

- **Wayformer 装批修订审查（6）**：Wayformer 全线审查（CL807 噪声生产、CL788、Wayformer WOMD）。审查（5）早已交接给它，所有 Wayformer 线问题发审查（6） [N04]。
- **CL462 接续**（Claude Code）：142 上 Wayformer nuPlan 08 处置与 CL807 07/08 门的执行方。注意它不是额度约 4% 的 Codex 会话「CL462 接续任务」 [N04]。
- **Wayformer WOMD 建缓存执行**：CL992-S3 缓存构建执行方。它到点不会自己醒，要负责人发话 [N04]。
- **留出线7b**：AutoBot nuPlan 留出集第二轮 7b 整条线 [N04]。
- **Wayformer 装批修订审查（4）**：MTR 两条线；**NDPNet和DenseTNT训练准备（2）**：NDPNet/DenseTNT；这两条 12-06 晚间没有交付经过科研（4）[N04]。

## 4 各线进度（服务器状态都是执行方读数；时刻是估计时写明依据）

**4.1 Wayformer nuPlan 与 CL807（CL462 接续 / 审查（6））**
- 08：B 部分 22:45–22:46 在 142 跑完一次，include 落定，DELIVERY 副本 [C08]，报告 [C07]（科研（4）22:58 接受）[N05]。
- CL807 07 CPU 门：派发 [C05]，八个分片 20:23 起在 142 上跑；22:29 读数 1407/2915 条（执行方）；按这个读数线性外推约 00:45 结束（科研（4）推算，未测）。之后合并、做 S5；S5 通过则 R/V → 演练 → 访问不再问，S5 不符就停在 R/V 前；然后 07 生产候选与未签放行单交负责人 [N05]。
- CL807 08 CPU 门：按派发第 0 节第 4 条（负责人裁定）在 08 处置完成后即可开，先写新命名的绑定文件加入 08 DELIVERY 里 final_checkpoint.json 所指的检查点。科研（4）22:58 给了“现在开、与 07 重叠”的回复文字，是否已发出、是否已开跑，请向 CL462 接续核实 [N05]。
- Wayformer 06 已登记打分、结果锁着未看；负责人 12-06 上午说“我建议等08的证书完成之后统一验收”。08 证书和处置现已完成，这一项该提给负责人了（科研（4）还没提）[N05]。

**4.2 Wayformer WOMD 缓存（建缓存执行 / 审查（6））**
- phase B：部署 1 完成，第 2 步在 241 通过；r4a（补充 A [C10]，演练 98/98）科研（4）23:07 接受；审查（6）的准备记录 04 答复 [C11] 已落实 [N05]。
- 第 3 步要等 CL807 07 和 08 两颗种子的 CPU 门分片全部退出（补充 02 [C06] 第 1 条），不是执行方说的 00:30；若 08 23:45 前后开跑且用时同 07（约 4.4 小时），约 04:15 结束（推算）。到时负责人发“CL807 07/08 门分片已全部退出，按补充 02 开始第 3 步” [N05]。
- O1（241 上 cl992_s3 所在文件系统）未核，执行方在第一次连 241 时读 df 和挂载来源；O2：服务器脚本不再用 here-doc [N05]。
- 训练登记 v1.0 冻结前的两项（[C01] 第 4.4 节：00008 跳过数、OneCycleLR 是否被改写）科研（4）没碰，状态请向审查（6）问 [N05]。

**4.3 AutoBot nuPlan 留出集（留出线7b）**
- 7b 已签（23:12）。下一步按批准记录：写套用入口的连接代码并记摘要（必须在受保护构建开始之前），出受保护构建 WALK/EVIDENCE，写构建派发（含“只报确认侧录制清单的行数，须为 243”和清单摘要核对 e0a2073f…），已签批准记录随下一次推送加时间戳并在构建前完成；三样一起交来由统筹把关。负责人 23:20 已把这句发出 [N05]。
- 243 晚间连不上，场景转换要在 243 上做；构建开工前要 243 可达 [N05]。

**4.4 AutoBot WOMD**：读数已打开，原值在台账 14:26 条与写作备忘 8.20；周一 12-07 组会稿负责人还没要 [N05]。

**4.5 MTR、NDPNet/DenseTNT**：12-06 晚间没有经过科研（4）的交付；估计时刻见 [C01] 第 4.5、4.6 节。NDPNet 第三颗放行单要在 12-07 19:30 前签 [N05]。

**4.6 服务器**：241 约 20:28 恢复，SSH 要低频；142、118 可连；243 不通（执行方报告，晚间）[N05]。

## 5 开场先补核：科研（4）前几轮没核的

请先补这几项，每项给出“读了什么、结论有没有变”，再回负责人：

1. 08 B 部分：部署脚本本体（462,245 字节）、记录构建器、两个本地替身测试没读，只核了运行产物和回读；它们由审查（6）放行单的执行摘要绑定 [C07][N06]。
2. 22:39 那轮：审查（6）的准备记录 04 答复 [C11] 和 08 B 部分放行单的正文没读，只核了摘要、回执和负责人裁定存档 [N06]。
3. 建缓存 r4a：只读了限速脚本的逐行差异；控制器、repack、稽核、部署 2 生成器四份 diff，补充 A [C10] 全文，演练 98 例的全表没读 [N06]。
4. 7b：第 2、7、10 项原件（CL966、CL967、CL965/CL952）这次没重读；`confirmation_recordings.csv` 是 243 段而非 874 段，是按切分报告表格结构的推断，构建第一步的行数核对会验证 [C12][N06]。
5. CL807 07 的结束时刻是线性外推，等 CL462 接续的实测 [N06]。

## 6 科研（4）犯过的错与教训（请自己设防）

- 收件会话叫错：照搬旧名册，把 Wayformer 线的问题发给审查（5），负责人纠正后才改发审查（6）。教训：会话名按最新交付里的收件行核，拿不准就说 [N03]。
- 编造摘要（最严重）：22:13 给出的 GO 审查摘要只核了前 16 位（`cut -c1-16`），后 48 位是编的；22:36 记台账更正。教训：任何摘要都打印完整 64 位，只从完整输出里抄，计算摘要的命令不和使用它的步骤放同一批 [N03]。
- 首轮读得不全：把文件列为“未读”就下结论，负责人要求补读后才读完。教训：首轮就读完决定所依赖的文件 [N03]。
- 给负责人的签署模板里留了占位“（您写实际时刻）”，负责人原样发出，签署时刻只能由 7b 线按收到消息时刻记。教训：给负责人转发的文字必须是可直接发出的完整文本 [N03]。
- 在 T5 根用通配符找文件（第 1 节），工具拒绝。教训：找不到的文件问负责线或负责人 [N03]。
- 22:58 建议 CL807 08 门马上开、与 07 重叠时，没有在同一轮说明它会让建缓存 phase B 的第 3 步顺延到 08 分片结束；23:07 才摆出这个取舍。教训：建议一条线开工前，先读其他线对它的暂停规则（补充 02 第 1 条），在同一轮说清 [N03]。
- 台账笔误（“0 7”）和一次写入请求字段多了空格。小事，写完看一眼返回 [N03]。

## 7 你的第一步

1. 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下。
2. 调用 skill research-core，再按 delivery-gate-procedure 第 0 节恢复状态：先台账（Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU；17:43–23:15 的条目在快照 [C04]，之后的在文档末尾；整读太大时用 Drive 文本导出存成文件再用脚本切片），再记忆 `/areas/research-lines-status-1204.md`（接近容量上限，写前先重读，必要时另开续篇文件），再研究日志（13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk，到第 171 节），再写作备忘（Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`）[N06]。
3. 申请 T5 文件夹权限（只申请 `D:\Codex\2026-10-23\task-5`）。
4. 做第 5 节补核；再出一张各线精确进度表（每行写来源文件或台账条目和观测时刻；不知道的写“未知，问某会话”，不要估成已知）；然后回负责人。
5. 今晚到明天有时间点的事：约 00:45 CL807 07 分片结束 → CL462 接续的合并与 S5 交付；08 分片结束 → 叫醒建缓存执行开始第 3 步；留出线7b 的连接代码 + WALK/EVIDENCE + 构建派发；NDPNet 第三颗放行单 12-07 19:30 前；Wayformer 06 统一验收提给负责人；五模型两数据集关键路径表（负责人点名最重要）[N05]。

工具用法照 [C01] 第 7 节：v6 入口 `python3 -B gate_all.py 草稿 --t5 ROOT --expect-sha 摘要` [C03]；台账写入用 insertText + endOfSegmentLocation {tabId:"t.0"}，时间抄自紧邻上一次的 `TZ=Asia/Taipei date`；计算放在 Claude Science 里（设备上的那份是看不到 T5 的虚拟机，数字可以直接输入）[N06]。

```claims
C01 | sha | T5\cl994_handoff_keyan_4\HANDOFF_CL994_KEYAN_4.md | 709cb247be9832aeab7e06dba02e6b14c9ad02bfd25fbb2ec4dae3c68608f9f2
C02 | sha | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 115f54cd931da0492e6c43ad42a2d6eb30687a863ce924de5c3820dee1f04757
C03 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C04 | sha | T5\cl1000_handoff_keyan_5\LEDGER_SNAPSHOT_20261206_1743_2315.txt | ab9e5787adaaa84dd45d19692e41fad7ea587837bc2310c250408d996f962a9a
C05 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C06 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C07 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_RUN_20261206_02.md | ad8582c620fabd669d05c0aae6085d7e47d949217477cef92d4bd3fc403ff0cf
C08 | sha | T5\cl788_wayformer_ledger_stage_b\records\s08_disposition_142_copies_20261206_02\DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | ad03b09411ae5cd8eff6ca4e985e83979085dabaa9ad70b3814e559775a16bb7
C11 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 033e4d7f87a1e5a7683ff2a21c60ba98fc898acb5ec609b0bfe36661560975f3
C12 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C13 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
N01 | nocode | name, role and the reason for the handover, set by the owner's message of 2026-12-06 23:20 in this chat, quoted in section 0; no statement about code
N02 | nocode | owner's standing rules and rulings of 2026-12-06 as recorded in his saved preferences and in the ledger entries of that evening (snapshot C04); times are given inline
N03 | nocode | the outgoing coordinator's own observed mistakes and procedures of 2026-12-06, each recorded in the ledger entries of the snapshot C04 or in this chat
N04 | nocode | session names and roles as they appear in the deliveries the owner forwarded on 2026-12-06 and in the ledger snapshot C04; no statement about code
N05 | nocode | line status, estimates and open items as recorded in the ledger entries 17:43 to 23:15 of 2026-12-06 (snapshot C04); server states are executor readings; schedule times are estimates with their basis stated inline
N06 | nocode | items the outgoing coordinator did not read, as stated in its replies and ledger entries of 2026-12-06 evening; document locations and tool notes from research-core section 6 and this session's practice
```
