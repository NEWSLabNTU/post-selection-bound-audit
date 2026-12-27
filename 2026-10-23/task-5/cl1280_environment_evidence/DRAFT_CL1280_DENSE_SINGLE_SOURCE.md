# CL1280 | DenseTNT 单机出数 · 冻结条款变更对照及签字预审包 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:22 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**待审，未切换。** 我建议把 118 定为三颗全部论文预测的唯一来源，133 保留做复现。条件是明签只保存 30 帧的例外、补齐实际进程身份、完成替代 R9 验收。三项尚未齐。另一选择是保留原保存要求，另审 118 全量重写。当前 CL1205 继续有效，不新写 BASELINE，不改变现有子集作业，不开任何读取。本件不要求现在签署。[C01][C02][C03][C07][C08][C19][C44][C68][C72]

**为何值得统一。** 三颗跨机首选序号改变均为零，但同一序号下坐标会动。动作均值与每窗取最大后的均值见区间表第 2–4 行。主读数在窗内选动作，分母、排序、弃权和赢家轨迹都可能受影响。133 与 118 的显卡、Torch、NumPy、cuDNN 和编译扩展一起改变，不能把米级变化归因于 Torch 单项。所有模型不需要彼此采用相同版本，关键是同一模型内部的成对比较。[C14][C15][C31][C32][C47][C57][C58][C59][C74][C77]

## 一　拟替换与保留的条款
以下全为事前草案。C 号对应文末原件路径和 SHA，行号从 1 起计。[C01][N01]

| 原件与行号 | 拟签文字或处置 |
|---|---|
| CL1205 第 11、19–23、27 行 | 保留原三表、首选核对、唯一写入、噪声全套 118 及独立签发。将“正式主结果保留 133”改成“三颗主读、分母、迁移及噪声均锁 118，133 只作隔离的复现参照”。保留原主账字节、来源和不利记录。不能用原批准推定已改源。[C02][C23][C44] |
| CL1202 第 34、35、36 行 | R、V 保留 118。N1、N1b 原生输出、H̄、ρ、ρ_b、P 与 H 的相关，以及 N2 原赢家、保留比、S、T′、S′ 和原 T 全用 118。同一原 T 取经核准 T1 的同源产物，不重复算一套。[C03][C05] |
| CL1202 第 37、38 行 | 第 37 行将 133 改为 118，涵盖 H̄、迁移比、W1–4 及所有主账派生项。第 38 行维持只复用主读 U32，来源随主读变为 118。[C03][C05] |
| CL1202 第 40、41 行及 CL1205 第 27 行 | 改为正文只出 118 主口径。原两机无噪声 H̄、T、有向差、绝对差和以 133 分母重算的 ρ 列入单独复现页，仍须另签复现来源、时序、次数及输出。未取得时保留缺项，不给噪声敏感性解释。原来效应不得小于或等于相应跨机变化的限制继续保留，除非另行裁定。跨机轨迹距离不能代替收益差。[C01][C02][C05][C68] |
| R3 第 25、70–77、101–107 行 | 合同没有把 133 写成独家主机。用补充页限定 DenseTNT 的主账身份，保留支持集、顺序、估计量、全部判据、T1 单次原账及 T3 四件噪声产物边界。来源相同后无需把另一个主账列为 T3 第五件。任何 133 结果的另读均未包括，不能自行增开第四次。T4 仍只作曲线。与 NDPNet 的 V 处置分别写明，不互相套用。[C03][C05] |
| P1 引用的分析派发第 10–12 行、原入口第 61–62、107–116 行 | 原六路原生输出和保存跨度 raw21–80。拟准许 118 对六路做完整 60 帧形状与有限性检查，仅把 raw21–50 的坐标、六个原分数、首选和键持久化。此为保存范围变更。后 30 帧不能回查，133 的后半段不拼接。若不批准例外，原 118 账不足以交付完整原生轨迹。[C03][C08][C19][C20] |
| CL1257 第 11、21、32、34 行 | 保留 21 行双精度世界坐标、raw20 变换、F0 两视图、DenseTNT 原生对数分数。将第 11 行沿用 CL1157 改为新源逐颗重新验收。第 32 行明确源端核过 60 帧、只能回读 30 帧。第 34 行绑定替代件和同一折表。历史报告不回写。[C04][C08][C22] |

## 二　逐项帧需求
计数是单条预测参与计算的最大未来跨度。0 代表此步无需未来坐标。30 均为原始 raw21–50，不能把有 30 帧误当其他输入齐备。A04 第 211、280、527–528 行限定 xy30 与 R/V。原训练 raw80 有效性是训练筛选条件。[C03][C04][C06][C19]

| 读数 | 未来帧与另外所需的输入 | 依据 |
|---|---|---|
| P1 生成、原件保存、有效性 | 生成 60，原保存 60，118 存 30。计分与未来有效性各用 30，名单历史 raw0–20。 | R3:25，派发:10，r4:491–494 [C03][C08][C19] |
| P2 原生 Top-1、J、整轨 minADE@6 | 首选用 0 帧加六分数，J 及每模态 ADE 用 30，六条各自先求均值。 | R3:26 [C03] |
| P3、P4、P5、P6、P7 | 1、2、3 秒取 10、20、30，终点散布用第 30，H_nat 用六条各 30。F0-29 最远 30，F0-36 再加权重与差，分数变换用 0。原 pwADE/F1 不可用，增加到 60 也不解决。 | R3:27–31，CL1257:21 [C03][C04] |
| D1、D2、D3–D5 | S0、均匀替换收益均 30。H_cv 按历史向前外推 3 秒，决策不取未来，执行用 30。G_direct、P_del 训练及兑现各 30，G_rank 探索同理。策略拟合和阈值只消费对应收益。 | R3:37–41 [C03] |
| D6、D7、D8 | C-train 另需训练侧 30×2 校正表。C-eval 用折内 30。折分配 0。 | R3:42–44，CL1194:15 [C03][C56] |
| D9、D10、D11、D12、D13 | N6、S、C、CG、N1–5、S_donor、M1 与 N6-1se 均至 30，另需各自拟合、门和供体。 | R3:45–49 [C03] |
| E1、E2、E3、E4 | 每动作收益、H、H_nat、删除、联合菜单与次序量各 30。W4、W2、W1、W3 两边均为 30。 | R3:55–58 [C03] |
| E5、E6、E7、E8 | CV 与原生 ADE 的 30 帧配对决定可用性。重抽、Δ_W、跨种子合并用这些标量，不增加帧。 | R3:59–62 [C03] |
| E9、E10 | 安慰剂和供体残差 30，分层残差取第 10、20、30 帧，另需历史速度和加速度。 | R3:63–64 [C03] |
| K1、K2 | 原样复测、二轮、D/U1/U32/Uall、相邻差、O 与边界替换均至 30。R 比六路各 30，V 对全存储动作字段。N1、N1b、N2 的增益、比、排序、相关与曲线另需相应噪声账的 30 帧。 | R3:70–71、102–104，A04:211、280 [C03][C06][C62] |
| K3a、K3b | 定向迁移、三颗入向 T、T′ 等各 30，需跨颗同键和同支持。 | R3:72–73 [C03] |
| K4、K5、K6、K7 | 投影和符号、S6 钩子、原赢家变体各 30。K6 为单独校准的正对照，拟合成未来 30，不能拿它当实际评分。次序分解各 30。 | R3:74–77，CL1257:32–34 [C03][C04] |

结论限当前合同。没有一项上述评分要求 raw51–80，原生输出保存要求是独立缺口。30 帧足够算不代表允许替换旧账。[C03][C04][C08][C19][C20]

## 三　身份与重新交付的最小范围
1. 118 的 main_job 第 1–11、27–41、69–80 行给出两卡、环境路径、三颗权重、入口和动作。首次 41 项核对在启动记录第 11 行，终态第 17–20 行 36/36。脚本 dense80.py 核三颗逐片检查和 INVENTORY 第 2–13 行。各颗 12 片、5,858 窗、3,299,254 行。分片表第 2–37 行含整库、行和校验程序 SHA，逐片可回指原记录。S0、D、R、O 全部保留。N2 同机全等仅覆盖无 O 的 3,150,786 行，不能替代主账全量验收。[C07][C09][C48][C49][C50][C51][C52][C57][C58][C59][C63][C64][C65][C66][C67][C75][C76][C77]
2. **未齐的部分。** check_main 第 29–58 行核模型、种子、权重、入口、主账属性、动作表、原生分数和 S0。其摘要未包括各成功进程实际加载库、精度开关、设备和每片 PID 的同一份证明。CL1077 第 47 行与 FACTS 第 10–12 行是 118 零幅环境证据。不能替代三颗正式主账进程自报。先将原三十六片成功尝试的头、命令、日志、实际库和设备勾连，连同 C-train 版本核实。若只能得到静态版本，先交缺口并评估同环境整组重建，不能默认补签。[C07][C08][C15][C16][C51][C56][C63][C64][C65][C72][C73]
3. **R9 新源。** 用各片各自的成功记录和摘要，不从 133 派生件改名。固定模型、种子、权重、检查脚本、源 SQLite、历史表、窗口索引、原动作顺序和物理键。按菜单复建全局序号，不能照数据库字典序导出。每行动作保留原六路世界 xy30 双精度、六分数原字节及首最大。重出每窗起点、行数、键摘要、切片摘要、整流长度和摘要、来源回执、独立逐行复核与到货标记。每颗 9,676,711,982 字节。[C04][C07][C08][C21][C22][C32][C36][C51][C76][C77]
4. **校验与绑定。** 重做 CL1157 第 19–24 行 A1 清单及来源、A2 长度和行布局、A3 窗口与物理动作、A4 有限与首最大、A5 种子权重及源库。按第 21 行不校分数和。重接 CL1257 第 11、21、34 行的 S0/F0 摘要、逐折键、候选配置、K6 模型输入、主读入口和后续 T3/T4 原账引用。既有 118 C-train 及噪声只在依赖摘要不变时沿用。133 旧件隔离供追溯。[C03][C04][C21][C22][C54][C56][C75]
5. **“单机”的边界。** 推荐所有推理账及噪声来源在 118，同一比较两臂共用一个已核的读取环境。若字面要求连最终算术也在 118，仍须把既有历史索引、K31、折表、校正表与统一读取环境绑定到 118，不能照搬 241 的解释器摘要。CL1272 第 22 行未找到对应本地输入。不得为此自行移动受限资料。若保持 241 作为统一读取端，应明确写作“统一 118 预测源，统一 241 后处理”。两者不能混称。[C01][C04][C09][C11][C56][C72]

## 四　工程预算及互不占用
- 允许保存例外且身份通过时，复用主账新增推理 **0 卡时**。三颗共 29,030,135,946 字节。若沿用转运路径，旧导出及独核 1,345 秒，加转运落地全程 988 秒、到货全验 614 秒、S0/F0 接线 80 秒，顺排估算 50.45 分钟。依据 CL1153/1156 第 40–43 行、CL1157 第 15 行、CL1257 第 11 行。写入和接收重叠只算一次。原地省去中转按同速约 34 分钟。均不含来源适配、重签、排队、拟合和评分。工程另按一人梳理分片与导出约半天、复核与重绑约半天预留，属计划预算，未实测。[C04][C21][C22][C32][C75][C77][C78][N01]
- 若保留 60 帧要求或来源补不齐，三颗 118 最近主账作业从 12 月 14 日 12:38:09 到次日 02:38:25，50,416 秒。用两卡全时占用推算 28.01 卡时，未扣等候，未加后半写盘和配套复核。仅新增坐标为 3 × 3,299,254 × 6 × 30 × 2 × 8 = 28,505,554,560 字节，另计库开销。新账若改变前半轨迹或分数，原零幅和正幅依赖须重验并另估。不得拼接或自行启动重写。[C01][C07][C08][C66][C67][C75][C77][C78]
- 以上均未执行。现有 118 两卡维持原作业，241 在 7b 窗口不安排此导出、转运或验收。拟签项为来源、持久化跨度、复现另签及后处理地点。未包含 T1、任何追加访问或开跑授权。[C01][C02][C03][C44][C46][C68][C72]

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C05 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C06 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C09 | sha | T5\cl1272_118_status_and_k6\REPORT_CL1272_118_N2_AND_K6.md | 685d5e68eb3642e9fff183c787a6053c7448c9a4642895ec61069271591abca8
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_total01 | 24004e490cd4774784dce51443ed99ba60d006a3d4a976cc11a1777229573985
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\BY_HOST.tsv | d7c404346cc0ae7f7e9cfef8e9d3ceefe7efe1500203377de2be91ff45707386
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md | f43803d62b551181ef721b3b7c9bb954f80fe5420f5bc29cf3c74422293f7b33
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | adb621f07dc843387e2d134e288a4e2058181a56ce9288383f4139e4cfb82914
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | 49dd181c491c4b709a654acc26ff48d87d4c486ac94d6293b6e05d966e5f4db7
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | 40494d4aeba881644d2fe87193e0ea13b0e9726df78434a260bb71ecf7935a07
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\REPORT_CL1157_r2.md | 6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_baseline01 | 1ee41f7b8a66c0d4f19a71eafcd89736a16b3d9a793bca3feda3080152b9981e
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read03 | 95c36de58a6d5f6bf26da8456d792d9b7dbda96993723acca0b613ac1c4ce1f5
C25 | sha | T5\cl1274_118_priority\distribution08.py | 5914f14abd6f683206446dd5542b34be2f70c1d16eff1f09d1d0607a47e26eb5
C26 | sha | T5\cl1274_118_priority\BY_SHARD_CL1274.tsv | 1b6c4efb9d53affdc823c5199679e4849162e6e0689e75cf407af7e4da0c2beb
C27 | sha | T5\cl1274_118_priority\BY_ACTION_CL1274.tsv | 872b0716a04fc76000f064f93abef993e1c592a95a39440372b7098f99f2bd9f
C28 | sha | T5\cl1274_118_priority\BY_WINDOW_CL1274.tsv | 012baf2033a8e142c366523642510c646f5d7d70e17e03aa46a6439f8fb0be5c
C29 | sha | T5\cl1274_118_priority\GT1M_CL1274.tsv | 5b0d52269c6a22d09eded0ebad3f26ad36d7890ab3ab458acd7018b7af9dbde8
C30 | sha | T5\cl1274_118_priority\CONCENTRATION_CL1274.txt | 1f4fb769471b2b4825e3cbd260d546171ba9e9b12294fa1a42c063e833bbe29c
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\shards\SHARDS.json | bd51dc9e67737369abb52b117e4651ea409620d6bc4e89cbee1e36b67ef409ae
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 3373a9f7c9ddece32cf83eae130e509a066f395b33fc09ecde3785ebb6cc6ac9
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\read133_ledger08_20261213_01.txt | 0ab1da691b169f9463ec23f0b4e613166144f2c36c3553dda395d15322d31a88
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\read133_ledger08_20261213_02.txt | 594e6e23f004275f0a0a6a33726bd171f48cce3bab5e2790540ce359508b093b
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\read133_ledger08_20261213_03.txt | 2bb6e5cb0e42ee6437a016f03a05a636f016605416cd1a811345362e11042e50
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\mtr_reserve133_20261213_01.txt | 0bec3538b0049b4ca0344492bcc99dc8ee1176c20c9729e5cfd00b20f4ed2454
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\REPORT_CL1255A_133.md | 658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_pre01 | 45295cda3210fd3a509915a583ac03d051592923a6ba38efede11d32846d176f
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read01 | 4c2a792872c5bd88acfb9b61cea0b4ef96cb4c21aa6340809fb68c8a93356e29
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read02 | 8ee103d40b8c32d8d97463a9e746319ecbc199f99f2dc777e7b31e3f47bd22ef
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read04 | 29f0cd630120649dbadc63936234c7ce0aee5376aa5ffea3e40108c503623fec
C47 | sha | T5\cl1278_cross_environment_review\REPORT_CL1278_INTERVALS.md | 2d345257db10dd4115ecf14a217ca12d465bbb884742181444ded8c680c11929
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_08.csv | cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\total_main.py | 7071f76db1777f794ce3dd417b5f9c7407015d347f6da9fd937a7fe75973269a
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\ACCEPTANCE_PLAN_CL1167_MAIN118.md | ba9d40feb3c65535166b9369a67dd912bd7235afae7f71906e91f15e6b935d61
C54 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C55 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C56 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\DELIVERY_CL1205_DENSE08_118_VS_133.md | e632753f41b40af8062893c4bda93b8628430bf0dbd00e293791e43301c88757
C61 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C62 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv06_20261214212612 | 058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv07_20261214222512 | 844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv08_20261215024120 | 2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C67 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
C68 | sha | T5\cl1274_118_priority\OWNER_CL1274.txt | 1a54a45c658c607f5520eaa8e238779781909dae90112ff411d60ca7bc7dce01
C69 | sha | T5\cl1274_118_priority\DRAFT_CL1274_DENSE_BASELINE_118.md | 8dd5a8770f7fc9072a54efaf88f2a73d6430893a3ff8b9467ff2a1685eaaadc3
C70 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 5524d2a1b3c0e1e9d2f22e125576059f476717dc18c7c6e251b175bdad31db22
C71 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C72 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C73 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C74 | sha | T5\cl1278_cross_environment_review\INTERVALS_CL1278.tsv | 5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d
C75 | sha | T5\cl1280_environment_evidence\dense80.py | 43bc47c5e53f30e80ed7f87b6402d9a1660a858b81444757581329b0cde5d85e
C76 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_SHARDS.tsv | 4b9ff5eef15784f62e342de5e2afc97d74fe551b0b137e1644fb29c3602ca6cf
C77 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_SEEDS.tsv | 4c14506c13665277fd2beebbf54982cb3761b8d6e1326cb0a8173f06cb93ca5c
C78 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_COST.tsv | 03ebd7d1f5ffe3399da34ee9e25b6ad8869e11f04c840e766cdcc9689e36b5e6
C79 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_OVER_1M.tsv | 39a31df6610fd7eb5b834aa692ec6ca05f8d556401e96800ca004e6381a3caee
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
