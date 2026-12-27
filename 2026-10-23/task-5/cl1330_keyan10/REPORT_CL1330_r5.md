# AutoBot nuPlan 留出集 Q6 正式阳性，k＝2、3 通过对 N6 的判据，尚无证据表明多对象优于单对象 S

Tier 3 - 科研（10）CL1330，2026 年 12 月 20 日，台北时间。更新至各线注明的回执，取代本目录 r4，仅更新 139 对照臂实启状态。[C01] 第 72–80 行
Action: none
Kind: supplement

## DenseTNT WOMD 首读

**K6 仍在跑，T1 尚未读真值。** 241 于 15:51:48 已有 15/107 个完成标记，尚无退出和交还。[C35] 第 1–19 行。前 10 组从 10:43 到 13:47，若其后保持前 9 个间隔的均速，约 12 月 21 日 22:52 收尾，按原发令预算约 22 日 09:51。后续可能变慢。[C04] 第 79–81 行 [C35] 第 8 行 [N01]

[合并申请 r4](t1/REQUEST_r4.md) 已统一入口为 join30 下的 tree 与 outer30_r2，补齐第 3 项。118 每颗仅交私表一次，241 核齐三次应答、通道结束和原端退出再开始。96 件代码与两端交接已用合成材料走通。科研（11）收齐 K6 后，我核植入恢复、打乱、故障、双向交叉验证、共同名单、独算、峰值及实退，通过即合送 E8、K6 采信、T1 真值与私表、汇总和内存检查线从 12 调至 32 GiB。真值安慰剂和完整额外训练仍须在 T1 实做。获批后训练估 12–16 小时，另计交接、扫描和收货。[C05] 第 1–10 行 [C06] 第 6–23 行 [C07][C43][N01]

## MTR WOMD

- **139 的 07B 已收，三颗科学读取保持锁定。** 两臂各 5,858 窗、3,150,786 动作。原 07 对照臂退出 1，末端环境仍未知，首次补验失败保留。06、07 同号超 1 mm 分别 1,615、1,442 个动作，07 全部未换序，无法用换序解释。两颗各选三例，07 写完后回传断管退出 120，保留失败且不重选。定位待原端复现实存输出，未确认机制。[C08] 第 1–2 行 [C09] 第 3–5 行 [C10][C11][C41]
- **139 的 08 已共卡生产。** F 已提交 5,858 窗、3,150,786 动作，生产耗时 2 小时 2 分 10 秒，退出 0。139 机时 15:51:25 已核回读退出 0，耗时 9 分 6 秒。原父进程已自主接续单行对照 C，139 机时 15:53:14–15 确认进程 3217429 在运行，首次观察为 0 窗、0 动作，首窗提交尚未证实。[C45] 第 1–10 行。07 同阶段约 80 小时仅供估时。无标签生产不解除科学锁。[C12] 第 16–25 行 [C13] 第 1–7 行 [C36] 第 21–27 行 [N01]
- **241 的训练校正。** 06 的预测和配对均收齐 36,854 行，父、子退出 0，分耗 1 小时 21 分 56 秒及 28 分 43 秒。07 于 14:21:55 共卡提交并核实接卡。15:54:51 预测尚未退出，未见锁停。原端收齐后接 07 配对，再接 08 预测和配对。 按 06 实耗，每次配对约半小时。07 预测已超过 92 分钟，08 预测预留按 07 实耗向上取整分再加 5 分钟。20:40 为组内排程截止。[C14][C15] 第 2 行 [C16][C42][C17][C18] 第 3–7 行 [N01]

## AutoBot nuPlan 追加评估 Q6

**原单已闭合。** 首次交接因解释器缺少封印检查的命令名，14:42:55 退出 80，未启动读取器。按原单保留签名并更换计次公钥及监督进程，14:56:16 接续，15:45:54 完成桌面对账。读端耗时 49 分 34 秒，4,817 窗读齐，24 项复现通过，主表已封，子进程无失败，退出 0。两段合计评估、标签打开、目录创建、文件独占写入各一次，未回读留存件。15:46:54 仅取三份获准汇总。[C21][C22] 第 5–9 行 [C23] 第 5 行 [C24][C25] 第 1–24 行 [C26][C27] 第 1–7 行 [C28][C39] 第 328–349 行

**资源已交还。** 已结束的 Wayformer 不再单扣。运行中的 K6 维持原票 70＋24 GiB。Q6 的 24 GiB 是主机可用量下限，18 GiB 是早期估计。扣除不重叠阶段、收紧分组数组上界后按 14 GiB 新增量共卡，未测全程峰值。T1 只另计实际并发的未体现增量及余量。[C01] 第 22 行 [C19] 第 3–15 行 [C05] 第 9 行 [N01]

在 4,817 窗、243 个车日的共同支持上按原权重比较，4,081 窗可替换。[C37] 第 10 行 [C38] 第 26–43 行。k 是替换预算。正值表示该策略比对照误差更低，单位均为 mm。两列依次为城市分层车日带和车辆、日期双向聚类带，名义覆盖率均为 98.75% [C101]。同一 k 对 N6 的均值至少达到 Δ = 3.185225 mm 且两带下端都大于 0 才通过。[C102][C20] 第 6 行 [C29] 第 1 行

| 比较 | 三颗均值 | 车日 | 双向聚类 | 判读 | 核对 |
|---|---:|---:|---:|---|---|
| S₂−N6 | +3.436533 | [1.478, 5.395] | [0.864, 6.009] | 通过 | [C103][C104][C105][C106][C107] |
| S₃−N6 | +3.188270 | [1.196, 5.180] | [0.362, 6.014] | 通过 | [C123][C124][C125][C126][C127] |
| S₅−N6 | +2.671195 | [0.624, 4.719] | [0.201, 5.141] | 未达 Δ | [C143][C144][C145][C146][C147] |
| S₂−S | -0.357630 | [-1.437, 0.721] | [-1.626, 0.911] | 描述 | [C163][C164][C165][C166][C167] |
| S₃−S | -0.605893 | [-1.835, 0.623] | [-2.212, 1.000] | 描述 | [C183][C184][C185][C186][C187] |
| S₅−S | -1.122968 | [-2.498, 0.252] | [-2.843, 0.597] | 描述 | [C203][C204][C205][C206][C207] |

k＝3 的点值只比 Δ 高约 3 微米，不能说区间下端也超过 Δ。k＝5 的两带均在 0 以上，点值仍低于 Δ。对单对象 S 的直接比较在看过 WOMD 和留出单对象结果后提出，仅作描述。三档均值为负，两带均跨 0，逐颗 9 个点值中仅 08 的 k＝3 为正。既不能认定多换更好，也不能据此断言多换有害或决定扩模型。[C20][C29]

<details>
<summary>三颗种子逐档配对结果及两类区间，单位 mm</summary>

| 比较 | 种子尾号 | 点值 | 车日 | 双向聚类 | 核对 |
|---|---|---:|---:|---:|---|
| S₂−N6 | 06 | +4.176 | [1.399, 6.954] | [0.839, 7.513] | [C108][C109][C110][C111][C112] |
| S₂−N6 | 07 | +4.437 | [1.712, 7.162] | [0.846, 8.029] | [C113][C114][C115][C116][C117] |
| S₂−N6 | 08 | +1.696 | [-1.217, 4.610] | [-2.323, 5.716] | [C118][C119][C120][C121][C122] |
| S₃−N6 | 06 | +3.791 | [0.693, 6.889] | [-0.274, 7.857] | [C128][C129][C130][C131][C132] |
| S₃−N6 | 07 | +3.713 | [0.812, 6.613] | [0.172, 7.254] | [C133][C134][C135][C136][C137] |
| S₃−N6 | 08 | +2.061 | [-0.994, 5.115] | [-2.350, 6.471] | [C138][C139][C140][C141][C142] |
| S₅−N6 | 06 | +3.426 | [0.179, 6.673] | [-0.598, 7.449] | [C148][C149][C150][C151][C152] |
| S₅−N6 | 07 | +3.190 | [0.275, 6.105] | [-0.527, 6.907] | [C153][C154][C155][C156][C157] |
| S₅−N6 | 08 | +1.398 | [-1.736, 4.532] | [-2.322, 5.118] | [C158][C159][C160][C161][C162] |
| S₂−S | 06 | -0.824 | [-2.762, 1.113] | [-2.390, 0.741] | [C168][C169][C170][C171][C172] |
| S₂−S | 07 | -0.108 | [-1.882, 1.666] | [-2.545, 2.329] | [C173][C174][C175][C176][C177] |
| S₂−S | 08 | -0.141 | [-2.368, 2.086] | [-2.266, 1.985] | [C178][C179][C180][C181][C182] |
| S₃−S | 06 | -1.209 | [-3.600, 1.182] | [-3.967, 1.549] | [C188][C189][C190][C191][C192] |
| S₃−S | 07 | -0.832 | [-3.018, 1.354] | [-3.417, 1.753] | [C193][C194][C195][C196][C197] |
| S₃−S | 08 | +0.224 | [-2.316, 2.763] | [-2.097, 2.545] | [C198][C199][C200][C201][C202] |
| S₅−S | 06 | -1.575 | [-4.084, 0.934] | [-4.829, 1.679] | [C208][C209][C210][C211][C212] |
| S₅−S | 07 | -1.355 | [-3.718, 1.008] | [-4.167, 1.457] | [C213][C214][C215][C216][C217] |
| S₅−S | 08 | -0.439 | [-3.045, 2.168] | [-3.030, 2.152] | [C218][C219][C220][C221][C222] |

</details>

### 单对象 S 的收益来自哪里

单对象 S 的平均改善主要来自少损。以 C-med 为共同参照，分别比较 S 和 N6 的改善正部及损失，得到净改善和净少损。07 的净改善为负，少损抵消了这项劣势。按全体权重，D_A 是 S 合法出手窗的贡献，未出手有符号项补足总量，T_off 累加未出手窗差值的绝对值。此分解不作因果解释。[C29] 第 1 行 [C30] 第 26–55、98–105 行 [C31] 第 36–60 行 [C32] 第 21–44 行

| 种子 | S−N6 | 净改善 | 净少损 | D_A | 未出手有符号 | T_off | 核对 |
|---|---:|---:|---:|---:|---:|---:|---|
| 均值 | +3.794163 | +0.535528 | +3.258635 | +3.465039 | +0.329124 | 2.903054 | [C223][C224][C225][C226][C227][C228] |
| 06 | +5.001 | +4.540 | +0.460 | +4.814 | +0.187 | 0.641 | [C236][C237][C238][C239][C240][C241] |
| 07 | +4.545 | -5.698 | +10.243 | +3.808 | +0.737 | 7.655 | [C249][C250][C251][C252][C253][C254] |
| 08 | +1.837 | +2.764 | -0.927 | +1.773 | +0.064 | 0.413 | [C262][C263][C264][C265][C266][C267] |

<details>
<summary>同次正负部与事后二选一对照，单位 mm</summary>

每种净项均由该项的逐窗正部扣除反向代价。R 按每窗事后取 C-med、N6 中较小的误差，再减 S 的误差。R 为负说明 S 未达到事后择优水平。各列独立取整。[C29][C30]

| 种子 | S 损失 | N6 损失 | 改善正部 | 少损正部 | 改善代价 | 少损代价 | 事后二选一差 R | 核对 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 均值 | 14.891 | 18.150 | 9.584 | 10.528 | 9.048 | 7.270 | -14.356 | [C229][C230][C231][C232][C233][C234][C235] |
| 06 | 14.630 | 15.091 | 13.076 | 10.093 | 8.536 | 9.633 | -10.090 | [C242][C243][C244][C245][C246][C247][C248] |
| 07 | 14.819 | 25.062 | 7.291 | 15.221 | 12.989 | 4.978 | -20.517 | [C255][C256][C257][C258][C259][C260][C261] |
| 08 | 15.224 | 14.297 | 8.384 | 6.270 | 5.620 | 7.198 | -12.460 | [C268][C269][C270][C271][C272][C273][C274] |

</details>

**探索分组仅披露覆盖。** A 分支按当帧 30 米内其他车辆数分为 0–4、5–9、至少 10 辆，分别覆盖 1,708、1,397、1,712 窗，涉及 240、232、211 个车日。车日可跨组。稀疏保护下未返回分组效应，不能据此判断哪类场景受益。[C29][C33][C34] 第 103–119 行

## 243 的 NDPNet 更正与其他线路

十窗四对交叉 57,204 次，首选、前 30 帧坐标和六分数逐字节一致。与历史正式、批量首选分别差 3、7 行。60 帧触发 11 窗，前 30 帧仅 10 窗。后续旧清单计数断言失败保留，另按 67 件核对。[C03] 第 1–15 行 [C43] 第 1 行 [C02] 第 24–35 行

N1 08 的 12 行均精确并列。N2 06 仅 2 行并列，其余 8 行严格领先 1–2 个固定单位。2⁻²⁴ 未必是一个浮点末位，两分数可反向变化。噪声均值为 0 不能推出比值偏移方向。九窗占逐窗最大替换距离之和约 99.46% [C301]。同菜单同真值下，事后提升空间变动的全窗平均上界约 0.201 mm [C302]，不约束迁移比。N2 07、08 仍缺测，V 与噪声暂停不变。[C01] 第 59–69 行 [C02]

AutoBot 与 Wayformer 已有 WOMD 结果不重开。a05 结项，摆放上界不作实测差，原同会话代办例外未延续。142 的 MTR nuPlan 08 与 139 分开，既有回执仅证训练进度。Wayformer nuPlan 尚缺 MIG 实例绑定和第 13 项许可。[C01] 第 54、73 行 [C40][C44]

## 关键路径、SHA-256 与逐值核对

T5 为 `D:\Codex\2026-10-23\task-5`。按 C 编号查阅下表。Q6 三份汇总的授权投影见 [C29] 第 1 行。

```claims
C01 | sha | T5\cl_mainline_next_keyan10_return_20261220\NEXT_KEYAN10_RETURN_20261220.md | a2e5ba87b1d64e06d318c71819bf4aad2cc6199f7e196aa75bff052723be9aba
C02 | sha | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 5424ebe38fda90cb16cdc7714e6f12b87cd1d9fa76ff355e703282fd3e24fee8
C03 | sha | T5\cl1330_keyan10\records\cross30.txt | 7815426c082506f478ef41133eca101ee23da0fb52d6c6a0167ca9893b8851ff
C04 | sha | T5\cl_mainline_check_1330_20261220_1225\FOLLOW_t_241.txt | 027ef50508de88b34dbad52e8f2e27ed21a4780e004d638c98c93b7ca25bf572
C05 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\sim30\sim04.txt | c8891684c58b84784fc3e69c7bd527c444fc7462fe0ed79f389a8ce7237f8da7
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\prep30_r4\HANDOFF.txt | f1adbaf284df3b02d805872f4499c2a6e6771e7fa0de7d4a7a9761e0caa86f66
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\receipt07b13.out | af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e
C09 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C10 | sha | T5\cl1330_keyan10\mt\OWNER08P_r2.txt | aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C11 | sha | T5\cl1330_keyan10\mt\DIAG07_HANDOFF.md | aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\startnow08.out | 305cd70b44d5495ca4c131867343c47ed91b9f57bbc61b10734ef34c83f44d9d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\receiptF08.out | fd440c0d593dd38fcf73bbda975ee9f36a3071a38031123feb3e564898116027
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10159_10.4.42.241\stdout.txt | 44082f6da066958cc9a5c5e0d8e27c35b964b0fb3a64de6b0d07828e449293df
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10175_10.4.42.241\stdout.txt | 291782393f5e7a75c3456b6b20c2c653983fc3eb53e5b431642a7e22ee174f77
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10178_10.4.42.241\stdout.txt | 145c6d92496eae1c9c5fe3a00fb0c20ad36cd9bd21ce43d5fd14f27f20eaa574
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10204_10.4.42.241\stdout.txt | 67433550367677afb7ea3efd91d6d0868d008d604f4e4afb95f500b33f5a9b0d
C18 | sha | T5\cl1330_keyan10\mt\PRIORITY_FOLLOW30.md | 0da4da1e4d73c44ea8199f7efef81b3558b6b38398e633f12a8da6fe0727949a
C19 | sha | T5\cl1330_keyan10\q6\SCHEDULE_241_r2.md | 0e22e02d41256eb334273a2c487951a1a8c97cbfd56eeb1a89d272215104bd7b
C20 | sha | T5\cl1330_keyan10\q6\REQUEST.txt | 0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d
C21 | sha | T5\cl1330_keyan10\q6\OWNER.txt | 8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069
C22 | sha | T5\cl1330_keyan10\q6\RESUME_10189.md | ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7
C23 | sha | T5\cl1330_keyan10\q6\OWNER_RESUME_10189.md | 88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10195_10.4.42.241\meta.json | e2baeee1eb18607583d837aadbd9b9efae23e9a88623b35de4ff9bc3855ebc0f
C25 | sha | T5\cl1330_keyan10\q6\station\Q6-CL1330-a01-resume\DONE.json | f3ae50829524a98cd90db0e0c3cfbb8f0d14ce7bbdb3ae801b09a83d321a218f
C26 | sha | T5\cl1330_keyan10\q6\station\Q6-CL1330-a01-resume\complete.json | 8f37e49e8cfce16caaacd8ef2d8706680941802f5a01c588dfea0a9911480953
C27 | sha | T5\cl1330_keyan10\records\q6_receipt_closed.txt | 26cbbd50d50e8c97540a779449992bbd831005719ee162a1c479d56deb2f9901
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\meta.json | fc0dee0acf505b69990f74ec5f8c0700b61b53decaa4a87d7164d5f498125691
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C30 | sha | T5\cl1330_hp_origin\ac2\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C31 | sha | T5\cl1330_hp_origin\ac2\tables21.py | b4810f9018459ca25c67eae249acae8077996ea38971e279cc4ab3d52ea34c2e
C32 | sha | T5\cl1330_hp_origin\ac2\supplement30.py | a0d89c7e637c78323d70e2da632065b1ed6b242aa005a9059b26f000ee873e0c
C33 | sha | T5\cl1330_hp_origin\ac2\history.py | 82f8cb19096717fdbd76fe0414805d331f4a299b47f7ab642d9015d584ca002f
C34 | sha | T5\cl1330_hp_origin\ac2\scene.py | feab9ad2913ce5915a27b06993fb5bcd91fb299f12054dbbf458cb85db084477
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10203_10.4.42.241\stdout.txt | 50383593da99c7b7a7543e64051817f5df651e3115394e07ab105e1748557f7b
C36 | sha | T5\cl_mainline_review_handback_20261220\HOLD_139.txt | 1c6c6ce71efa444943e2566fc1ff3f2f488de856a342450f264d374faddb43be
C37 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C38 | sha | T5\cl1330_hp_origin\site30\paper30.py | 0da43aa9dd1620be45e3ab64c00f38f16ecb59efd53b9b9c5a80e1ad9e0a0191
C39 | sha | T5\cl1330_hp_origin\ac2\ho_label.py | 2858a84b03aa127899aa8ee63365c0897e27a824e37fbc05a322e8e2bc76fb1f
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\REPORT_CL1330_WF.md | 6524905b1b3f1632fab3f44c9e3cdaca817c10beb0e400267ab58f8c6f97aee4
C41 | sha | T5\cl1330_keyan10\records\verify_diag.txt | cae19a8c5e3caf363864d820201a8b3182fdcec523eaeb5520abb78070d6c95f
C42 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10180_10.4.42.241\stdout.txt | 104f4b71049aea491629a4c41d4bd6eabed27bbf3579cf16c20af19b8c1df054
C43 | sha | T5\cl1330_keyan10\records\audit30.txt | 641f90038c5c027f2f23f2a9105c6faa5a1f63ddf83ffab9a3dd8d8b75c8b3be
C44 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3256_10.2.15.142\stdout.txt | 782235c7e5a9d8e0dc02cc8cd0b944db6ad103addeba7c7bd8e464e3e0b6a96a
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\startC08.out | 4191993c4da7e45c15cb4e992e4ea1c833375bc75a0fb2c169e9602776225551
C101 | value | T5\cl1330_keyan10\q6\REQUEST.txt | 6 | 名义 ([0-9.]+)% | 98.75% | point | single
C102 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.1852250056378315)(?![\d.]) | 3.185225 | point | single
C103 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.4365331125856216)(?![\d.]) | +3.436533 | point | single
C104 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.4777466964552282)(?![\d.]) | 1.478 | point | single
C105 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.3953195287160165)(?![\d.]) | 5.395 | point | single
C106 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.8640153489672486)(?![\d.]) | 0.864 | point | single
C107 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.009050876203995)(?![\d.]) | 6.009 | point | single
C108 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.176214252436094)(?![\d.]) | +4.176 | point | single
C109 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.3988719235346392)(?![\d.]) | 1.399 | point | single
C110 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.9535565813375495)(?![\d.]) | 6.954 | point | single
C111 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.8390003523600793)(?![\d.]) | 0.839 | point | single
C112 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.513428152512109)(?![\d.]) | 7.513 | point | single
C113 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.437106391836153)(?![\d.]) | +4.437 | point | single
C114 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.7124329972949126)(?![\d.]) | 1.712 | point | single
C115 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.161779786377394)(?![\d.]) | 7.162 | point | single
C116 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.8456374047114785)(?![\d.]) | 0.846 | point | single
C117 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(8\.028575378960827)(?![\d.]) | 8.029 | point | single
C118 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.696278693484617)(?![\d.]) | +1.696 | point | single
C119 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.2169470100490416)(?![\d.]) | -1.217 | point | single
C120 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.609504397018275)(?![\d.]) | 4.610 | point | single
C121 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.3233606804669327)(?![\d.]) | -2.323 | point | single
C122 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.715918067436166)(?![\d.]) | 5.716 | point | single
C123 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.188270040112771)(?![\d.]) | +3.188270 | point | single
C124 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.196468201864596)(?![\d.]) | 1.196 | point | single
C125 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.180071878360945)(?![\d.]) | 5.180 | point | single
C126 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.3624360062598049)(?![\d.]) | 0.362 | point | single
C127 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.014104073965737)(?![\d.]) | 6.014 | point | single
C128 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.791296858359919)(?![\d.]) | +3.791 | point | single
C129 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.693311899473843)(?![\d.]) | 0.693 | point | single
C130 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.8892818172459975)(?![\d.]) | 6.889 | point | single
C131 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.2743537787371615)(?![\d.]) | -0.274 | point | single
C132 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.856947495457)(?![\d.]) | 7.857 | point | single
C133 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.712807869726432)(?![\d.]) | +3.713 | point | single
C134 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.812177176288813)(?![\d.]) | 0.812 | point | single
C135 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.613438563164051)(?![\d.]) | 6.613 | point | single
C136 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.1719572204594706)(?![\d.]) | 0.172 | point | single
C137 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.253658518993394)(?![\d.]) | 7.254 | point | single
C138 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.060705392251961)(?![\d.]) | +2.061 | point | single
C139 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.9936348599368916)(?![\d.]) | -0.994 | point | single
C140 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.115045644440814)(?![\d.]) | 5.115 | point | single
C141 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.349541530419592)(?![\d.]) | -2.350 | point | single
C142 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.470952314923514)(?![\d.]) | 6.471 | point | single
C143 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.671194916013198)(?![\d.]) | +2.671195 | point | single
C144 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.6235440072648251)(?![\d.]) | 0.624 | point | single
C145 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.718845824761572)(?![\d.]) | 4.719 | point | single
C146 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.2013253372005428)(?![\d.]) | 0.201 | point | single
C147 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.141064494825853)(?![\d.]) | 5.141 | point | single
C148 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.4256386751329013)(?![\d.]) | +3.426 | point | single
C149 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.1785704037019915)(?![\d.]) | 0.179 | point | single
C150 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.672706946563811)(?![\d.]) | 6.673 | point | single
C151 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.5980235963068687)(?![\d.]) | -0.598 | point | single
C152 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.449300946572672)(?![\d.]) | 7.449 | point | single
C153 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.189758496739093)(?![\d.]) | +3.190 | point | single
C154 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.2746898473330335)(?![\d.]) | 0.275 | point | single
C155 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.104827146145153)(?![\d.]) | 6.105 | point | single
C156 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.5271724593299649)(?![\d.]) | -0.527 | point | single
C157 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.90668945280815)(?![\d.]) | 6.907 | point | single
C158 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.3981875761676001)(?![\d.]) | +1.398 | point | single
C159 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.7355866231167167)(?![\d.]) | -1.736 | point | single
C160 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.531961775451918)(?![\d.]) | 4.532 | point | single
C161 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.321520967156907)(?![\d.]) | -2.322 | point | single
C162 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.117896119492107)(?![\d.]) | 5.118 | point | single
C163 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.3576301214983013)(?![\d.]) | -0.357630 | point | single
C164 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.4366498042962865)(?![\d.]) | -1.437 | point | single
C165 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.7213895612996839)(?![\d.]) | 0.721 | point | single
C166 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.6259271593001383)(?![\d.]) | -1.626 | point | single
C167 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.9106669163035357)(?![\d.]) | 0.911 | point | single
C168 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.8243061370811531)(?![\d.]) | -0.824 | point | single
C169 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.7617482861841975)(?![\d.]) | -2.762 | point | single
C170 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.1131360120218914)(?![\d.]) | 1.113 | point | single
C171 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.3900264366838586)(?![\d.]) | -2.390 | point | single
C172 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.7414141625215525)(?![\d.]) | 0.741 | point | single
C173 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.10783542762389278)(?![\d.]) | -0.108 | point | single
C174 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.882011077235194)(?![\d.]) | -1.882 | point | single
C175 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.6663402219874082)(?![\d.]) | 1.666 | point | single
C176 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.54468375035986)(?![\d.]) | -2.545 | point | single
C177 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.3290128951120743)(?![\d.]) | 2.329 | point | single
C178 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.14074879978985844)(?![\d.]) | -0.141 | point | single
C179 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.3679542607196353)(?![\d.]) | -2.368 | point | single
C180 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.086456661139919)(?![\d.]) | 2.086 | point | single
C181 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.266045003611035)(?![\d.]) | -2.266 | point | single
C182 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.984547404031318)(?![\d.]) | 1.985 | point | single
C183 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.6058931939711519)(?![\d.]) | -0.605893 | point | single
C184 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.8347150655687332)(?![\d.]) | -1.835 | point | single
C185 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.6229286776264291)(?![\d.]) | 0.623 | point | single
C186 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.2122788655427224)(?![\d.]) | -2.212 | point | single
C187 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.0004924776004187)(?![\d.]) | 1.000 | point | single
C188 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.2092235311573278)(?![\d.]) | -1.209 | point | single
C189 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.600362266773585)(?![\d.]) | -3.600 | point | single
C190 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.1819152044589292)(?![\d.]) | 1.182 | point | single
C191 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.9674247210597384)(?![\d.]) | -3.967 | point | single
C192 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.5489776587450825)(?![\d.]) | 1.549 | point | single
C193 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.8321339497336141)(?![\d.]) | -0.832 | point | single
C194 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.0183630234344623)(?![\d.]) | -3.018 | point | single
C195 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.3540951239672347)(?![\d.]) | 1.354 | point | single
C196 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.416859639667317)(?![\d.]) | -3.417 | point | single
C197 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.7525917402000886)(?![\d.]) | 1.753 | point | single
C198 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.22367789897748597)(?![\d.]) | +0.224 | point | single
C199 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.3159261961772657)(?![\d.]) | -2.316 | point | single
C200 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.763281994132238)(?![\d.]) | 2.763 | point | single
C201 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.097293106846721)(?![\d.]) | -2.097 | point | single
C202 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.544648904801693)(?![\d.]) | 2.545 | point | single
C203 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.1229683180707246)(?![\d.]) | -1.122968 | point | single
C204 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.4975268940028377)(?![\d.]) | -2.498 | point | single
C205 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.25159025786138844)(?![\d.]) | 0.252 | point | single
C206 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-2\.8425652116073357)(?![\d.]) | -2.843 | point | single
C207 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.5966285754658867)(?![\d.]) | 0.597 | point | single
C208 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.5748817143843459)(?![\d.]) | -1.575 | point | single
C209 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-4\.083836648624636)(?![\d.]) | -4.084 | point | single
C210 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.9340732198559429)(?![\d.]) | 0.934 | point | single
C211 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-4\.829198367540117)(?![\d.]) | -4.829 | point | single
C212 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.6794349387714256)(?![\d.]) | 1.679 | point | single
C213 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-1\.355183322720953)(?![\d.]) | -1.355 | point | single
C214 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.7179445950340915)(?![\d.]) | -3.718 | point | single
C215 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.007577949592185)(?![\d.]) | 1.008 | point | single
C216 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-4\.1671376329941)(?![\d.]) | -4.167 | point | single
C217 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.4567709875521937)(?![\d.]) | 1.457 | point | single
C218 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.4388399171068751)(?![\d.]) | -0.439 | point | single
C219 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.045333449832058)(?![\d.]) | -3.045 | point | single
C220 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.167653615618308)(?![\d.]) | 2.168 | point | single
C221 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-3\.0295818338324336)(?![\d.]) | -3.030 | point | single
C222 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.1519019996186834)(?![\d.]) | 2.152 | point | single
C223 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.794163234083923)(?![\d.]) | +3.794163 | point | single
C224 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.5355281830576519)(?![\d.]) | +0.535528 | point | single
C225 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.258635051026271)(?![\d.]) | +3.258635 | point | single
C226 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.465038891804571)(?![\d.]) | +3.465039 | point | single
C227 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.329124342279352)(?![\d.]) | +0.329124 | point | single
C228 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.903054323391411)(?![\d.]) | 2.903054 | point | single
C229 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(14\.89135637716516)(?![\d.]) | 14.891 | point | single
C230 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(18\.14999142819143)(?![\d.]) | 18.150 | point | single
C231 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(9\.583561633348998)(?![\d.]) | 9.584 | point | single
C232 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(10\.528230333260582)(?![\d.]) | 10.528 | point | single
C233 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(9\.048033450291346)(?![\d.]) | 9.048 | point | single
C234 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.269595282234311)(?![\d.]) | 7.270 | point | single
C235 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-14\.355828194107508)(?![\d.]) | -14.356 | point | single
C236 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.000520389517248)(?![\d.]) | +5.001 | point | single
C237 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.540326879850505)(?![\d.]) | +4.540 | point | single
C238 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.4601935096667429)(?![\d.]) | +0.460 | point | single
C239 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.813811753543052)(?![\d.]) | +4.814 | point | single
C240 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.18670863597419468)(?![\d.]) | +0.187 | point | single
C241 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.6414018948804898)(?![\d.]) | 0.641 | point | single
C242 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(14\.630467211018463)(?![\d.]) | 14.630 | point | single
C243 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(15\.090660720685205)(?![\d.]) | 15.091 | point | single
C244 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(13\.075919652067512)(?![\d.]) | 13.076 | point | single
C245 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(10\.093197016526652)(?![\d.]) | 10.093 | point | single
C246 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(8\.535592772217008)(?![\d.]) | 8.536 | point | single
C247 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(9\.63300350685991)(?![\d.]) | 9.633 | point | single
C248 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-10\.090140331167959)(?![\d.]) | -10.090 | point | single
C249 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.544941819460046)(?![\d.]) | +4.545 | point | single
C250 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-5\.698213667668828)(?![\d.]) | -5.698 | point | single
C251 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(10\.243155487128874)(?![\d.]) | +10.243 | point | single
C252 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(3\.808206028437191)(?![\d.]) | +3.808 | point | single
C253 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.736735791022855)(?![\d.]) | +0.737 | point | single
C254 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.65450318543135)(?![\d.]) | 7.655 | point | single
C255 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(14\.819241421042804)(?![\d.]) | 14.819 | point | single
C256 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(25\.062396908171678)(?![\d.]) | 25.062 | point | single
C257 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.290616840066664)(?![\d.]) | 7.291 | point | single
C258 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(15\.221197669702326)(?![\d.]) | 15.221 | point | single
C259 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(12\.988830507735493)(?![\d.]) | 12.989 | point | single
C260 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(4\.978042182573452)(?![\d.]) | 4.978 | point | single
C261 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-20\.517455088711632)(?![\d.]) | -20.517 | point | single
C262 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.8370274932744755)(?![\d.]) | +1.837 | point | single
C263 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(2\.7644713369912752)(?![\d.]) | +2.764 | point | single
C264 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-0\.9274438437167998)(?![\d.]) | -0.927 | point | single
C265 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(1\.773098893433469)(?![\d.]) | +1.773 | point | single
C266 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.0639285998410062)(?![\d.]) | +0.064 | point | single
C267 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(0\.413257889862393)(?![\d.]) | 0.413 | point | single
C268 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(15\.224360499434214)(?![\d.]) | 15.224 | point | single
C269 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(14\.296916655717414)(?![\d.]) | 14.297 | point | single
C270 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(8\.384148407912816)(?![\d.]) | 8.384 | point | single
C271 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(6\.270296313552767)(?![\d.]) | 6.270 | point | single
C272 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(5\.619677070921541)(?![\d.]) | 5.620 | point | single
C273 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(7\.197740157269567)(?![\d.]) | 7.198 | point | single
C274 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | 1 | (?<![0-9.\-])(-12\.459889162442938)(?![\d.]) | -12.460 | point | single
C301 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 33 | percent (\S+)$ | 99.46% | point | single
C302 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 25 | bound (\S+) windows | 0.201 | point | single
N01 | nocode | 当前分工、调度处置与由实收时长外推的时间估计，均不充作完成回执
```
