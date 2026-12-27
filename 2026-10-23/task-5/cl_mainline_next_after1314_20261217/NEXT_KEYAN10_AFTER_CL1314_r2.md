# 科研（10）｜CL1314 后主线执行指令 r2
Tier 2 - 调度失误可能耽搁已批作业。保留原运行和收货证据，问题只停在受影响的环节。
Action: none

科研（10），请接着 [CL1314](D:/Codex/2026-10-23/task-5/cl1314_keyan10/SUMMARY_CL1314.md) 直接推进。我同意[本轮独立复核](D:/Codex/2026-10-23/task-5/cl_mainline_review_1314_20261217/REVIEW_CL1314_r2.md)的建议。已批事项满足原条件就办，不重复请示。这份指令不新增数据访问、开封、评分、切源、删除或重试许可。[C01][C02][C03][C04][C07]

**争取 12/19–22 取得第二个模型、12/21–22 取得第三个模型可写进正文的正式数字。** Wayformer、DenseTNT、MTR 按实际就绪顺序送我审批，获准即读。AutoBot 多对象留出同步推进。日期只用于加速，按实测更新，过后照做。[C39] 7、94–97

## 四条线现在并行

| 原端与资源 | 现在直接做 | 下一次看什么 |
|---|---|---|
| Wayformer WOMD 读取端与原端，241 | 在 MTR 06 放卡前办完不依赖 WF-O 实件的首读工作 | 资格证据来自哪里，三项描述量落在哪张表，是否真只差 O。就绪即送首读。[C03] 18–36 |
| AutoBot 留出原端、CL253 与科研（10），241 | 落实连续用卡、主存、配额和原域隔离 | H 是否实际开件，三颗 CPU 是否通过，前向何时开始。未开就报具体原因。[C26] 34–41 |
| DenseTNT 原端，118 双卡与 241 接收端 | 现在解决 08 的盘位，同时备妥 B2 和 B1 首批 | 放卡后实际生产、落盘及回读，08 还差多少字节。[C29] 5–13 |
| MTR WOMD 原端，241、139 各 GPU0 | 06 与 07 继续原跑，备好 08 接续及训练校正 | 收一颗验一颗，07 通过后接 08，不等 06。[C35] 9–25，[C36] 16–28 |

## 一、Wayformer WOMD 先把首读接通

**1．先解决资格核验的先后顺序。** WF9 一次结清，九窗均命中规定异常，评分读取为零。它只证明排除原因。不能用缓存缺失、历史身份或异常推定第 21–50 帧全有效。[C10] 3–22、34–41，[C11] 15–19，[C08] 17–19

现候选在非标签预核路径 `prelabel → Source.census → claim_metadata_only_once → physical.census` 就需要未来有效位。67 件内未查到提供这些有效位的父端实现。清单外的 `native_link` 只负责绑定异常。请沿这条调用链处理。[C03] 24–32，[C13] 48–59，[C14] 26–32，[C15] 55–86，[C16] 15–28，[C12] 16–48，[C46][C49]

- **已有合格记录。** 查明同版、独立绑定、用途允许且覆盖全体的记录来源，按权限复用，在授权首读内核定资格。
- **没有合格记录。** 沿用旧 AutoBot 一次遍历办法。先完成三颗全部非标签核验，包括全集身份、WF9、F/O、顺序和映射。各颗正式首读另获准并独立预记后，才在其唯一一次扫描中核全体有效性，再评分。九个异常窗只取所需有效位，不取轨迹、不重演异常。主算和独算共用一遍，不填全真掩码。现在先接好代码，把顺序写入原首读申请。[C18] 285–319，[C17] 13–53，[C14] 123–158，[C08] 164–170
- 逐一对齐 5,867 个候选、九项异常与 5,858 个缓存窗。分母用原生排除前的合格总体，含合格后原生失败者。例外数不得超过 ⌊合格总体×1%⌋。分别报合格数、最终评分数和有标注数。全集字节序、最终序号和存储索引保持可对账。未标注与已标注空集分开。遇实际不符保留原号与证据，不能缩分母来对齐。[C08] 17–19、170，[C09] 17–21

**2．把三项描述量接到最终表。** 有现成出口就复用。现已找到最小 ADE 和首选末帧距离计算，六路最小末帧距离及最终汇总未查全。#12b 是纵向带符号误差，不能代替二维 FDE。[C03] 34–36，[C16] 39–66，[C20] 12–28，[C21] 22–39，[C48] 79–97

| 描述性指标 [C08] 第 194 行 | 计算口径 |
|---|---|
| minADE6 | 六路分别算前 30 帧平均欧距，再取六路最小。 |
| Top-1 FDE | 概率首选轨迹第 30 帧与目标的二维欧距。 |
| minFDE6 | 第 30 帧六路二维欧距取最小，允许与 minADE6 的最佳模态不同。 |

三列沿原场景支持和权重。涉及已选动作时沿用 ADE 的选择，禁止用 FDE 重选。核到最终汇总列即可。仅作描述，不增确认性要求、不影响 WF-O 或主量判定。若实际权限无法覆盖，随首读申请一次说清，不事后补读。[C08] 194，[C19] 70–76

**3．送读。** 放卡前接完原受限父端、字段投影、独算、逐表对账和故障留证。六件私表不重传，人工正控不重跑。三读代码和判句一次锁定，首读不等噪声和展示曲线出数。O 回读后补齐绑定，首读就绪即单独送我。获准后逐颗判门，仅通过的颗在同次受控读取中使用对应训练表与 12b。[C07] 33–35，[C08] 19、164–168，[C09] 27–35，[C22] 5–9，[C23] 21–29，[C45] 1–4，[C47] 43–56、97–117

## 二、241 的接卡和主存分开安排

**只在 MTR WOMD 06 原回读、科学验收通过且 GPU0 实际释放后接卡。** 在 H 或 O 任一预记前按下表判断，原条件调序已有效，不再请示。已开始的尝试不打断。[C07] 18–27，[C24] 70–85，[C25] 16–20，[C28] 1–6

| 当时条件 | 直接执行 |
|---|---|
| 两项就绪，Wayformer 只差 O 实件 | **先 WF-O。** 06、07、08 逐颗生产与独立回读，每步使用全新解释器。完成就交 HP07，不等首读签字或评分。 |
| HP07 就绪，O 未就绪或首读另有实质问题 | HP07 先行，结束接 O。不为等待程序或文书空卡。 |
| HP07 未就绪，O 已就绪 | 空档覆盖装载、前向、读写、回读和交卡就插入 O。否则保留 HP07 优先，条件变化时重判。 |
| 两项均未就绪 | 同时解决现场问题，继续能做的 CPU 工作，报各自最早可用条件。 |

“只差 O”要求与 O 无关的代码、独算、受限出口和现场准备已完成。允许剩下依赖 O 的核验、最后绑定和首读签署。O 三颗共 445,404 个动作，核空窗及末槽同输入，和 S0 的实际批摆放差异只作数值参照。O 异常锁原号，安全放卡后继续符合条件的 HP07。[C07] 22–35，[C08] 33

**GPU 交卡与 CPU 首读分开决策。** 12/17 01:00 台北，241 可用主存 81.931 GB。HP07 三组缓冲压力情景已知部分 75.154 GB，Wayformer 单颗首读的镜像、首选轨迹和重抽索引约 7.069 GB。两者合计 82.222 GB，尚未计全开销。MTR 仍在运行，放卡时重测。[C05] 148–162、207–212，[C03] 45–56，[C06] 60–70

- 按阶段只计同时驻留的真实增量，计入解包、模型、库、通信及其他进程，核配额、描述符、GPU 峰值和原域无写者隔离。**主存足够就让首读和 HP07 并行，否则错开峰值。** 保证 H 到前向连续，优先消除重复缓冲，不改菜单、精度或冻结批摆放。[C07] 45–51，[C26] 22–41
- HP-M 的 14,451 件已核，不复扫。HP07-a01 用原父进程逐件预记。三颗 CPU 均通过 56 项布局、17 键和 23 项投影后才逐颗放权重。原摆放 O、统一摆放 U 各 9,446,433 行，重选最多再 36,729 行。分列 H→O、O→U、H→U，核固定选择、首选、出手与重选。H 未通过不能用复跑替代。无标签核查只给敏感性和点值偏移界，Q6 另办。[C50] 1–17，[C26] 41，[C27] 22–26，[C07] 51
- 正式追加评估按 k＝2、3、5 双带裁定。S_k−N6 同一 k 两带下端均大于零且点值至少为 Δ 才阳性，六个上端全低于 Δ 才阴性，其余未定。S_k−S 同窗配对描述相对单次替换的增量，不触发也不否决扩模型。AutoBot 多对象 WOMD 维持结项。[C39] 76

## 三、DenseTNT 现在解决 08 的盘位

12/17 01:00，118 两盘可用约 40.987、59.295 GB。按完整 B2 预扣，普通三颗同批差 4.635 GB。先做 B2 和 B1 的 06、07 合计多 14.697 GB，保留这两颗后 08 的条件方案仍差 **2.588 GB**。原先约 29 MB 的差额已被新写入抵消。[C05] 179–203、221–228，[C29] 7–11，[C30] 13–33

1. **现在解决空间。** 目标先补约 2.59 GB 加实际新增写入。按已有权限迁移确认无依赖的本组冷数据至其他盘或私人 Lab Drive，核副本和实际释放字节，活跃输入优先留 NVMe。逐盘核配额、块、inode 和整窗分配。上次 2.66 GB 已计入。原单件删除许可不外推，确需新增删除就一次列明对象、保留副本、释放量及必要性。[C07] 39–43，[C33] 4–6，[C32] 14–68
2. **放卡就开工。** 核 288 个唯一标记、三颗总检、双路退出与双卡释放。同批可行且保得住 B2 启动空间就同批。否则先做独立就绪的 B2，收货后按实盘算 B1，不重复预扣。06、07 能做就做，不等 08。前两颗与 B2 验收、常规方案不可行且实测支持时，08 才用原 25/15 GB 方案，另计至少 2.5/0.5 GB 竞争写入。[C34] 6–13，[C29] 9–11，[C31] 53–95
3. **并行备好 241 接收。** 三颗 B1 和 B2 全收后，两台服务器通过已选私人 Lab Drive 逐颗执行 B3。118 保留原生六路 60 帧及原始对数分数，241 收前 30 帧。核容量、时限和实际吞吐。三颗独立回读对账通过即接 B4。私表接入、B5、切源、正式读取提前准备、另行裁定，维持 CL1205。[C01] 62，[C07] 43，[C22] 11–29，[C29] 13

## 四、主机进度和接续时间

以 12/17 01:00 台北时点估算，按原收货更新。下面的时间不含未实测开销，不代表已放卡或正式出数。[C05] 105–228，[C06] 72–134

| 主机 | 进度与预计时间 |
|---|---|
| 241 GPU0 | 06 C 已提交 3,215 窗、1,781,777 动作。续跑首个新窗后累计 6.54 动作/秒，约 12/19 11:03 完算，假设收尾两小时约 13:03 放卡。O 若先行，纯前向约 0.182 卡时，到约 13:14。若排在 HP07 的 30.38 或 56.88 卡时后，约到 12/20 19:36 或 12/21 22:06。另计 H、装载、读写和验收。[C05] 131–176、209–214 |
| 118 双卡 | 原子集 208/288，按最近四、六个完成间隔外推约 12/17 12:15–12:35 完算。若无间断且空间解决，再按理想 14.39 小时约到 12/18 02:39–02:59。更新时纳入正在运行的慢片、实际 I/O、总检和交接。[C05] 179–203、225–228 |
| 139 GPU0 | **MTR WOMD** 07 F 已收，C 为 378 窗、221,987 动作。按累计 28.81 动作/秒及原收尾假设，07、08 顺排约 12/18 07:14、12/19 18:13 收齐。两次采样另见两个计算进程，未查到归属或持续时间。以实际动作吞吐修正，不干预。[C05] 4–27、105–128、215–220 |
| 142、243、133 | 142 的 MTR nuPlan 07 自然完训，08 不恢复。Wayformer nuPlan 7b 继续原范围准备，首次成功锁号，三令暂缓。243 NDPNet 保留原队列、原 V 和噪声暂停，无噪声主账准入分开处理。133 不跨机拆臂。辅助实验仅用主线用不上的资源。[C01] 26–28，[C39] 96，[C40] 97–125 |

**139 先完成 07，不试启 08 共卡。** WOMD 07 用正式 a0008，08 用 a0004，均为第 40 轮。原卡同构建、highest、两处 TF32 关、全局确定性开、benchmark 关。NVMe 优先留热输入，按原同机选择器分盘。核 F 批长 128 及尾批、C 单行，首选、六路按位、64 同号严格超 1 mm 的边际和并集明细，另核次序、集合、A、W。只看 event 会漏项。07 回读、退出、科学核验通过且排除共同错误即接 08。06 另查原 32 窗和缺漏，medium 同机与混机分列，不补算。[C35] 9–25，[C36] 9–20，[C01] 66–70

241 的训练校正 a02 现在备齐，按原条件在 HP07 和 WF-O 都完成后衔接。中速情景估 12/20 20:33 完成训练侧前向，配对、独算和验收另计。139 即使各保留六成吞吐，含训练主表也未提前。依赖或速度发生实质变化且主表能提前时，才单报共卡改序。[C05] 214–220，[C36] 24–28，[C38] 17–21

## 五、先交论文证据，减少审批往返

- **正文按五模型八组合分别回答三个问题。** 事后选择空间有多大，同信息修正兑现多少，换对象再增加多少。按同颗、同窗、同折、同支持，以 ADE 降低为正，单位 mm。双基线表同时列 B、W3、B−W3，W4、N6−S0，W2、W1、S−S0。核 N6−S0＝B＋W4、W1＝W4＋W2、S−S0＝B＋W1。WF、MTR 用 F0-36，K31 用 F0-29。沿用各模型的门和 Δ，逐颗与合格合并分别报配对带，保留负值、未定、缺格。Wayformer 一颗过门只报该颗，零颗保留全部门与缺失。不能将单模型结论推广到五模型。[C07] 61–69，[C08] 84–117
- **探索不占主线资源。** 同一出手窗内 S 相对均匀替换的优势，与相对 N6 的增量分别解释。S−C-eval 和 S−N6 的收益集中性只看既有获准结果，区分大位移与大收益。证据不足留未定，不补读、不加卡、不挡主读。[C03] 40–41，[C07] 69
- **工程问题在原权限内直接解决。** 沿用原端、原程序及有效旧证，只核差异和受影响的调用。不建新服务、不添看守、不等整轮报告。超出原授权的访问、正式评分、切源、改冻结或改已定顺序，随就绪合并送我、分项决定。冻结确有冲突才列原文行号、最小改法和科学影响。异常按原规则保留首次证据及原号，只停受影响步骤。[C07] 71–73，[C22] 21–29
- **交付直接给我，由我转交主线总表。** 先报正式新数字、能写的论文结论及限制，没有就明说。再用一张表列实际启动、收货、科学验收、下一处阻塞、接手人、卡位、预计完成和可读时间。给原件行号或命令与台北时间，区分实测和推算。未查到就注明查找范围。[C07] 73，[C39] 97

---

### 原件和运行边界

沿用 CL635 的 research-core、research-analysis 和 v6。以下为协调端核对入口。T5 指 `D:\Codex\2026-10-23\task-5`。可用 nvidia-smi、ps、free、df 及原进度回执核状态。各原端的输入、写入位置、交接和退出仍按对应原令。复核报告与下列资料可直接在本机查阅，不另做一轮材料交付。[C41][C42][C43][C44]

```access
CHECK | pc | T5\cl_mainline_next_after1314_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1314_r2.txt
CHECK | pc | T5\cl1314_keyan10\SUMMARY_CL1314.md
CHECK | pc | T5\cl1314_keyan10\CLAIMS_SUMMARY_CL1314.txt
READ | pc | T5\cl_mainline_review_1314_20261217\REVIEW_CL1314_r2.md
CHECK | pc | T5\cl_mainline_review_1314_20261217\CLAIMS_REVIEW_CL1314_r2.txt
READ | pc | T5\cl_mainline_next_after1314_20261217\OBS_AFTER_CL1314.txt
READ | 139 | /home/thsxw/MT139-CL1311-07-a01/cold/certificate/LEDGER.jsonl # 原端只核窗及动作计数 [C05][C35]
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/run.log # 运行状态和退出 [C05][C07]
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/commits # 仅已提交计数、时间及 n_actions [C05][C07]
READ | 118 | /home/thsxw/dense_subset118_20261214/job.log # 原任务的进度与退出 [C05][C07]
READ | 118 | /home/thsxw/dense_subset118_20261214/done # 只计完成标记 [C05][C07]
```

```claims
C01 | sha | T5\cl1314_keyan10\SUMMARY_CL1314.md | ac6768aafdd80241cebb27c033a00a238f33166a47aaa73093debafefe2b1389
C02 | sha | T5\cl1314_keyan10\CLAIMS_SUMMARY_CL1314.txt | b418da470df8285141f26cde8d63d66b46d61b7c00c1059258be0f120a248f6d
C03 | sha | T5\cl_mainline_review_1314_20261217\REVIEW_CL1314_r2.md | 43d9fa6d06a4b5554b9893947fe0d032b546a76bacd29da92971dfc0d33d80c7
C04 | sha | T5\cl_mainline_review_1314_20261217\CLAIMS_REVIEW_CL1314_r2.txt | 1750f4169eaa3cf892def86a7fc8d786d04cbe50d87fdbd260b7484aba381cea
C05 | sha | T5\cl_mainline_next_after1314_20261217\OBS_AFTER_CL1314.txt | 7c91546d856401c45d01097b6b89695adebf39c4bab72bdc42485c8a3adf93b4
C06 | sha | T5\cl_mainline_review_1314_20261217\recheck.py | 4e61aea1661dd780dc8cc340618e61f168672bc7918dc9ea5c1a13f4c0370c4b
C07 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C08 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C09 | sha | T5\cl1314_keyan10\READS_CL1314.md | 30f08b574259a731bc39365ed61ee67b01b9cb4f29656670667fe1851b438bd1
C10 | sha | T5\cl1314_wf9_parent\RECEIPT_WF9_9654.json | 7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5
C11 | sha | T5\cl1314_keyan10\REQUEST_WF9_CL1314_r2.md | 2155f9d6c02a52fe668fd76f3f9d06e4837644cb07d98a7c40b3500e0229de10
C12 | sha | T5\cl1314_keyan10\r4\native_link.py | ecea6deab3b3f44ba2163aac5762ae75aa4f14d6f256a6fe77beb2a406722183
C13 | sha | T5\cl1313_keyan10\wf\ingress_r3.py | ed0c07e0ffd2714503b7f9a2905e1172c020ef400ee61629b824d2859c3f7672
C14 | sha | T5\cl1314_wf_first\adapter.py | 949f6c01f6fe6365a69bec84df9c506ba635ac7056f1fbee95d770a8ce6da2e0
C15 | sha | T5\cl1314_wf_first\physical.py | 735c5313850c52da7639efcc8f2eb37916d08259a2587f3c5f794e934f9ec5ed
C16 | sha | T5\cl1313_keyan10\wf\readers39\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C17 | sha | T5\cl1314_wf_first\native_provider.py | fbec39a24f773a8f36ce4525bb1afcf665c896b223c5cfad765ae4d4f18632d1
C18 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C19 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\registration\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C20 | sha | T5\cl1314_keyan10\r2\paired_r3.py | 5f168bec65c039d82f2981c1445d0980ddfe68430c9332ae1c6b90ab4d8a0839
C21 | sha | T5\cl1313_keyan10\wf\profile_eval.py | 4598fe459155f6ade67ffdc0c72e5835f667edeb95dbeeeaad38e69213fd31bb
C22 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C23 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C24 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C25 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C26 | sha | T5\cl1314_hp_origin\HANDOFF_CL1314.md | 0496ff1a0e3c19d32f6f3de2dec4079cd3d2c2b107213b7666704ab098d64b91
C27 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C28 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\REPORT_CL1314_DENSE.md | 805ee2d2227588d8630822f617578836773c4febad6e675ccabe0c64766a8aaf
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\space.txt | 034eff03ef396a60d4d3108f68985ef8466ce0ac0e3d4c3596775c52601718d3
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\b1_conditional\package\floor08.py | 97c91ef24280aebb553c3e34594c773b6402327eee30f97aa0033a11fd4a6250
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\b1_conditional\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C34 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C35 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\REPORT_CL1314_r2.md | 17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054
C37 | sha | T5\cl1314_keyan10\TIMING.txt | fca0449f79510c7ffea9d618636d3f985e9b718237c216e682c22a8a8f1a5387
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C39 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C40 | sha | T5\cl_mainline_review_1314_20261217\OBS_CL1314.txt | 69ccfb64849065ac8a7b35980cadbdb80b3942d3e6168d46b57018b09ddb9501
C41 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C42 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C43 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C44 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C45 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C46 | sha | T5\cl1314_keyan10\r4\READS.tsv | 299b71b5e64ee7fa46c7e23ffe38e986b5e323a643b1edcfbb110241690d2f9e
C47 | sha | T5\cl1314_keyan10\r3\pair_store.py | 49d925e58d2e68aadc97743988b7de2c727096305e25d3b2682f6f750292ed26
C48 | sha | T5\cl1314_wf_first\proposed\items18_k31.py | 1a881f3f1117854b082de130fec5ac4460bfb60b8da18a5f060f2ddaa2e17767
C49 | sha | T5\cl1314_keyan10\work\rvN.txt | 61c4807fcdf22a29972a8494941aa701e941f40a298d41306160874161d8ac91
C50 | sha | T5\cl1314_hp_origin\HP-M-CL1314-a01.exit.json | 4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a
```
