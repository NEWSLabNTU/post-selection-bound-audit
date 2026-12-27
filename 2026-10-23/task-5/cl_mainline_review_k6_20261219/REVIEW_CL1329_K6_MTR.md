# CL1329 独立复核｜第三模型出数与 AutoBot 出手贡献

Tier 1 - 只读复核和科学建议。由原始回执、登记原文和独立复算纠正误判。
Action: none

**建议优先推进 DenseTNT，采用保留独立复算的修订甲案。MTR 06 已正常退出，但最高精度全窗比较触发登记的查因条件。HP07 不应长期等待与它无关的数值调查。** 本文供负责人判断，不签发、不变更权限。尚无第三模型正式收益。[C01] 7–16 [C02] 52–55 [C10] 39–58 [C19] 76 [C34] 295–298 [C45] 67–93

## 一　DenseTNT 的甲乙选择

- **原号已结清。** 241 的 a02 于 12 月 19 日 02:05:50 按预算停，02:05:55 退出 0 并交还。仅完成一组，实测 G 为 51,848.73 秒。科学正控尚无通过或失败判定。[C03] 11–20 [C14] 1 [C07] 12
- **合成比对可信。** 我按原计划重新排好 107 个键，再比逐组摘要。A、B、E 的前 103 组与末 7 组各有 3 组重叠，全部吻合。118 上连续 E 已于 07:49:28 退出 0，107 组与拼接结果全同，故障、两条 CV 分支及独算覆盖标志均真。10:54 采样时，连续 A 已有 73 组相符。此次是 300 窗合成差异核查，不能据此宣称正式全规模正控恢复了植入信号。[C01] 20–31 [C05] 9–24 [C07] 8–11 [C09] 17–552 [C17] 14–23 [C55] 73–100 [C56] [C58]
- **入口问题属实。** 复放成员检查时 A、B、E 分别匹配 37、36、35 件。E 的两个核心差异是 `cl240_core.py` 与 `draws.py`。合成驱动调用 `one`，真实入口另过 `main.bind`。此处没有发生正式尝试失败。T1 候选仍用原核心。[C15] 1–32 [C16] 20–44 [C17] 112–135 [C21] 20、25、30、40、57

**原甲案还要解决两个具体问题。**

1. R3 第 76 行要求把故障证据和全规模干跑绑定到最终读取器、适配器和配置。建议保留冻结原件，给新号列明实际变化、加载前的动态库身份及发布绑定。优先使 K6 和 T1 共享经审的生产计算路径。若坚持只动 E9、T1 沿旧版，须在同一份申请中说明两者差异、等价证据和未覆盖风险，由负责人明确裁定这项例外。不能把小样一致写成原版 T1 已全规模跑过。无需重做 B5 和切源。[C02] 52–55 [C12] 23–28 [C18] 7–45、63–85、111–142 [C19] 76 [C20] 31–45
2. **建议撤回 E 中独立重拟合复用主算距离函数的那一处改动。** 选对象时，主算由 `score_menu → pick_dhat → dhat → gains` 到 `ade_mm`。E 在匹配形状时又把独算 `_menu_cost` 送回同一函数。若该路径算错，两边可能一起错。逐动作的 hypot 核对还在，不能说所有独算都失效。只恢复原分块 NumPy 复算，其他提速保留。用已有合成样例核这处差异和最终入口，原 E 的一致性证据仅覆盖相同部分。[C18] 49–62、98–110 [C26] 31–35、76–85 [C27] 9–36、143–154 [C28] 100–103、119–130 [C29] 157–165 [C30] 64–69 [C31] 55–88

| 118 全尺寸合成首组 | G 秒 | 按旧初始化折算小时 |
|---|---:|---:|
| A，乙案 | 10,165.73 | 379.15 |
| B | 4,284.76 | 161.06 |
| E 原提案 | 1,116.82 | 43.59 |
| E 恢复独算，情景推算 | 1,427.26–1,459.37 | 55.10–56.29 |

末行只用 C、A 两次实测的重拟合时间替换 E 的该段，未在 241 实测。旧 I 取 615.42 秒，`ceil(I+133.5G)+7200 ≤ 230400` 对应 G 至多约 1,667.30 秒。正式准入依新号真实 I、含回执的 G、有效资源及批准范围。首组计入 107 组，余 106 组按预算自动停续。现有结果已经够选方向，不再并行开发更多版本。[C04] 22–32 [C07] 13–18 [C12] 23–28 [C22] 13 [C23] 13 [C24] 18 [C25] 13

## 二　MTR WOMD 的新证据与两处首读风险

**06 的 C 段退出已补证。** 外层把本段退出写入 `/home/thsxw/cl1286_mtr06_gpu0/EXIT.txt`。实收 `EXIT 0 2026-12-19T02:09:02+08:00`，与 C 回读完成时间一致。日志中 12 月 15 日那条退出属于 F。两臂各 5,858 窗、3,150,786 动作。[C03] 22–31 [C10] 39–58 [C36] 8–10、72–76

| 最高精度 F 对单行 C | 首选超 1 mm | 六路按位超 1 mm | 共同保留的同编号超 1 mm | 64 路同编号超 1 mm | 首选／次序／集合变化 |
|---|---:|---:|---:|---:|---:|
| 原 32 窗，21,357 动作 | 0 | 0 | 0 | 4 | 0／0／0 |
| 全窗 | 12 | 125 | 97 | 1,615 | 3／29／13 |

原样本复现，逐窗变化清单为空。按动作计各栏可重叠，超线看前 30 帧最大单坐标绝对差。即使把所有切换都算进超线，至少 9 个首选编号没变、至少 96 个六路次序没变的动作仍分别超线。单靠重排或切换解释不了。六路按位超线里至少 28 个未触及共同保留编号的超线，不能据此推为 64 路没有超线。[C07] 19–20 [C10] 53 [C37] 112–164、219–222、274–302 [C60] 3

**科学处置。** 已签附件引入 64 查询同编号坐标线。首选变化本身不判失败，但 1 mm 线触发查因，原因厘清前暂缓受影响的科学读取。保留 F 主账和 C 固定选择的敏感性对照。先让原端核已有无标签明细，区分同编号轨迹漂移、重排及首选切换。对三次切换核两侧前二概率间距和 64 路概率最大差，查 F 间距是否大于该差两倍。现有 flips 仅列两侧间距，超线明细仅对同编号超线生成，缺项不能填零。没有依据直接归因给共卡或断点。[C32] 8 [C33] 263–267、434、452 [C34] 293–298 [C35] 9、20、58、68 [C37] 131–152、282–295

**为什么值得继续查。** 全窗首选轨迹间距的动作均值 A 约 0.002098 mm，窗内最大值的窗均 W 约 0.212142 mm。按三角不等式，每窗两臂各自固定动作、固定加性修正且支持相同，则平均差值的摆放影响至多 2W，约 0.4243 mm。只约束该条件下的点值，不能外推到重拟合、重新选择或置信带，亦不替代登记查因。[C10] 53 [C37] 122–136、155–164 [C38] 83–109 [C54] 47

1. **读前核 N4。** 逐颗复用已许可的 F 无标签完整性流，取 `S0_replaceable_outside`、`outside_unique_max` 和基数。未查到三颗实际计数。已有三颗联合函数要求三颗流齐备，单颗有旧回执即可先核。可替换窗的 S0 首选在 NMS 六路外且该颗过可用性门时，现代码会在读完整颗后抛错。计数非零先处置，缺证先补核。保持原窗、原查询和实际六路。登记允许并列首选在六路外，不得为过门删窗或换首选。[C05] 51–56 [C33] 64、263 [C38] 13–25、41–51 [C39] 16–25 [C40] 48–59、68–89、126–144
2. **让 C 失败不连带丢掉 F。** 补充件对照的是旧 `three.py`。新候选已有出手贡献传递，但其 81 行仍在收集内部先调 C，后续才形成合并表。`finish` 只能保护收到结果后的收表过程。原端接认证父进程时，按登记先固化 F 原始统计及摘要，C 另收独立状态。用原合成流模拟 C 抛错，确认仍保有 F 回执且不再读。查过的接缝测试尚不能证明这点。[C05] 28–49 [C33] 267 [C35] 58 [C38] 76–82 [C39] 73–84、94–101 [C41] 68–94 [C59]

## 三　241 与 139 当下怎么排

- **241。** 台北 10:54:39 实测主机可用内存 114.94 GiB，GPU0 空闲显存 27,565 MiB，利用率 100%，另一个账号有计算进程。主存、显存和盘的快照够基础线，连续时段与实际配额另核。保留他人作业，HP07 不开 H、不抢卡。科研（10）已承接，尚非常驻受理。科研（11）准备订单与受理材料，临近真实空档再刷新会过期的凭据。[C03] 33–45 [C07] 21 [C10] 29–38、59–62 [C13] 5–13 [C47] 22
- **建议单独解除一项无关依赖。** 已装入口还要 06 全窗科学同意、样本同意及空卡交还。即使 GPU 腾空，仍会卡住。建议负责人限本号批准把 MTR 已回读、正常退出且确实交卡，与其科学结论分开。排除输入、设备或环境的共性故障后，凭真实资源回执受理，保留 MTR 未通过科学验收状态。获准后才改对应检查，禁止把未通过填成通过。独占、计次和 K6 互斥照旧。[C12] 32–37 [C45] 34–93 [C46] 52–87
- **避免两线互等。** 如果 HP07 首个合格时段已落实，按原优先级执行。若 GPU 仍被占且没有确定可接时段，建议将 241 CPU 正控先行与新号合并裁定，明确可能顺延 HP07 的成本。新号获准并满足资源后由服务器按真实首组自动决定，退出交还再接 HP07。既有互斥不允许把 K6 当作随时可停的填空任务。[C12] 23–37 [C46] 62–66 [C57] 35、57–77、122–135
- **MTR 07 和训练校正。** 139 采样为 4,319 窗、2,353,693 动作。按主机两次计数差分约 12.65 动作/秒，台北时间估 12 月 20 日 04:25 完算。若可立即接 08，沿同速并加 6.605 小时代理，约 12 月 23 日 08:12 收齐计算，另计接续等待及验收。07 继续原跑，08 等真实挑战与有证据的共性判断。科研（11）出 facts06、common，原端提交，139 独占签发。241 原端同步核 407 项映射、隔离和实载等可提前完成的事项，未查到三颗训练校正表实收。净预测约 0.94 卡时，遇不挤占 HP07 的完整时段才插入。[C07] 22 [C11] 1、20–40 [C12] 36–46 [C13] 14–25 [C42] 67–80 [C43] 4 [C44] 98

**第三模型时间。** 保留 12 月 23–25 日的工作估计。更早的机会在 DenseTNT。若修订案于 19 日获得时段并顺利起跑，按上述约 55–56 小时情景，21 日晚至 22 日可能完成正控预算内工作，T1 尚需科学验收、授权和实读。没有可验证的首读耗时，不能把正控结束当作正式结果日。[C12] 7、23–28 [C07] 16–18、22

## 四　AutoBot 旧表已经回答了什么

#9813 的三张旧表各一次，W2 与 D_A 均复现。用未舍入汇总按全体窗口分母复算，等权行先逐颗、再等权，单位 mm。[C48] 1 [C50] 2–5 [C51] 2–5 [C07] 23–27

| WOMD | W2 | 出手贡献 D_A | 未出手绝对贡献 T_off | 出手净多改善 | 出手净少损失 |
|---|---:|---:|---:|---:|---:|
| 06 | 1.968 | 1.990 | 0.248 | 0.417 | 1.574 |
| 07 | −0.070 | −0.025 | 0.483 | −1.398 | 1.373 |
| 08 | 1.727 | 1.457 | 1.901 | 2.789 | −1.332 |
| 等权 | 1.209 | 1.141 | 0.878 | 0.603 | 0.538 |

`TOFF_READ_01.txt` 第 8 行将 u、v 与既定记法对调。按原定义，未出手净贡献 D_off 为 +0.067885，错过的 N6 改善 u 为 (T_off−D_off)/2 = 0.404814，避开的损失 v 为 (T_off+D_off)/2 = 0.472699。用 a+u、b−v 即得表中末两列。修正列名或使用语义全称即可，不需要重读。[C49] 8–12 [C52] 38–51 [C53] 48–53

**全体净少损失 1.011 大于净多改善 0.198。限定实际出手后，两项对全体的贡献变为 0.538 与 0.603。** 未出手两方向抵消约 92.26%，实际出手承载约 98.39% 的全体绝对差。两个百分比都描述幅度，不能解释成获得收益的场景比例。三颗构成不同，D_A 的描述区间跨零，不能认定哪一种机制占主导。维持 W2 方向未定、两项原判均为丁。Wayformer 的 D_A 尚缺，不能照搬这组分解。[C07] 23–27 [C50] 5 [C51] 5–9 [C53] 86–90

## 复算说明

CL635，v6。五份原件与用户提供的摘要一致，93 个来源引用对应 77 件不同文件，逐件核摘要。内容复核限上文所引。仅在 T5 本次目录保存核验记录，未联络其他会话、发令、改任务或读取标签、真值、私表及逐窗研究件。现场查询见三份快照开头。用 T5 下 `python -I -B cl_mainline_review_k6_20261219/verify.py` 可离线复算。初次解析碰到被截断的非计时日志行及 mean、pool 命名差异，改为只取完整 G 记录并核对等权行的 W2 后通过。无需重查服务器。[C01][C02][C03][C04][C05][C06][C07] 1–28 [C08][C09][C10][C11]

## 证据索引

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md | 96757966a029ab9c185d8d1f8afa63c6faf8f18aa6aa97f4e2b10f0f1de041ae
C02 | sha | T5\cl1329_keyan11\REPORT_SUPP01_K6_ENTRY_CORE_DIGEST_KEYAN11_20261219.md | f58ed42cd25901ddc4dd8b70c693f1f615008c358e51106d704093a73ae3a880
C03 | sha | T5\cl1329_keyan11\status\STATUS_LOCAL_CHECK_KEYAN11_20261219_0507.md | 4535106d1e002e7a8df12def34e499d9977d7cee7ed873632b79cb01c2d2adda
C04 | sha | T5\cl1329_keyan11\REPORT_SUPP02_K6_TREE_A_OPTION_B_KEYAN11_20261219.md | c55f21ebaee06c7ab0ea51de0e30ac07e4bb4c6ecb4247baffdc258562dfd669
C05 | sha | T5\cl1329_keyan11\REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md | 080945591fafa451076285b967d41a896a06d37528d6c27a1218b86b339b2c33
C06 | sha | T5\cl_mainline_review_k6_20261219\verify.py | b4c3b82f628c51d5f8545c199a55c3fbf18a3dbbfeada935cf7108906ad85b96
C07 | sha | T5\cl_mainline_review_k6_20261219\verify.txt | c863c00ad5e971598fb79f1adb26a251384613fae333e07fb400b840a1bd6295
C08 | sha | T5\cl_mainline_review_k6_20261219\status.py | ba6e2ec9cfb1cbb61599b599e82ea1fedc3dc5e0c9d1480108ab4c07004fb7f5
C09 | sha | T5\cl_mainline_review_k6_20261219\live118.txt | 16d03764f68eb3a56216f3895dba06d814c0aa7bec6beaedddfe60e7315896aa
C10 | sha | T5\cl_mainline_review_k6_20261219\live241.txt | 9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02
C11 | sha | T5\cl_mainline_review_k6_20261219\live139.txt | 239d385bd2f00fafbe5591490dea640e4fd77f982fcdbf01b6bdd1c69fadb581
C12 | sha | T5\cl_mainline_next_keyan11_timing_20261219\NEXT_KEYAN11_TIMING_20261219.md | 49c911f5bb52b654479288155d5c6fd6edd1cc8b0e4dc45ac8061c2d9a2704bb
C13 | sha | T5\cl1329_keyan11\OWNER_PASTE_KEYAN10_20261219_0144.txt | 3e4fa549caf3f7d326338373b5afef79950cdeed78eff34b69213fdc9b0a36e3
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9820_10.4.42.241\stdout.txt | b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7
C15 | sha | T5\cl1329_keyan11\newnum\CORE_GATE_CHECK_01.txt | 1543a80f3c4e484fe4a59da3f15266b482df301b6a2a6f5d0a6b22dd8bd08782
C16 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C17 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C18 | sha | T5\cl1329_keyan11\k6sim\equiv\DIFF_A_TO_E_01.diff | b0ed494cdfe49aadb6dece602075a06164edfa1d1aa9a5d238f93d06dde09e12
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C20 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C21 | sha | T5\cl1329_keyan11\t1_29\out_01\LAYOUT29.tsv | ee8b8a69e561627264c3752a95e56b695e84041cd4cdb2d9f82503a698d361d9
C22 | sha | T5\cl1329_keyan11\k6sim\records\wait118_A01.out | d4e030b4991cccf6e0ca461582f2c982345a08b494321a7814680e8a47b78d4b
C23 | sha | T5\cl1329_keyan11\k6sim\records\wait118_B02_r2.out | 8cddf91381a125f7123d0a55ef7b19c1572213ec5bdfa91744c67ae3fa14ad48
C24 | sha | T5\cl1329_keyan11\k6sim\records\launch118_E01.out | 0f5289ad84331101426ff19d6857e07495a77ecc58056dfe2c7ee8c58787b816
C25 | sha | T5\cl1329_keyan11\k6sim\records\wait118_C01.out | f7f289073caa7e6778a7129464a2ed34f03fc70edeace8161a0b2e5171eb592e
C26 | sha | T5\cl1327_keyan10\dense\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C27 | sha | T5\cl1327_keyan10\dense\k6r3\refit19.py | 0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e
C28 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C29 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C30 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C31 | sha | T5\cl1329_keyan11\k6sim\treeC\files_D01\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C32 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C33 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C34 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C35 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C36 | sha | T5\cl1310_keyan10\run86_share.sh | 69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163
C37 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C38 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C39 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 15cf2fb29227097c4f6fd5262216238165016e89d2202029e4cdf3d96b3de052
C40 | sha | T5\cl1329_keyan11\da29\r2\parent_02\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C41 | sha | T5\cl1329_keyan11\da29\r2\mtr_sink29.py | ca16e6a9ea7e2506a272c64840975d28721f5084d78e2409d71d6639cc9026d7
C42 | sha | T5\cl1329_keyan11\mt139\docs139_r2.py | 8ceeebf3385a4d5483fdfb3e6061ec711c71da1645bf7ff340b95db4101761f7
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c005_139.out | 13e396d4bd1479d83567fcf0d248da6a7bde877eeb97d98f0e114afee50aa8b1
C44 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C45 | sha | T5\cl1326_keyan10\hp\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C46 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C47 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C48 | sha | T5\cl1329_keyan11\arm_toff\RECEIPT_TOFF_9813.json | 1124d9f0801b6e25e51dbff88d839dd6416a378b5477e18c54d61c520c9dc20d
C49 | sha | T5\cl1329_keyan11\arm_toff\TOFF_READ_01.txt | c503cb3673294d325b582c318e729853f1363dd95a8526c1897ab463d43fa83a
C50 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C51 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C52 | sha | T5\cl1329_keyan11\da29\r2\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C53 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C54 | sha | T5\cl1311_keyan10\SUMMARY_CL1311_r3.md | 29d70fa91c259e9326094dc6139eb3c6873fac790a27273599e59d388ad41a49
C55 | sha | T5\cl1329_keyan11\k6sim\equiv\k6groups_03.py | 55185e373b8e01f99f6eb92dcb7275e3c8e2726ca4484679784d3387c31b80b8
C56 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C57 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C58 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\orthogonal19.py | 8a378fce97a758286a3f9bbf9635a975b0114d8d64fa38505623cefbcc643a7d
C59 | sha | T5\cl1329_keyan11\da29\r2\sink_01\SINK_CHECKS.txt | 2e732dcb0dec64a00f2199d086187d5b535c0937e6380eedffe652d75975577f
C60 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
```
