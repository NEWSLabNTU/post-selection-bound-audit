# CL1315 独立复核｜先保住 DenseTNT 续跑，同时打通 Wayformer 首读
Tier 1 - 若误判进度，会错过接卡和首次正式读取的准备时间。依据原始回执和现场计数复算，原流程不变。
Action: none

2026-12-17 台北，六机同轮采样 18:13:37–40。输入为本机 CL1315 r2、上轮指令、对应源码、回执和只读计数。仅在本复核目录写分析。未操作作业、联络执行方、改正式文件或取用真实样本、标签、真值及私表。本文供判断，不签发执行或新权限。[C01] 7–19，[C02] 5–16、82–87，[C03] 1–4、86–307，[C49][C50]

**本轮新增正式收益数字仍为零。** 实际推进最大的是 DenseTNT。B2 已有三颗训练校正的收货证据，B1 的 06 正在双卡写账。Wayformer 补上了资格和描述项的实现，仍缺生产端接入。AutoBot 留出尚未开件。第二、第三模型应由 Wayformer 和 DenseTNT 两端同时争取，先具备正式资格的先报，MTR 继续原跑。不能用生产动作数、技术复核或无标签配对代替模型效应。[C01] 7、13–19，[C03] 86–121，[C04] 15–19，[C14] 13–25，[C21] 9–27

## 先处理今天可能中断原作业的地方

**118 第一盘。** 已启动的 B1 是一个三颗批次。主程序每颗先跑双卡，再做该颗独立回读，随后才接下一颗。06、07、08 依次运行。每颗开始会按盘核当前及剩余各颗所需空间。盘位按整窗固定，训练校正已不再预扣。其他写入不变时，07 启动前第一盘可能低于原程序的最低要求。无需停止 06，建议原端当即按已有授权释放第一盘的冷数据空间并核实释放量。[C08] 95–116，[C09] 29–40、118–139，[C10] 28–38、55–69、104–119，[C07] 7–14

| 台北时间 | 06 双卡落盘回执 | 第一盘按整批预算 | 第二盘按整批预算 |
|---|---:|---:|---:|
| 18:08 | 3,482 窗，2,034,989 动作 | 差 1.232 GB | 多 6.048 GB |
| 18:13 | 3,586 窗，2,086,199 动作 | 差 1.247 GB | 多 6.052 GB |

**复算依据。** 以两次 df 中较低值，加两路写完、同步且核摘要后登记的落盘块数，再减原整批预算。每窗按 5,845 B × 动作数向上取整到 4,096 B。回执只在原端合计窗数、动作和两盘块量。原票核验程序第 70–85 行及输出可反解两盘全预算分别为 57,357,765,632 和 46,555,235,840 B。两盘合计扣任务载荷、块对齐和 30/15 GB 后正好为两份最低 512,000,000 B。按十进制 GB。[C03] 6–36、86–121，[C04] 8–18，[C05] 52–85，[C06] 66–85，[C07] 7–11，[C09] 31–40、132–139，[C10] 104–119

**最迟在 07 接续前见到实际释放量。** 18:13 第一盘可用 50,311,225,344 B，按回执折算已落盘 5,799,464,960 B。扣完 06 未写部分，预估还剩 47,162,101,760 B。07 起步至少需 47,897,177,088 B，单算底线和数据仍差 735,075,328 B。保住原预算建议先补至少 1,247,075,328 B，实际按当时竞争写入重算。受在途写入和其他进程影响，这是风险估计。原任务未报失败。只用已核无依赖且获准迁移的冷件，不改在用账、盘位和底线。旧单件删除许可不外推。若确需额外删除，只合并报一次具体对象、可恢复副本和释放量。[C02] 61–65，[C03] 95–115，[C04] 9–18，[C09] 118–131，[C60] 3–6

按 PID 存续和回执累计 155.466 动作/秒，06 完成 63.23%，三颗总量完成 21.08%。若速度保持且容量补齐，06 约 12/17 20:23，整批约 12/18 08:11。原 04:30 是历史卡时对半分。新估计未计三次独立全读、换颗和转运。两卡合计 9,897,762 动作，不能再把整批时间除以二。[C01] 13，[C03] 86–115，[C04] 13–19，[C18] 24–30

**原件结论。** 我在 118 复核了 reservation、binding 及实际 boot、control、storage 的 SHA。两个登记件和定位一致，按已存字段回执两件的 id 同为 DT-B1-CL1307-a01，原票、参数和双根可对应。未独立证实显式预约时点或次数。保留说明，结束本轮追查。B2 a01 在载入标记前失败，a02 已有替代授权、六项退出通过和三颗独算回执。06 两路与 B2 的构建摘要相同，路径差落在同名扩展的源码根。07、08 跟原收货核各自实载即可。[C03] 117–121，[C04] 8，[C11] 7–14、23–27，[C12] 7–15，[C13] 1–7，[C14] 8–25，[C15] 2–5，[C07] 12–28，[C19] 6–12，[C61] 9–13

**并行备好 241 接收和正式读者。** B1 三颗回读、九项退出、B2 收货和同颗环境对齐后，直接走已批私人 Lab Drive B3。118 保留原生 60 帧，241 接前 30 帧约 29 GB。三颗独立回读对账完成接 B4，在 CPU 和存储条件允许时，无需为 B3/B4 等待 GPU0。核实际可用容量、传输时限和接收进程，避免把小样速度当实测。C 私表接入、D 中 B5 和切源、E 正式读取沿已有申请同时准备，按依赖合并送审、分项生效。未见这三项已实际完成，CL1205 继续有效。[C16] 11–29，[C17] 5–20，[C20] 7–9，[C62] 1–15，[C67] 37–39，[C02] 65

## Wayformer WOMD 要交付能实际调用的首读入口

**已有进展。** 候选 76 件逐件摘要匹配。结构核对时资格留空。须先核齐三颗非标签封签，首读获准且逐颗独立预记后才可各扫描一次。5,867 是候选数，WF9 证明九个指定原生异常。全体自车第 21–50 帧有效性尚待原读实证。九个例外只选择身份和有效位，资格、九个例外和 5,858 评分窗符合才继续。若不符，保留原号停受影响读，不能补成全有效或缩分母。六件不重传，正控和 WF9 不重做。[C21] 9–27，[C22] 17–19、164–170，[C23] 1–76，[C24] 1–18，[C25] 12–32、64–84，[C26] 28–69，[C27] 141–177，[C28] 27–58，[C32] 43–106，[C33] 86–145，[C65] 3–16，[C66] 1–4，[C67] 11

**最短路径。** 候选 caller 要外部提供真实任务核验、非标签提交和逐颗受理，intake 又需原端保留私件、核真实退出并提交汇总。查过 76 件及本机 42 个相关目录的 1,997 份 Python 文件，未查到所列八个方法的直接定义。不能据此断言原端没有动态注入或未交付的实现。旧交接入口限 custody_only。让 241 原端现在给出现有入口与实际调用位置，已有就直接绑定，缺哪一步只补哪一步。优先把三个环节接成一条可执行链，分别是原端受理、单次读取、受限结果提交。不要再交同一套静态清单，也不要为此新建服务。[C04] 6–7，[C05] 32–44，[C21] 11–17、31–35，[C25] 16–21、45–60、70–85，[C26] 28–44，[C30] 10–20、41–75，[C34] 3–12，[C59] 157–171

**论文验收。** 先完成三颗所有非标签核验。每颗原生误差减 CV 的配对带上界严格小于零才过门，只对通过者在原批准同次条件内使用训练表和 12b。两颗或以上才合并，一颗只报该颗，零颗保留门和缺失。原生六路 minADE6、Top1 FDE、minFDE6 已接入 S0 及按 ADE 所选动作的原生输出，弃权沿 S0，不允许按 FDE 换动作。三列只作描述。先保全主量，辅助实验结果不挡首读。[C16] 3–9，[C22] 19、84–98、164–168、194，[C29] 16–73，[C30] 63–75，[C31] 167–210，[C53] 39–66，[C54] 274–298，[C70] 58–76

主表按同颗、同窗、同折、同支持，ADE 降低为正，单位 mm。先报评价校准 B、训练校准 W3 及两者之差，再报方向修正 W4、换对象相对 N6 的增量 W2、相对校准总量 W1。相对原生同时给 B＋W4 和 B＋W1，核 W1＝W4＋W2。差值按同索引配对，保留负值和不确定结果。大的事后上界不能说明事前可兑现的量，W2 小也无法单独回答出手窗内是否优于均匀替换。探索仅用已有获准输出。[C02] 84–85，[C22] 84–117，[C55] 38–41
## 241 的 GPU 接卡与 CPU 首读

**有一个实际共卡条件不能漏。** 18:13 GPU0 除 MTR 06 的 PID 1002362 外还有 1372328，占 1,946 MiB。WF-O 在发令和每颗生产前查空卡，HP07 预记前同样要求无计算 PID。MTR 06 的共卡安排不能直接沿用。先用原调度方式确认连续可用时段，不干预其他任务。第二进程结束时间未查到。[C03] 124–155，[C35] 66–85、113–118、132–152，[C36] 73–92

- MTR 06 C 已提交 4,025 窗、2,198,802 / 3,150,786 动作。续跑首个新窗之后平均每秒 6.658 动作，推算 12/19 09:55 完算。近 200 窗与近 50 窗分别推至 06:43 和 17:32，显示窗口速度变化。按累计情景加两小时收尾约 11:55，仍以原回读、科学验收和实际放卡为准。[C03] 156–170，[C04] 20–26，[C45] 50–61，[C64] 21–29、1051
- **在 H 或 O 任一预记前一次决策。** 两项都就绪且首读只差 O 时，先做 WF-O 三颗独立生产与回读。445,404 动作，净前向约 11 分钟，另计装载、I/O 与核收。完成就交 HP07，不等首读签署。若 HP07 就绪且首读另有实质阻塞，先 HP07。若仅 O 就绪，确认空档能容纳全程就插入。按中速或慢速计算，先完成 O 可把首读所需对照提前约 30–57 小时。把无关 O 的接入拖到放卡后，会丢掉这一机会。[C02] 38–55，[C04] 26，[C18] 16–20，[C35] 66–85
- **AutoBot 尚未开 H。** 已核的是分阶段资源估算和交接代码。15 阶段中首颗配对列入的载荷最高，约 74.60 GB。沿用较严的总预算，18:13 可用主存 118,780,399,616 B，减 HP 已知成本 74,987,715,475 B、Wayformer 单颗已知 7,144,328,420 B 及严格不等式 1 B，其他全部增量最多 36,648,355,720 B。不能把这个数当实测峰值。配额 ESRCH 不证明无限。现在复用原端证据核实际限额、无写者隔离、模型解包与额外驻留。首读获准后，能容纳就让 CPU 与 HP07 并行，不能容纳就错开峰值。不要为测内存提前消费 H。[C01] 15，[C03] 141–147，[C04] 27–30，[C36] 46–60，[C37] 9–28，[C38] 1–7，[C39] 19–101，[C46] 253，[C47] 15–23、98
- H 与配对连续衔接，三颗先在 CPU 通过历史核验，再逐颗交权重。原摆放和统一摆放各 9,446,433 行，重选最多再加 36,729 行。H→O 识别历史复现差异，O→U 比摆放，H→U 反映两者合计。对 k＝2、3、5 分别报 S_k−N6 和 S_k−S 的点值偏移界，后者仅描述。无法由此确认真实收益或双带不变，Q6 另办。若上述累计情景成立，O 和 HP07 净算合计约在 12/20 18:29–18:35 或 12/21 20:59 完成，另加 H、实际读写、交接和核验。MTR 训练校正 a02 在两者都清场后接。[C02] 55–57、80，[C04] 26，[C40] 22–26，[C48] 5–17，[C63] 17–21

## 139 和其余主机

**139 上 MTR WOMD 07 正在明显减速。** F 全量生产、回读退出 0。18:13 原 C 进程 4126006 已到 1,146 窗，674,698 / 3,150,786 动作。累计每秒 9.682 动作，07 约 12/20 17:16 完算，按原收尾和同速条件 08 约 12/24 18:16 收齐。最近 200 窗用了约 7.7 小时，每秒仅 3.930 动作，若持续，07 约 12/25 01:13 才完算。用累计值承诺 12/20 不稳妥。139 系统钟偏慢，采用 PC 时刻和同机耗时。[C03] 173–244，[C04] 31–38、43、47，[C42] 1–8，[C57] 1–11

五个计算 PID 共用 GPU，整卡利用率 97%。两次采样间 /home 分区约 324 秒内忙 324 秒，这是整机信号，不能归因给 07。未见 08 目标目录。按原模型，我复得交付时各保留六成快 25.36 小时、各保留四成半慢 12.33 小时。新样本分别为快 25.60 和慢 12.48 小时，等比例盈亏点约每个进程保留 49%。原估算把训练前向当作依赖之一，未包括真实配对与正式读取。[C03] 75–84、189–201、228–244，[C04] 38–46，[C41] 13–25，[C44] 11–29，[C45] 63–87

**维持当前顺排。** 原顺序有共同故障检查的价值，现有实测也不支持直接认定能保留六成速度。不要用正式 08 试速。07 过原验收且排除共同错误，即接 08，无需等 06。保持正式配置 07 a0008、08 a0004，同卡同精度，核首选、六路按位、64 路同号超线边际、并集及变化，分清只有汇总和有逐动作明细的项目。仅在实际资源改变且完整主表能受益时再报改序。[C02] 78–80，[C43] 9–23，[C01] 31–39

| 主机 | 台北 18:13 观察与安排 |
|---|---|
| 142 | GPU1 的 MTR nuPlan 07 训练日志 epoch=19、batch_idx=10487，即第 20 轮。最近一轮及四轮速度分别推至 12/20 02:31、07:24。GPU0 MIG 未见计算任务。08 不恢复，Wayformer nuPlan 7b 维持原范围。[C03] 246–277，[C04] 51，[C02] 76，[C68] 8–15 |
| 243 | NDPNet 完成标记为 N1 的 06 共 48 片、07 共 28 片，N2 的 06 共 41 片，另见运行中分片。继续原队列，V 与噪声暂停不变。未做新的数值验收。[C03] 279–297，[C69] 4–10，[C02] 76 |
| 133 | 三个 CarlaUE4 进程，GPU0 尚余 1,107 MiB。未查到释放时间，不把正式两臂拆到异机。[C03] 299–307，[C02] 76 |

## 这轮可以省掉的工作

B1 的身份核对在原授权与实际代码有差异时有价值。既有原件已对齐，继续追记字段、为旧问题重新出稿，不能改变论文判断。HP07 压力情景只更新变化的资源。不要重跑正控、重复核九窗、重传六件、重新跑已签配对设计。真需决定的内容合并提交，分别生效，包括真实首读、来源切换或改已定顺序。原授权内的空间、路径、入口、传输及时段由执行端直接处理。每线下一次先报新增真实证据、还差什么、谁现在能解决、何时到下一步，不等整轮结案。[C02] 38、63–65、82–87，[C16] 19–29，[C21] 11、35，[C01] 13–19

**核验范围。** 复核了 r2 总报和首读申请绑定的 63、38 项摘要、151 行索引、15 件本地包内容及 76 件首读选件。云端仅核本机四行核验回执，未重新下载。对涉及判断的生产源码、行政回执和实际时标作内容核查，其余只核字节身份。未复算私表、未重放读者，未据此授予新许可。各行所标 C 编号在文末给出 T5 相对路径和 SHA-256。复算从 T5 运行 `python -B cl_mainline_review_1315_20261217/recheck.py`，只使用本机记录。[C04] 1–8，[C05] 1–57，[C51][C52]

---

```claims
C01 | sha | T5\cl1315_keyan10\SUMMARY_CL1315_r2.md | 01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc
C02 | sha | T5\cl_mainline_next_after1314_20261217\NEXT_KEYAN10_AFTER_CL1314_r2.md | 8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36
C03 | sha | T5\cl_mainline_review_1315_20261217\OBS_CL1315.txt | 64d92cec2bf9928daf28f0e16d13082ecefcb045a18c61471e4c82dc80a3a796
C04 | sha | T5\cl_mainline_review_1315_20261217\CALC_CL1315.txt | b5985ec3d6b47e6b23ff2d8f1b4408596121f994086321d478fd40563e18ce0b
C05 | sha | T5\cl_mainline_review_1315_20261217\recheck.py | 27dbb7b3fa9a5c88698bdd2ce13288e82baea2611959a8057e37aa95861d5c07
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\admission15.sh | 6ee2568a5421fd9252a071e785588fd9210d5512a62c1700ba672990720f65f0
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_admission01 | 2656182eb17f33714e1c3abda759bc6dcb069f0653df492b2fccc925f96801da
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_registry01 | 514cb36d9571642d190add7d4463e5c3c89c43a6d8e390d1f1e4d8491c061bb5
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_schema01 | 0d32ae4021ae259debfddea814fb48450e3273bcb6a405f52c4bada3a6ff1830
C13 | sha | T5\cl1315_keyan10\records\OWNER_B1_LOCATORS.txt | 82b4f6d34d0f8e5fbc1a2eb3c83ddc530fd6511c6e0d30ad8957159f3dcc24d3
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_b2admin01 | d0c1366f4fe0cda6f731a234ce231c6ba751cf18538c1e7c09eadf8cad67bc0e
C15 | sha | T5\cl1315_keyan10\OWNER_CL1315.txt | 8b03bad8da497f493dfbd74bfc417b046aee474172db0ca0703046c7b4fad418
C16 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C18 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_library01 | 25bc2bc7a9fbf920794cf0e31f85c0d270165a03dc5a3b0aa8964b1fd47ceae7
C20 | sha | T5\cl1315_keyan10\work\rv2.txt | 1dc56d06491990e9c283b718e217b32830b6d1cc9feed505ef2d8665cfe69067
C21 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C22 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C23 | sha | T5\cl1315_keyan10\wf2\READS.tsv | 9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712
C24 | sha | T5\cl1315_keyan10\work\rv3.txt | a54fb80223f4a2bbc75fae9a97f56dc72055befa9328848a2c0261b0986ca237
C25 | sha | T5\cl1315_keyan10\wf2\caller.py | 6b3fc6f6da5ebd804d36b12b4a95cb579656122a0e6c013a2900fc835538e4b4
C26 | sha | T5\cl1315_wf_first\site_calls.py | 32eca65c8179b66dab6f91bec6df4ec5db3fd4ba11b73215a6c81a2234ba3933
C27 | sha | T5\cl1315_wf_first\adapter.py | abac056e4652a8d4e4a947480d127ca4a0e63488f40e50008d28b033fc9c942b
C28 | sha | T5\cl1315_wf_first\native_provider.py | c9d83fe799d5edce4c574df79462e6fc61a7cfb8e634e3c7cf5c5b4e7be3ce4a
C29 | sha | T5\cl1315_keyan10\wf\descriptive.py | be56d7a2f91c4b21c4b992642c12dd5aaa6471d59507bd53c313cf924da8f167
C30 | sha | T5\cl1315_keyan10\wf2\intake.py | de8c697ca07d7a45f261053d8ce80b4fa32cc8abaac19281b154a381749eda95
C31 | sha | T5\cl1315_keyan10\wf\parent.py | d0241670584ea8c113a87da9488b8b51c54381158c8e39005b8843b55e3fec19
C32 | sha | T5\cl1315_wf_cursor_r2\origin.py | 690bc4b6fcf1d5e73652ac11e5045a00238fe92dc353b69c698bce49e7f8df0e
C33 | sha | T5\cl1315_wf_cursor_r2\cursor.py | 79433edbd7ef58c3bfc53df7100384238c7f0d4f2bb45c1cb540df0672b6f57c
C34 | sha | T5\cl1314_wf_preO_dot\ISSUER_LOOKUP_CL1314_WF.md | ba72e289b15822df0912cc898e69909989d969da2d00464e60fbdfdd04912a93
C35 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C36 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C37 | sha | T5\cl1315_hp_origin\STATUS_PHASE_CL1315.md | 56ff2731ccacf878560ce17dfe715d134bd874910a4940184636b651f3399ef6
C38 | sha | T5\cl1315_keyan10\work\rvhp.txt | 6c312f190ae4a8699c6d3dd7ae7d9a795addd4efbcc0d73d7727f7cf356314d1
C39 | sha | T5\cl1315_hp_origin\phase_handoff.py | 14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba
C40 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C41 | sha | T5\cl1315_keyan10\TIME.txt | 6c8140fb3f57ddd36ffe49d0bb9b283dc4f560e8eb4e81fe27b8798cc34d4ee1
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312005_139.out | 0a6185035a02d00eb604970de6b9c2a6914b94c7cac497722a179f46efbf25e8
C43 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C44 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C45 | sha | T5\cl1315_keyan10\work\timing.py | 4f19f1bc4625a9c2e527ccd76d6b495d3c4bd566a9bd62d14b302bf732540c08
C46 | sha | T5\cl1315_keyan10\records\audit15.txt | 1ac6a9896c292954acbfc891b1bc9f125ce737d9b6463dfab782a8c2f5b64d90
C47 | sha | T5\cl1315_hp_origin\records\audit.txt | c10a6c4249a00cbc15390104a8aab26a4c6cdbac1ca7ffaa33c69c02497fe9ac
C48 | sha | T5\cl1314_hp_origin\HANDOFF_CL1314.md | 0496ff1a0e3c19d32f6f3de2dec4079cd3d2c2b107213b7666704ab098d64b91
C49 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C50 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C51 | sha | T5\cl1315_keyan10\INDEX_CL1315_r2.tsv | 36b5dba198c8838a2c12d5f4badb377c0babbe56cbb553e363144f03c266fe96
C52 | sha | T5\cl1315_keyan10\records\DRIVE_CL1315_r2.tsv | 91ea2a2d1956f922efdf4e43251a2c041c9651ad2d6c3dca5841d9500307c9c3
C53 | sha | T5\cl1313_keyan10\wf\readers39\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C54 | sha | T5\cl1313_keyan10\wf\readers39\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C55 | sha | T5\cl_mainline_review_1314_20261217\REVIEW_CL1314_r2.md | 43d9fa6d06a4b5554b9893947fe0d032b546a76bacd29da92971dfc0d33d80c7
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1315_mt\records\observation.txt | 8acd4276ae25e19b08053a76bb4ff24307d49d78df127a516b60db788e85fa69
C59 | sha | T5\cl1313_wf_a_pc_r2_final\link\run.py | 0ff3cab2d1e3a224638e2351692730346d41d4668862729789abad9a8490b08f
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\ADMISSION_CL1315_DENSE_r2.md | a8664739374e37af7cf938b73eedd8246f96f482120edf1e1adace77925dd150
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\DELTA15.txt | d29fe48d9aef551a43a6b9c6bff2fe318c5881c1f20af91cc687458c624b845d
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C64 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9656_10.4.42.241\stdout.txt | cc511f76e50f675fdad05f9775aa85d916430ab641a5b7636bc69e84b0a0cbd2
C65 | sha | T5\cl1314_wf9_parent\RECEIPT_WF9_9654.json | 7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5
C66 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C67 | sha | T5\cl1313_keyan10\SUMMARY_CL1313.md | bf1792d099f360ef642187710e0d55464c746ce9f9d33a0984e788473327f02c
C68 | sha | T5\cl1312_keyan10\work\check142c.sh | cfe1d109c2e35d8ff9ab8b00a7028d3faa5a8f1e0bf18a264c36fe24f85763e4
C69 | sha | T5\cl1308_keyan10\work\check243.sh | 01a876838e32f2fa00b4d586110eb3f588ed05e66028d1426d97295d1fe4b65c
C70 | sha | T5\cl1315_keyan10\wf\ingress_r3.py | 92ef050e1118b52eedcabf05174b7fb743a0d99b0d953033060e25d314a04cd7
```
