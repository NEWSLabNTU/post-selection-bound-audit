# 科研（10）｜CL1313 后主线执行指令
Tier 2 - 调度失误可能耽搁一次性作业。保留原运行及收货证据，问题限定到受影响的步骤。
Action: none

致交付 [CL1313 总报](D:/Codex/2026-10-23/task-5/cl1313_keyan10/SUMMARY_CL1313.md) 的科研（10）。编制于 2026-12-16 23:43:08（台北），依据[主线总表独立复核](D:/Codex/2026-10-23/task-5/cl_mainline_review_1313_20261216/REVIEW_CL1313.md)。**我转发本稿即确认下述条件调序。** 本稿调整已批准任务的优先级，不新增实验、开件、评分或切源许可。[C01][C02][C03][C04][C06][C07]

**目标是尽快取得继 AutoBot 之后第二、第三个模型可写进正文的正式数字。** Wayformer、DenseTNT、MTR 谁先满足原科学合同就先送正式读取，获准即执行。AutoBot 多对象留出同时推进。各原端现在并行推进，不等另一条线交付。12/20、12/29 是加速目标，过后照常完成。[C07] 第 7–18、80–98 行

| 现在并行做 | 本轮要解决的问题 |
|---|---|
| Wayformer 原端与读取端 · 241 | 放卡前完成除 WF-O 实件外能办完的全部首读准备。给出正式首读申请或尚缺的具体证据。 |
| DenseTNT 原端 · 118，接收端 · 241 | 现在落实末颗落点和实际空间。原任务放卡后，能生产的批次立即生产，交接端提前准备。 |
| AutoBot 原留出端、CL253 与科研（10） · 241 | 查清最大分片、实际内存、配额和隔离，给出 H 何时可以核验并连续接卡的判断。 |
| MTR WOMD 原端 · 139、241 | 保持 06、07 原跑，准备 08 及训练校正。收一颗验一颗，不等齐再查共同问题。 |

## 一、241 GPU0 的接卡决定

以下接卡规则在 MTR WOMD 06 原回读、科学验收通过且实际放卡后适用。原机、原卡、原构建不变。**在开始 H 或预记 WF-O 之前定好顺序**，不打断已开始的尝试。[C08] 第 1–5 行，[C09] 第 16–20 行，[C10] 第 1–6 行，[C11] 第 22–26 行

| 放卡时的实际条件 | 直接执行的顺序 |
|---|---|
| **WF-O、HP07 都能启动，Wayformer 只差 WF-O 的实际产物** | **WF-O 先做。** 按原令完成三颗生产与独立回读，随即交卡给 HP07，不等首读审批或评分。**无需再次申请调序。** |
| HP07 已就绪，WF-O 未就绪或首读另有实质阻塞 | HP07 优先，完成后接 WF-O。不得为等待 O 程序准备而空置卡。 |
| HP07 未就绪，WF-O 已就绪 | 算入装载、回读和交卡，空档足够就立即插入 O。空档不够则沿用 HP07 优先，待两项均就绪时按上两行判断。 |
| 两项都未就绪 | 同时排障，报最早解除时间和依据。可独立做的 CPU 工作继续。 |

“只差 O”指与 O 无关的代码、独算、受限出件及现场准备均完成，只剩依赖 O 的核验、最终绑定及首读签署。无需先拿到依赖 O 的签署。仅在表中第一种情形，原令的 HP07 优先及再次请示要求由本次决定替代。若程序绑定旧顺序，只更新并复核受影响部分。若 O 异常，保留原号，确认安全放卡后继续 HP07。[C06] 第 28 行，[C07] 第 55–62 行，[C08] 第 4 行，[C09] 第 16 行，[C10] 第 4 行

**排程依据。** 23:41 的 06 为 3,160/5,858 窗、1,748,851/3,150,786 动作。按续跑累计速度推算 12/19 13:52 完算，假设两小时收尾，约 15:52 放卡。O 纯前向约 0.182 卡时，先做约到 16:03。若排在 HP07 的 30.38 或 56.88 卡时之后，约到 12/20 22:26 或 12/22 00:56。另计 H、装载、读写和验收。用现场更新，分别报交卡时刻和正式可读时刻。[C05] 第 26–65、93–97 行，[C09] 第 20 行，[C11] 第 30 行

### Wayformer WOMD 现在就办

- 六件私表已在 241 隔离收齐，人工正控已完成，不重传、不重跑。按 FIRST_READ 对照实际调用，补第 7 项完整跨种子分析、父端、独算、故障后无关分量留证及受限出件。按 v0.6 第 164–170 行一次锁定三读口径、程序和判句。辅助噪声与曲线的实际出数不挡首读。[C01] 第 25–31 行，[C16][C17][C18][C19]
- WF-O 按原批准在 241 GPU0 上依次执行 06、07、08。生产与回读逐颗用独立清洁解释器。核三颗共 445,404 个动作、空窗、同窗末槽与 S0 的同输入及实际批摆放。数值差异与顺序效应分列。既有数据与程序只补受影响的证据。[C07] 第 60 行，[C09] 第 16–20 行，[C16] 第 33 行
- 首读材料齐备即单独送我，不等其他线。保留 5,867 到 5,858 的资格与九项例外核对。在各自获准范围内，先核三颗非标签证据。首读另获准、逐颗通过可用性门后，才在同次使用对应训练件和 12b，未过门不开。授权、CPU、内存和隔离允许时，正式首读与 HP07 前向并行，不能挤占已核给 HP07 的资源。[C19] 第 21–29、37 行，[C24] 第 5–9 行

## 二、DenseTNT WOMD 现在处理 118 的实际盘量

**06、07 成账后须保留，分批仍要给 08 留出实盘空间。** 23:41 原子集 200/288 片。两盘约 41.008、61.894 GB。按 CL1313 原假设，默认方案差 2.015 GB，末批备选仍差 14.65 MB，尚未计新增写入与整窗分配。按近四、六个完成间隔推算，原任务约 12/17 12:54–13:21 完算。若立即接续且无停顿，按理想 14.39 小时算，约 12/18 03:17–03:45 到生产端，另计实际 I/O、总检和交接。[C05] 第 67–99 行，[C01] 第 33–35 行，[C22] 第 3–11 行

1. **现在落实空间。** 按两盘分别核有效配额、块、inode、并发写入、实测峰值和整窗切分，给出 06、07 落盘后 08 的位置和净缺口。按已有权限迁移确无依赖的本组冷数据，核实副本与实际释放量。上次 2.66 GB 已计入现值，原单件删除许可不外推。若确需额外删除，一次列清对象、保留副本和可释放量。不得动在用输入、旧账、训练件及收货证据。[C20] 第 7–11 行，[C23] 第 4–6 行，[C36] 第 26–28 行
2. **放卡就接续。** 核 288 个唯一完成标记、三颗总检、双路退出与两卡释放。能同批且保得住 B2 启动条件就走原方案。否则 B2 独立就绪即先做，收货后重算 B1，能做 06、07 就先做。只在前两颗及 B2 验收后、默认方案不可行、实测支持时，末颗才用原 25/15 GB 方案，另计至少 2.5/0.5 GB 竞争写入。沿用已核的同版清单，不重复扣已落盘件。[C08] 第 8–13 行，[C09] 第 24–30 行，[C20][C21][C22]
3. **下游同步准备。** B1 原生六路 60 帧、原始对数分数和独立回读不变。B2 限原训练域。三颗两项全收后，B3 经已选私人 Lab Drive 目录逐颗一次交给 241，初始身份绑定后用服务器端接续。先核真实父进程、全程时限、初始至少 51.42 GB 加开销、每颗前至少 32 GB 和接收空间。35 B 小样不能证明约 29 GB 的正式吞吐。三颗全量独立回读对账后直接接 B4。私表、B5、切源及正式读取提前准备、分项另决，保持 CL1205。[C20] 第 13–15 行，[C21] 第 20–25 行，[C24] 第 11–29 行，[C25][C35]

## 三、AutoBot 多对象留出同步推进，先用证据解决内存

23:41 的 241 可用内存 101.906 GB，扣 74.833 GB 基底和三颗部分量 6.649 GB，约剩 20.425 GB，仍须覆盖其他开销。此前 44.055 GB 是按单窗最多约 302 万个动作推得的两项极端预算，不能据此断定实机必然不足。[C05] 第 97 行，[C12] 第 15–37 行，[C13] 第 11–15 行

1. **先查现成非敏感凭据。** 确认旧传输清单、保管回执或原生产统计是否覆盖同版三颗全部单窗分片。若能确认最大文件字节 M 和原未压缩格式，单窗动作数可用 floor(M/7233) 限定，原始分片和一个轨迹临时副本合计可用 2M 限定。只替换对应两项，同时重算三个 CPU 子进程的重叠开销。[C03] 第 53 行，[C14] 第 79–106、162–168 行，[C15] 第 86–94、212–230 行
2. **缺 M 就直接处理这个缺口。** 原权限已覆盖时，由原端在原域只核准许范围内的文件大小，回传覆盖件数、最大值及绑定依据。确实超范围时，立即把冲突原文与一次最小元数据申请给我，不等整轮报告。不要为估算打开分片、索引、历史拟合件或消耗 H。若实际仍不足，优先消除重复缓冲并复核改动，不缩菜单或改变数值口径。[C10][C11][C12]
3. **给出实际能否开 H 的结论。** 同步核 CPU、GPU、共享只读、隔离、无写者、描述符、配额、逐件预记和峰值。安排好从 H 到前向的连续时段后，按原号由同一父端核 15 项，三颗 CPU 全部通过 56 项布局、17 键和 23 项投影后再依次放行权重。原摆放 O、统一摆放 U 各 9,446,433 行，重选至多增加 36,729 行。分列历史 H→O、O→U、H→U，区分固定选择、首选切换、出手变化及组合重选。对 k＝2、3、5 分别独算 S_k−N6、S_k−S 的点值偏移上界。无标签核查不能代替 Q6、真实收益或双带判读。[C07] 第 64–76 行，[C10][C11] 第 22–26 行

## 四、MTR 及其他并行安排

- **139 是 MTR WOMD。** 07 的 F 已收，23:41 单行 C 已有 136 窗、86,057 动作。按含启动的 29.30 动作/秒，假设 08 同速，07、08 顺排约 12/18 06:44、12/19 17:12 收齐。现在就落实 08 盘位，优先 NVMe，必要时按原同机选择器分盘。07 两臂回读、退出、科学核验通过且排除共同错误后直接接 08，不等 241 的 06 验收。[C05] 第 3–25、95 行，[C27] 第 9–25 行
- **目前不共卡。** 若 HP07 明显后移、06 提速或 07 速度改变，再用实际进度比较单颗、三颗及含训练校正主表的净提前量。确有净收益且仍能重叠才单报改序，不试启 08。逐颗核首选、六路按位和 64 同号超 1 mm 的并集明细，另核次序、集合、A 和 W。241 的训练校正 a02 同时备妥，按原优先级在 HP07、O 后衔接。[C26] 第 12–32、51–58 行，[C27] 第 19–25 行，[C28] 第 11–22 行，[C37] 第 63–78 行
- 142 的 MTR nuPlan 07 自然完训，08 不恢复。Wayformer nuPlan 继续原范围准备，首次成功锁号不变。243 的 NDPNet 沿原队列和原 V，噪声暂停，无噪声准入分开核。133 不因临时空闲拆换比较两臂。AutoBot 多对象 WOMD 维持结项。辅助实验只用主线用不上的资源。[C01] 第 49 行，[C07] 第 96 行，[C30] 第 93–118 行

## 五、按论文证据交付，减少往返

**第一份获准正式读数就给正文双基线表。** 五模型、八个模型与数据集组合分别回答事后选择空间、同信息修正及实际换对象增量。 同颗、同窗、同折、同支持，按 ADE 降低为正，单位 mm。逐颗与合格合并分报，沿用原门、Δ、配对重抽和独算，保留负值、未定与缺格。分别标明 WF/MTR 的 F0-36 和 K31 的 F0-29，不相加区间端点，不按结果择账，不把差值分解解释为因果。[C07] 第 80–90 行，[C16] 第 64–86 行

| 正文问题 | 同次报告 |
|---|---|
| 原校准贡献多少 | B＝C-eval−S0、W3＝C-train−S0、B−W3 |
| 同信息输出修正贡献多少 | W4＝N6−C-eval、N6−S0 |
| 换对象额外贡献多少 | W2＝S−N6、W1＝S−C-eval＝W4＋W2、S−S0 |

人工植入组中 W2 约 0.129 mm，已接近该构造的几何上界。同窗 S 对均匀替换的期望优势下界却约 61.39 mm。小 W2 单独不能判定选择失灵，事后上界也不能说明决策时可兑现多少。人工结果只作实现诊断。S 与同一出手窗全部合法替换均值的对照，以及 S−C-eval、S−N6 的收益集中性探索，只用既有获准输出。区分大位移与大收益，不补读、不加卡、不挡主线。[C03] 第 18–39 行，[C29] 第 3–6 行，[C30] 第 232–242 行

**执行和回报。** 沿用已有原端、独审与收货安排。工程适配、盘位、批次、常规修复在原权限内直接办，只复核差异及受影响的真实调用。新访问、正式评分、切源、冻结冲突或确需改序时，随就绪情况合并送我、分项决定。异常保留原号和证据，不擅自重试，不拖停无关主线。[C07] 第 92–98 行，[C08] 第 14–25 行，[C24] 第 21–29 行

交付先报新增正式数字、能支持的论文表述及限制。没有就明说。再用一张表交代各线真实起止、验收证据、唯一剩余阻塞、接手人、主机卡号、最早可算与最早可读时间及依据。重点报 O 接卡与 HP07 实际开件、118 末颗落点与真实生产、139 接续。**交付直接给我，由我转交主线总表。** 不自行抄送。长任务沿用原收货，不另加看守。[C06] 第 30–32 行，[C07] 第 92–98 行

### 执行依据

沿用 CL635、research-core、research-analysis 和 v6。下列为协调复核位置，T5 指 D:\Codex\2026-10-23\task-5。接手先用 nvidia-smi、ps 及原回执只读核占用和身份，按最新状态更新估时，不动他人进程。各正式入口、范围、输出与退出证据按原令，以下清单不扩权。文末按 C 编号附本机路径及 SHA-256。[C31][C32][C33][C34]

```access
CHECK | pc | T5\cl_mainline_next_after1313_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1313.txt
CHECK | pc | T5\cl1313_keyan10\SUMMARY_CL1313.md
CHECK | pc | T5\cl1313_keyan10\CLAIMS_SUMMARY_CL1313.txt
READ | pc | T5\cl_mainline_review_1313_20261216\REVIEW_CL1313.md
CHECK | pc | T5\cl_mainline_review_1313_20261216\CLAIMS_REVIEW_CL1313.txt
READ | pc | T5\cl_mainline_next_after1313_20261216\OBS_AFTER_CL1313.txt
READ | 139 | /home/thsxw/MT139-CL1311-07-a01/cold/certificate/LEDGER.jsonl # 原端仅核已提交窗和动作计数 [C05][C27]
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/run.log # 获准运行状态 [C05][C07]
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/commits # 原端仅计数、时间及 n_actions [C05][C07]
READ | 118 | /home/thsxw/dense_subset118_20261214/job.log # 进度和退出 [C05][C07]
READ | 118 | /home/thsxw/dense_subset118_20261214/done # 仅完成标记 [C05][C07]
```

```claims
C01 | sha | T5\cl1313_keyan10\SUMMARY_CL1313.md | bf1792d099f360ef642187710e0d55464c746ce9f9d33a0984e788473327f02c
C02 | sha | T5\cl1313_keyan10\CLAIMS_SUMMARY_CL1313.txt | 33dcaad9ca69d3271a00d84311de48823acdee01596825f3517278d4b01becdd
C03 | sha | T5\cl_mainline_review_1313_20261216\REVIEW_CL1313.md | b220de8acbc5c7c01c170246e6f410fe649e8198b21f9282873ed68b9b40861a
C04 | sha | T5\cl_mainline_review_1313_20261216\CLAIMS_REVIEW_CL1313.txt | 9690b732d6ef608aa0a5d07358e68ea6f3e1365bda94b589900032d8546e13c1
C05 | sha | T5\cl_mainline_next_after1313_20261216\OBS_AFTER_CL1313.txt | e1c60fa09abbd4e43f4113e848e053c3470751085b50353cbe6fa98c113e3666
C06 | sha | T5\cl_mainline_after_cl1312_20261216\FOLLOWUP_CL1312.md | 81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493
C07 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C08 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C09 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C10 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C11 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C12 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C13 | sha | T5\cl1313_hp_origin\sizing.txt | 8d8361dd539072cdc187e7d9bd9e987385bdafd42f2088fca7453f71cd2c2a29
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C15 | sha | T5\cl1312_hp_origin\changes\cl1307_hp_heldout\sources.py | 035b57895f5768abd4065b10a5131aaa546e980a857e836646fa4b8412435c04
C16 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C17 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C18 | sha | T5\cl1313_keyan10\wf\FIRST_READ.tsv | b915ebc39bcd4aeff11f5f81c603ae8745e57ac57d3fdf520a3eac836a3de18a
C19 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\REPORT_CL1313_DENSE_r2.md | 65b426d0d4d7a346624c07e63b311f727c039e0b01e1a28279ae935489cb5207
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\HANDOFF_CL1313.txt | 6606af6d4c1c82f9a938e789cd649f831897566be7d0d7bfa332bb29e75d2eb3
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\option08.txt | edb2c3d45de7117e647517d932a4a2d0e7838d5507ad5d083b7adbac498c57b4
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C24 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C26 | sha | T5\cl1313_keyan10\UPDATE.txt | 9c7416e4f22c85ca994382084134eb9d244d1cf4f62d2bdbd94a37e33415cf6c
C27 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C29 | sha | T5\cl1313_keyan10\DIAGNOSTIC.txt | 0de22842f2b06474f26c78202bb7e21d147622b9690c156600d717fa3c294024
C30 | sha | T5\cl_mainline_review_1313_20261216\OBS_CL1313.txt | 39aecd78ea8f7d15ab7b4bb0435d19b4d84d2e29a1c1ed119733540fec7b7275
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C32 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C33 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C34 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C35 | sha | T5\cl1313_keyan10\work\LAB_CHECK.txt | a2df3865be901d62f752b1487d9ce9c0362887c27206f8641289efef7753d4cd
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\PLAN_CL1311_118.txt | 2bbd5c43e9d85c592c55efa10f32864ddd1b4e3706d397c3b81ad53ec2a05b6c
C37 | sha | T5\cl1313_keyan10\work\late.py | 803cfc51da7bbc4633eb8cb52536f2a1f9bf7ade42eb484aba9c212006484172
```
