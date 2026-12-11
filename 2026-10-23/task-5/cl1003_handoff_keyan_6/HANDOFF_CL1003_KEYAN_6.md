# 交接：新统筹会话「科研（6）」

级别 1 - 写错的代价是新会话按错误的归属、进度或排卡做统筹，或越界读文件；恢复途径是按本文件所列原件、台账快照和台账末尾重核。本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-07 18:50，会话「科研（5）」（统筹）。它接替的交接件是 [C01]，[C01] 又接替 [C02]。提交检查用审查工具 v6 [C03]。T5 = D:\Codex\2026-10-23\task-5。本文件夹里的台账快照 [C04] 收的是台账自 2026-12-07 11:43 条到 18:43 条的全部条目（Drive 文本导出），是本文件第 2–5 节的原始依据；12-06 23:15 至 12-07 11:38 的条目在快照 [C05]。

## 0 你是谁，为什么换会话

- 会话名：科研（6）。负责人按这个名字称呼你；你接替「科研（5）」做统筹。负责人 18:46 的原话逐字存在 [C06]。
- 职责与前三任相同（[C01] 第 0 节）：负责人转来交付时，独立精读、逐条核对、重算、把关，告诉他怎么回复、发给哪个会话；同步台账、研究日志、论文写作备忘和记忆；提出跨线问题、排卡与关键路径。你不连服务器，不执行；派发通常由各线的负责会话写 [N01]。
- 负责人每轮都要你真正调用 research-core（常加 Claude Science），首轮就逐条精读，回复用中文，路径和摘要放在同一个 bash 代码块里，会话名要叫对 [N02]。

## 1 第一步之前：一定不能打开的东西

[C02] 第 1 节与 [C01] 第 1 节的全部禁开条目照旧，从你的第一条命令起生效；请先完整读这两节再动手 [N02]。12-07 补充三条：

- T5 根目录不要列，也不要在根上 find、ls 加 grep、通配。科研（5）今天犯了两次（13:17 用 find 找把关记录；15:3x 用 ls 加 grep 找 cl992 文件夹），两次都被工具拒绝。找文件的正确做法：先在台账的 Drive 文本导出里搜文件名，台账条目和交付的 claims 块里通常写着完整路径；再不行就问负责这条线的会话 [N03]。
- 名字含 truth 的 CL240 原件文件夹不打开；CL1001 的替身未来比例绑定的是 CL243 原样复用的 cl240_core.py（00ddbf73…），不需要打开 CL240 [N02]。
- 留出集的登记 v1.0 只按文件名直读指定行，不列它所在的文件夹 [N02]。

## 2 负责人 12-07 的话（逐字原件见 [C04]、[C05]、[C07]、[C08]）

- 11:34：同意工作主线句（写作备忘 8.21）——“对一个冻结的预测器，事后选择输入得到的空间，主要来自用实现的未来做挑选；决策时能兑现的部分，基本等于同等信息下对输出的修正”；后面的实验都要先去验证这句话；“我们不承认我们的分量轻或者说没创新，我们只需要把故事线讲好，把结论边界说清楚就行” [N02]。
- 12:40：NDPNet 与 DenseTNT 只做 WOMD；WOMD 噪声范围等吞吐实测后再定；Wayformer nuPlan 加开发集真值安慰剂供体比值；minADE6/FDE 写进未冻结文本；留出构建资源问题“我的要求是快速完成，而且完成的要干净，你到时候看着决定就行” [N02]。
- 12:59：AutoBot nuPlan 留出集不补登记，但在同一次唯一接标签里补做这些实验（“相当于我们把论文审稿rebuttal要补的实验提前了”）；取消 243 的 50 GB 上限，“同意”。[C04][N02]
- 13:49：“签”——签 CL807 07 生产放行单 r2，批准记录加写失鲜停机后按续跑文件续跑一句 [N02]。
- 13:56（最重要的新规矩）：“同意，以后就这样，越快速越好”。重流程只用于：留出集唯一接标签、WOMD 每颗一次真值读取、登记的确认性终点与读法、标为确认性或预登记的论文结论、多天训练与长时间生产。开发集探索性分析、次要指标、描述表、附录实验、用已存结果再算、工程问题直接做：一页派发只写科学约束；开发集真值读取走 check_split 并记访问日志，不写未签文件、不要负责人签字；统筹只核结果、台账记一条，不出把关记录、不走 v6 提交门；结果标探索性。逐字副本见 [C08] [N02]。
- 14:11–14:22：组会内容用句子不用 PPT；GitHub 周报“用三句话来概括”，放 Markdown 结果表；他问过结果是否只有 AutoBot、收益占事后空间多少 [N02]。
- 18:45：Wayformer WOMD 建缓存第 4 步的转发文字已发出（第 4.3 条） [N02]。

## 3 会话名册（12-07 所见）

- 「Wayformer 装批修订审查（6）」：Wayformer 全线审查（CL807 噪声生产、CL788、Wayformer WOMD） [N04]。
- 「CL462 接续」（Claude Code）：142 上 Wayformer nuPlan 08 处置与 CL807 07/08 门、07 生产的执行方 [N04]。
- 「Wayformer 07/08 打分准备」：CL1001，07/08 的 F3 与登记打分、Δ_WF 锁定、开发集替身未来比例 [N04]。
- 「Wayformer WOMD 缓存构建执行」：CL992-S3 phase B 执行方 [N04]。
- 「留出线7b」：AutoBot nuPlan 留出集整条线；「留出H5前提」：受保护构建 CL999C 的执行方 [N04]。
- 「MTR nuPlan 执行会话」：MTR nuPlan 吞吐测试；MTR WOMD 归「Wayformer 装批修订审查（4）」那条线 [N04]。
- 「NDPNet和DenseTNT训练准备（2）」：NDPNet/DenseTNT [N04]。
- 「最小读数与关键路径」：CL1002，已交付，科研（5）12:19 把关接受 [C09] [N04]。

## 4 各线进度（服务器状态都是执行方读数；时刻是估计时写明依据；“未知”就是科研（5）没有收到后续）

**4.1 Wayformer nuPlan / CL807（CL462 接续、审查（6））**
- 07 生产放行单 r2 已签（13:49），批准版放行单 35c620da… 与批准记录 31dbdd2b… 科研（5）14:00 核过。MIG 上的次序：08 GPU 链退出 → 07 对照 → 08 对照 → CL137 写回比较 → 07 生产 [N05]。
- 08 链的退出时刻是执行方外推的 14:05–14:15；之后三个对照、CL137 和 07 生产是否开始，科研（5）没有收到读数：未知，问「CL462 接续」 [N05]。
- CL1001：替身未来比例按补充 02（c25fe93a…）在真实 Δ_WF 锁定 JSON 生成并记摘要后直接读，每颗一次、记访问日志、不签字；14:02 执行方读数 P7 通过，06 的 P8 第二部分在 241 上跑。Δ_WF 是否已锁：未知，问「Wayformer 07/08 打分准备」 [N05]。
- Wayformer 06 统一验收的次序照负责人 12-06 的话：08 证书与处置 → 07/08 F3 与登记打分 → 锁 Δ_WF → 再打开策略收益 [N05]。

**4.2 AutoBot nuPlan 留出集（留出线7b、留出H5前提）**
- CL999C 受保护构建 13:16 放行；13:47 停止报告 01（派发漏了 splits 子目录）后出补充 01 续做。18:43 台账条（执行方口头读数，未核）：243 段 13:48–16:47 完成，清单 243 行、摘要 e0a2073f，锚点与场景 4817，删除 0；241 作业 16:59 启动 [N05]。
- 正式报告到后把关时看两点：无锚点录制数（4817 < 4860 的差）、overlap20 重合数指的是哪一个整数 [N05]。
- 留出读取之前，留出线7b 要交一份带时间戳的补充分析计划（在读取 WALK 之前），内容见 [C04] 13:00 条；六模态是否保留在账本里由留出线7b 核 [N05]。

**4.3 Wayformer WOMD 缓存（CL992-S3）**
- 第 3 步：100/100 分片、P4 100/100（48,879 行）、X2 PASS。科研（5）18:4x 已按路径打开 STEP3_RESULT.txt 核对（[C10]，摘要与执行方报告一致，内容与报告一致）[N05]。
- 18:45 负责人已转发：直接进第 4 步（pre），启动脚本不在本机演练、直接在 142 小规模试跑；超过一小时的步骤在服务器端后台可续跑；第 5 步（P7）完成后一起交付 [N05]。

**4.4 AutoBot WOMD**：读数已打开，原值在写作备忘 8.20 与 READINGS.json（1bfb444a…）。五个 FDE 聚合量是否在 241 各颗输出里：未核 [N05]。

**4.5 MTR**
- nuPlan：r4（tree_4）只差身份记录一行与两处路径，14:27 接受；吞吐测试 06 预计 12-08 02:31 跑完（执行方外推）；12-08 01:51 那次复查只在该会话当前上下文里，会话重启就丢，明早要负责人问一句。正式报告里验收项 T1.4 必须至少有一处是运行时从 torch 读回的实际精度 [N05]。
- WOMD 06：a0012 在 241 断联前已停在第 31 轮（退出码 1，POLL_LOG 03:47:34，执行方读数）；241 下午已恢复，是否已从最后归档检查点续跑：未知，问「Wayformer 装批修订审查（4）」 [N05]。

**4.6 NDPNet/DenseTNT**：只做 WOMD（12:40）。[C01] 第 4.5 条写 NDPNet 第三颗放行单要在 12-07 19:30 前签，今天没有经过科研（5）：状态未知，开场先问「NDPNet和DenseTNT训练准备（2）」 [N05]。

**4.7 总体**：关键路径与最小读数见 CL1002 交付 [C11][C12]。科研（5）12:19 把关时记下的张力：nuPlan 开发集 S − N6 为 +2.50，带在 0 上；若留出集 S − N6 的带也在 0 上，主线后半要写成“修正拿到大部分，选择仍有小的正增量”。主线前半在 nuPlan 上目前只有开发集证据（AutoBot 已有，Wayformer 待做） [N05]。

## 5 开场先补核：科研（5）前几轮没核的

请先补这几项，每项给出“读了什么、结论有没有变”，再回负责人：

1. 审查（6）11:14 的 07 第 6 步把关记录 GATE_CL807_S07_STEP6_PREP_20261207.md（7e566d81…）科研（5）没核；后来 r2 取代了 r1 的问题，可能已无影响，确认一下 [N06]。
2. 08 链 11:49 的状态原始输出（CL807_S08_GPU_CHAIN_STATUS_05_RAW.txt）没核；13:51 观察到 cl807 文件夹 12:35 后没有新的 08 链状态文件，原因未查 [N06]。
3. CL999C 18:43 的口头读数（第 4.2 条）待正式报告 [N06]。
4. CL1001 06 的 P8 第二部分在 241 上的运行（执行方报告） [N06]。
5. AutoBot WOMD 五个 FDE 聚合量在 241 各颗输出里有没有（第 4.4 条） [N06]。
6. 241 SSH 的确切恢复时刻没核，只从 13:03 的执行方读数推知已恢复 [N06]。
7. 组会稿里给负责人的 WOMD 收益占事后空间比例（校准 8.7%、N6 − S0 29.2%、S − S0 30.8%、N6 − C-eval 20.5%、S − N6 1.6%）是科研（5）从 READINGS.json 心算整理的，没有存脚本；用到任何文件之前，在 Claude Science 里用脚本从 READINGS.json 重算一遍。另外 17:19 向负责人解释 N6 时说 WOMD 上的层主轴主要是沿行驶方向，这是从 nuPlan（CL240、CL247）推过来的推断，WOMD 上没核；模型自身 S0 的 ADE（相对尺度）也没读 [N06]。

## 6 科研（5）犯过的错与教训（请自己设防）

- 在 T5 根上找文件，一天两次（第 1 节）。第一次后已记 TALLY，第二次照犯，说明“记住规则”不管用。改法：要找的文件先在台账导出里按文件名搜路径，本次 STEP3_RESULT.txt 就是这样找到的 [N03]。
- CL999C 派发漏了 splits 子目录：路径取自自己 12-06 的读数记录而不是原件。教训：派发里的路径一律从原件或执行方的 claims 块读 [N03]。
- 把次要指标的截止点说成“受保护构建之前”，实际是“留出集那一次接标签之前”。[N03]教训：说某件事的截止点前，先找到规定它的那句原文。[N03]
- 留出集要不要补登记，先给了建议、读了登记原文后才改主意。教训：涉及冻结登记的建议，先读登记再开口 [N03]。
- v6 门的三次拒绝：标签放在行尾而不在句末、手打时刻（要用 2026-12-07 18:50）、放行类记录缺访问块。教训：写之前照一份已 PASS 的同类文件的格式（本文件照 [C01]） [N03]。
- 审查（6）写补充 03 前没重列 records，漏看负责人 11:03 的裁定，被科研（5）12:01 查出。教训：写给负责人或执行方的文件提交前，重列本线 records 里比上次阅读新的文件 [N03]。
- 13:56 规矩之后，仍有执行方按旧规矩写未签文件等签字（CL1001 14:01）。教训：转发时把新规矩写进去，轻类项不再出把关记录 [N03]。

## 7 你的第一步

1. 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下。
2. 调用 skill research-core，再按 delivery-gate-procedure 第 0 节恢复状态：先台账（Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU；今天的条目在快照 [C04]，之后的在文档末尾；整读太大时用 Drive 文本导出存成文件再用脚本切片），再记忆 /areas/research-lines-status-1207.md，再研究日志（13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk 最后几节），再写作备忘（Claude Doc https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV，8.20、8.21）[N06]。
3. 申请 T5 文件夹权限（只申请 D:\Codex\2026-10-23\task-5）。
4. 做第 5 节补核；再出一张各线精确进度表（每行写来源文件或台账条目和观测时刻；不知道的写“未知，问某会话”，不要估成已知），并对照 CL1002 关键路径表 [C12] 标出谁在关键路径上、余量变了没有；然后回负责人 [N05]。
5. 有时间点的事：NDPNet 第三颗放行单 19:30（先问状态）；CL999C 正式报告；08 链 → 三个对照 → 07 生产；Δ_WF 锁定 → 替身未来比例三次读取；建缓存第 4–5 步；MTR WOMD 06 续跑；MTR nuPlan 12-08 01:51 复查与 02:31；留出补充分析计划；minADE6/FDE 写进未冻结文本（Wayformer WOMD 模块②、NDPNet/DenseTNT 合同 r3、Wayformer nuPlan 第二轮、MTR WOMD 读取器）[N05]。

工具用法照 [C01] 末段：v6 入口在 [C03] 所在文件夹，用法是 python3 -B gate_all.py 草稿 --t5 ROOT --expect-sha 摘要；台账写入用 insertText 加 endOfSegmentLocation（tabId t.0），时间抄自紧邻上一次的 TZ=Asia/Taipei date；轻类项按 13:56 规矩只核结果、台账一条 [N06]。

```claims
C01 | sha | T5\cl1000_handoff_keyan_5\HANDOFF_CL1000_KEYAN_5.md | 3ad367cf666928c1a5c48b24f468e9f40b86c5d7307e6fbfbd04fb792c9a1eb1
C02 | sha | T5\cl994_handoff_keyan_4\HANDOFF_CL994_KEYAN_4.md | 709cb247be9832aeab7e06dba02e6b14c9ad02bfd25fbb2ec4dae3c68608f9f2
C03 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C04 | sha | T5\cl1003_handoff_keyan_6\LEDGER_SNAPSHOT_20261207_1143_1843.txt | bbcd1ad8e0b59053b7f61bf0be76ee32c3592c25392258bc1c8fa8232912b6fc
C05 | sha | T5\cl1002_min_readings_critical_path\LEDGER_SNAPSHOT_20261206_2315_20261207_1138.txt | e71dd97faea148af1feb85d9540755bbb1c4e7d9395a4a3cbb49287b159e6725
C06 | sha | T5\cl1003_handoff_keyan_6\OWNER_MESSAGE_20261207_1846.txt | 6b6db1f1af802b9345a4a85a22ec1686b0f01046d808f07f79baaa74bc5e04e3
C07 | sha | T5\cl1002_min_readings_critical_path\OWNER_MESSAGE_20261207_1134.txt | 80fc1c94815dcd2161ceada389f004fad11ed7f74096b696dd01b1f84974997b
C08 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\OWNER_RULE_DEV_EXPLORATORY_DIRECT_20261207_REVIEWER_COPY.txt | 21365c8c5c84ca816df11a8aec688dcaa35472ca54524c3f82bfbb811a870609
C09 | sha | T5\cl1002_min_readings_critical_path\GATE_CL1002_DELIVERY_20261207.md | 436ba8a1b9ffc15c69b2bbb6e1f69a1a22f76c7689e0018a1efb05898999a53d
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RESULT.txt | b6ee8206ac145dfd8abe45f6c1468f7c8e8c6b0099dcc2a26b307eb3881c0335
C11 | sha | T5\cl1002_min_readings_critical_path\MIN_READINGS_20261207.md | ae61c0c5a75c6437311a61a47c507af8687ed766969d60bf0e5a4ad651466f1e
C12 | sha | T5\cl1002_min_readings_critical_path\CRITICAL_PATH_20261207.md | b9edee52328b981dce6a9ad1961e1a9e3aeb38aaa27a502a3045438da5f9cf4b
N01 | nocode | name, role and the reason for the handover, set by the owner's message of 2026-12-07 18:46 recorded in C06; no statement about code
N02 | nocode | owner's standing rules and rulings of 2026-12-07 as recorded in the ledger snapshots C04 and C05, the verbatim copies C07 and C08, and his saved preferences; times are given inline
N03 | nocode | the outgoing coordinator's own observed mistakes of 2026-12-07, each recorded in the ledger entries of snapshot C04 or in this chat
N04 | nocode | session names and roles as they appear in the deliveries the owner forwarded on 2026-12-07 and in the ledger snapshot C04; no statement about code
N05 | nocode | line status, estimates and open items as recorded in the ledger entries of 2026-12-07 (snapshots C04 and C05) and in C10; server states are executor readings; schedule times are estimates with their basis stated inline
N06 | nocode | items the outgoing coordinator did not check, as stated in its replies and ledger entries of 2026-12-07; document locations and tool notes from research-core section 6 and this session's practice
```
