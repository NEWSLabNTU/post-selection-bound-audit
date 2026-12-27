# CL1314 · 主线进展与条件交接 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 00:23 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 论文证据

**没有新增正式论文数字。** 本轮解决的是 AutoBot 内存估算、Wayformer 原生例外和三读代码准备，以及两台服务器后续如何接卡。没有据此判定跨架构方向。五模型八组合第一份正式结果仍按同颗、同窗、同折、同支持报告，保留负值、未定和缺格。[C001][C005][C006][C007]

人工正控只复算既有输出。空白与打乱的 W4、W2 均为零，植入的 W1 为 68.474235 mm，W4 为 68.345026 mm，W2 为 0.129209 mm。同窗对均匀替换的期望优势下界为 61.395393 mm。小 W2 与有区分能力可以同时出现，因为同信息修正已拿走这项构造中几乎全部可得收益。该诊断不估计真实跨架构效应。大位移也不等于大收益。未重跑正控，未追加探索读取。[C008][C009][C010][C007]

以 ADE 降低为正，单位 mm。同次保留 B＝C-eval−S0、W3＝C-train−S0、B−W3，W4＝N6−C-eval、N6−S0，W2＝S−N6、W1＝S−C-eval＝W4＋W2 和 S−S0。逐颗与合格合并分别给带，实际差值由配对重抽独算。WF 与 MTR 用 F0-36，K31 用 F0-29。没有将两个区间的端点相加，也不把分解当成因果。[C001][C005][C011]

## 原任务、实际进度与接续

台北时间。下表计算节点均为带条件的推算。科学验收、实际释放、主机实测与读取许可按各自原令处理，不能把估算时刻当成已启动。[C001][C012][C007]

| 原端和资源 | 真实进度与收货证据 | 下一处阻塞及接手动作 | 最早计算与正式可读条件 |
|---|---|---|---|
| MTR WOMD 06，241 GPU0 | 12 月 16 日 19:33:06 原续跑进程启动。23:48:05 已提交 3,167 窗、1,751,471 动作。23:51:14 进程 1002362 仍在。[C013][C014][C012] | 原收货端等单行 C 跑完，核两臂退出、原回读及科学验收后放卡。[C001][C015] | 12 月 19 日 13:55 或 15:17 完算，假定两小时验收约 15:55 或 17:17 交卡。正式主表还需另两颗、训练及读令。[C012][C001] |
| Wayformer WOMD，241 CPU 和 GPU0 | 12 月 16 日 23:07:58 六件已收。调序入口与不开件回执核对通过静态复核，O 未发。[C016][C017][C018] | 原端补齐非 O 现场依赖与三读冻结，调度按下文判定。[C019][C001] | O 先行约 12 月 19 日 16:06 完算。正式首读至少等 O 回读、最终绑定和首读授权，暂无可信出表钟点。[C012][C019][C020] |
| AutoBot 多对象留出，241 GPU0 | 12 月 16 日 23:54:05–06 仅 HP-M 结束。H 未开，配对未发。[C006][C021] | 原端与 CL253 对齐整段可用容量、只读保管和无写者证据后，在连续用卡窗口启动 H。[C006][C022] | 若接放卡，最早 12 月 19 日 15:55 后。另计 H 和装载，配对约 30.38–56.88 卡时。无标签结果不产生正式收益。[C001][C012][C022] |
| DenseTNT WOMD，118 双卡，241 接收 | 12 月 16 日 23:50:02 原子集 202/288，06、07 总检退出零，08 有 10 片，四进程占卡，B1/B2 未发。[C023][C024] | 原端按实际放卡时容量选批次，当前倾向 B2 先行。[C023][C025] | 原任务约 12 月 17 日 13:12–13:46 完算。无停顿约 12 月 18 日 03:35–04:10 到生产端，另计 I/O、验收及空间等待。主读仍待交接与后续决定。[C007][C026][C001] |
| MTR WOMD 07、08，139 GPU0 | 07 的 F 和原回读在主机钟 20:54:04–22:48:03 完成，均退出零。台北 23:48 已核 C 为 156 窗、97,677 动作，尚无终态。[C015][C012] | 原端收齐 07 后核共同问题，放行才接 08，不等 06。[C027][C015] | 维持单卡顺排估 12 月 18 日 06:59、19 日 17:43 收齐，主表还要等 241 的训练与读令。[C012][C015] |
| MTR nuPlan、Wayformer nuPlan，142 与 241 | 沿上轮已核 142 GPU1 训练 07，08 停。未取得本轮新终态。[C009][C028] | 训练端按原收货自然完训。盲拟合三令暂停，首次公开成功锁号。[C001][C028] | 无新增前向或读取时点。[C001] |
| NDPNet WOMD，243 与 241 | 原三账及原队列保留。沿上轮现场，本轮未新开件。[C028][C009] | 原端单核无噪声读者，原 V 不变，噪声暂停。[C001][C028] | 无新增生产或主读时间。133 不拆比较两臂。[C001] |
| AutoBot WOMD | 已结项。[C001] | 保留原判读。[C028] | 不再读取。[C001] |

## Wayformer 的九项核验已完成

负责人批准 WF9 最小申请 r2 第 15–19 行。原端未找到足够的同版旧证。先核 241 的 P5 清单、构建和来源，修复首个失败时的逐窗保留与原因区分，再对实际入口、父进程和外层独审。[C029][C030][C031][C032][C033][C034]

12 月 17 日 00:19:28–00:19:35 台北，241 CPU 仅执行一次 WF9-CL1314-a01。SSH 9654，子进程 2774857。反序列化后立即清未来值，九个输入全部符合指定空掩码 IndexError，意外成功及异常不符均零，评分读取零，子进程、外层和 SSH 均退出零。六项记录摘要、实际命令和批准件均复核。Windows 留存脚本的回车换行归一后与发送字节一致。[C035][C036][C037][C033]

九项证据可支持本构建按原规则排除的原因。此次没有核真值或改变 5,867 到 5,858 的分母。正式读仍须按第 17–18 行核过滤前全体资格。新增 native_link 只在未来获准父端的内存中核对原件、顺序、构建和事件，独立于 r4 的 67 件静态选件，接口差异已通过静态复核，仍须接入原端 claim_metadata_only_once。没有重开九窗。[C005][C038][C039][C036][C040][C041]

三读候选已对照第 7 项对第 4 项原 R² 的复核、严格 2,000 行、受限出件和失效保留。辅助连接修正后，同一赢家键两侧重复只计一次，已到位侧仍独立核验。当前首读的实质缺口是把资格、最终字段投影和失败留证接到原受限父端并完成整套冻结，详见三读稿。O 件和真正首读许可仍待。[C019][C042][C032][C001]

## 241 先后次序与实际内存

12 月 16 日 23:48 至 23:51，原只读命令 check241b.sh、limits241.sh 与 own241.sh 对应 9649–9651。MTR 06 续跑后每秒 6.254 动作，最近十窗每秒 6.120。同卡另有进程 3942957，GPU0 余 21,860 MiB 的同时利用率为百分之百，不能据此认定已释放。[C013][C043][C014][C044][C045][C046][C012]

在 H 或 O 任一预记前按原令第 18–27 行重判。两者齐备且 Wayformer 只差 O 时先做 O，三颗均用清洁解释器独立生产及回读，合计 445,404 行。核空窗、原末槽与 S0 真实同输入及两臂批位置，数值差异单列。完成后直接交给 HP07，不等首读。若首读仍有别的实质阻塞且 HP07 就绪则 HP07 先做。若 HP07 未就绪、O 可做且空档够覆盖装载到交卡才插入。两者都未齐备则继续各自排障。O 异常保号，确认安全释放后再交卡。[C001][C020][C018][C017][C019]

按 15:55 交接基准，O 先做净 0.182 卡时。若 HP07 先做，则按中速或慢速分别约 12 月 20 日 22:29 或 22 日 00:59 做完 O。两者交换顺序不改变净工时总和。上述均未含 H、装载、读写、复核和交接耗时。首读只在已准 CPU、内存和隔离不挤占 HP07 时并行。[C001][C012][C022][C019]

HP-M 原端在 241 按第 17–19 行只核三颗各 4,817 个直接子项，共 14,451 个，名称集合一致，两层退出零。最大分片 41,478,758 B，按原未压缩格式单窗至多 5,734 行。分片加一个副本最多 82,957,516 B，取代先前 44.055 GB 极端量。三颗 CPU 对应数组上界 71,801,520 B，基底 74,832,956,439 B，已知小计 74,987,715,475 B。三份同时各占两倍最大分片时为 75,153,630,507 B。[C021][C006][C047][C007][C048][C049][C050][C051]

两次可用主存分别为 101,251,608,576 和 102,230,257,664 B。按后一种压力情形，其余增量严格上限分别为 26,097,978,068 和 27,076,627,156 B。这是剩余预算，未实测完整峰值。CPU 可见 0–23，描述符软限 1,024，两个卷的用户和组配额均回 ESRCH。尚须合计解包、库、模型、私页、IPC 和竞争写入，核实际可用描述符、个人限额、GPU 峰值及隔离。只读共享还须排除原写句柄和可写别名。落盘后至少保留 2 GiB 有效空间。当前不能开 H。[C007][C013][C043][C006]

放卡且全程资源有据后，同一父端核 15 项，三颗 CPU 全过 56 项布局、17 个键和 23 个投影后逐颗放权重。原摆放与统一摆放各 9,446,433 行，重选至多另加 36,729 行。分列 H→O、O→U、H→U，保留固定选择、首选、出手和组合重选。对 k 为 2、3、5 分别独算 S_k−N6、S_k−S 的点值偏移上界。不能由此推断双带、真实增益或替代 Q6。[C001][C006][C022]

## 118 末颗落点和下游

原端 state118.sh 于 23:50:02 核两盘可用 41,005,768,704 和 61,893,820,416 B，空闲 inode 各 226,442,102 和 111,771,834，块长 4,096。已核两卷原账户配额查询条件。预扣 B2 后默认三颗还差 2,016,995,720 B。上次释放已计入，无其他已证能删的副本。[C024][C023][C025][C052]

先核满 288 个唯一标记、三颗总检、双路干净退出和两卡释放。若现场能同批并保住 B2 启动空间就同批，否则先做独立合格的 B2 再重算。按 B2 支出 896,234,890 B 举例，06 和 07 各把约 152,965 个动作放 home、3,146,289 个放第二盘，整窗就近调整至多 31 行。保留两账后，08 默认仍差 1,924,745,052 至 1,970,292,572 B。[C001][C023][C025]

仅在前两颗和 B2 都验收、默认不可行且实测支持时，08 才能从常规 30/15 GB 转为 25/15 GB，另计至少 2.5/0.5 GB 竞争量。home 目标为 1,902,133 至 1,910,013 个动作，整窗调整至多 31 行，其余在第二盘。保守示例仅余 29,333,348 B，约 36 分钟内 home 已净减少 369,102,848 B。释放时以新快照、配额、实际落盘和峰值重算，不能据此提前承诺末颗。[C001][C025][C023]

B3 和 B4 父端差异已独审。三颗 B1 与 B2 全收后按已选私人 Lab Drive 路径逐颗一次，118 保留原生六路 60 帧及原始对数分数，241 收前 30 帧。公钥预绑定后由两台服务器独立完成。核初始 51.42 GB 加附加开销、逐颗前至少 32 GB 和三颗时限。35 B 小样不能推断 29 GB 吞吐。三颗回读全过再接无标签 B4。私表、B5、切源与正式读另决，保留 CL1205。[C023][C053][C054][C026][C001]

## 139 的接续价值

07 的 F 由原生产、原回读及四件摘要交叉确认。C 累计每秒 29.06 动作，近 32 窗每秒 30.38。台北采集与服务器钟相差约 218 秒，排程使用台北时间。NVMe 余 11.465 GB，按原选择器将 08 两臂及审计放 home，保留 07 两根及运行件。home 现有 423.805 GB，扣余下 C 及 08 预算后约余 164.717 GB。[C015][C012]

维持顺排。按当前速率，假设并行各保留一半速度，三颗可提前约 1.80 小时，但 07 收货推迟，含训练的主表提前量为零。各留百分之四十五则三颗晚约 3.18 小时。这是敏感性计算，没有试启 08。241 的训练校正 a02 在 HP07 和 O 后，净预测 0.94 卡时代理对应 12 月 20 日 23:25 或 22 日 01:55，另计训练配对、独算和核验。[C012][C015][C055][C001][C056][C057]

07 原父端收尾时逐窗重验严格超 1 mm 的首选、六路按位及 64 同号并集明细。候选 A 只在原终态收货时替代一次，核三类边际、并集、首选与次序及集合变化、A 和 W、双臂四退出和有序摘要。仅凭边际和并集一般无法恢复七个互斥格，留空，不能以遗漏仅 64 路超线的 event 代替。不改运行件，不重读诊断。08 仍须 07 科学核验并排除共同问题。06 另核原 32 窗与缺漏，medium 的 718 同机窗、5,140 混机窗分开，不补算。[C058][C059][C015][C032][C027][C001][C060]

## 现在需要负责人决定的事项

本轮没有需要立即决定的事项。建议维持现有顺序。已批准的 WF9 和 HP-M 都按一次结清，不复开。Wayformer 正式首读待原端与读取端凑齐必要证据后单独提交。DenseTNT 按已批批次方案继续，暂无可新增释放的确切对象。没有追加看守或向主线总表转发。[C001][C036][C006][C019][C023]

```claims
C001 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C002 | sha | T5\cl_mainline_next_after1313_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1313.txt | b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C006 | sha | T5\cl1314_hp_origin\HANDOFF_CL1314.md | 0496ff1a0e3c19d32f6f3de2dec4079cd3d2c2b107213b7666704ab098d64b91
C007 | sha | T5\cl1314_keyan10\RECONCILE.txt | 404228558acd4ce91b7d9a98ec57f1d18c3fad8cc9e79adc9a9be04b08a638de
C008 | sha | T5\cl1313_keyan10\DIAGNOSTIC.txt | 0de22842f2b06474f26c78202bb7e21d147622b9690c156600d717fa3c294024
C009 | sha | T5\cl_mainline_review_1313_20261216\OBS_CL1313.txt | 39aecd78ea8f7d15ab7b4bb0435d19b4d84d2e29a1c1ed119733540fec7b7275
C010 | sha | T5\cl_mainline_review_1313_20261216\REVIEW_CL1313.md | b220de8acbc5c7c01c170246e6f410fe649e8198b21f9282873ed68b9b40861a
C011 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C012 | sha | T5\cl1314_keyan10\TIMING.txt | fca0449f79510c7ffea9d618636d3f985e9b718237c216e682c22a8a8f1a5387
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9649_10.4.42.241\stdout.txt | c1f98445faaa64521baeb4f314ff5a1162cded97952f30ea89a08160f028b529
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9651_10.4.42.241\stdout.txt | 5d68eea90a50bb32908bca315676d52afdcfb5b7d968a89cab46973a51576eab
C015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\REPORT_CL1314_r2.md | 17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054
C016 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C017 | sha | T5\cl1314_wfo\CHAIN.json | 13089d1f2109d919abc092f76eb0c8ba290df008fa6fb71f9a855e8162cade64
C018 | sha | T5\cl1314_keyan10\work\rvO.txt | c132a95adc69ab7de50c1e4d0a5a1dee9c5667222e3a3eb68da1bbe7d4b7b0aa
C019 | sha | T5\cl1314_keyan10\READS_CL1314.md | 30f08b574259a731bc39365ed61ee67b01b9cb4f29656670667fe1851b438bd1
C020 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C021 | sha | T5\cl1314_keyan10\OWNER_M.txt | 16ba312228a7c203cc2696627457052c7ef6c9dd3fa4b72296da6f58f09d4658
C022 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C023 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\REPORT_CL1314_DENSE.md | 805ee2d2227588d8630822f617578836773c4febad6e675ccabe0c64766a8aaf
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1314_state01 | f846b9c84275e28b672a575d84a0b14ac973027e6f8320cc0229be0feb628cca
C025 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\space.txt | 034eff03ef396a60d4d3108f68985ef8466ce0ac0e3d4c3596775c52601718d3
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C027 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C028 | sha | T5\cl1313_keyan10\SUMMARY_CL1313.md | bf1792d099f360ef642187710e0d55464c746ce9f9d33a0984e788473327f02c
C029 | sha | T5\cl1314_keyan10\REQUEST_WF9_CL1314_r2.md | 2155f9d6c02a52fe668fd76f3f9d06e4837644cb07d98a7c40b3500e0229de10
C030 | sha | T5\cl1314_keyan10\OWNER_WF9.txt | 615cf94d39f93b05851593352552a2f884dae5e74f0aaffd715b7ee1b591813c
C031 | sha | T5\cl1314_keyan10\work\wf9a.txt | 4f4bf4d037eb6a38b69370ef3323ac3e3a7c73e0abb4cf3df62039d706981132
C032 | sha | T5\cl1314_keyan10\work\rv4.txt | 55180202d12851afb39cde27f339317e5920f3e5fb715a737261c23951d7f819
C033 | sha | T5\cl1314_wf9_parent\CHAIN.json | 908b246bdbf105f45b2199c6fef5707621d3556a2494ee7b1e3b6acabd89f9d8
C034 | sha | T5\cl1314_keyan10\RELEASE_WF9a.txt | 2cb78ed78ab1ddd4f7fc7d4283be35adb23ec6f24bc1a7e37c18eb512be85c74
C035 | sha | T5\cl1314_wf9_parent\RECEIPT_WF9_9654.json | 7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5
C036 | sha | T5\cl1314_keyan10\WF9_CHECK.txt | 4673c4b00c7bcb161f421b9f4c5292b352f3f78e370d15c2ad35e73e9a3554df
C037 | sha | T5\cl1314_keyan10\work\receipt9.py | 7208408468ed495647e1545add68a73fb525373bbaea05cd5bb7584ccc8246c3
C038 | sha | T5\cl1314_keyan10\r4\native_link.py | ecea6deab3b3f44ba2163aac5762ae75aa4f14d6f256a6fe77beb2a406722183
C039 | sha | T5\cl1314_keyan10\work\rvN.txt | 61c4807fcdf22a29972a8494941aa701e941f40a298d41306160874161d8ac91
C040 | sha | T5\cl1314_wf_first\native_provider.py | fbec39a24f773a8f36ce4525bb1afcf665c896b223c5cfad765ae4d4f18632d1
C041 | sha | T5\cl1314_keyan10\r4\READS.tsv | 299b71b5e64ee7fa46c7e23ffe38e986b5e323a643b1edcfbb110241690d2f9e
C042 | sha | T5\cl1314_keyan10\CLAIMS_READS_CL1314.txt | 5164cf318ba1f12083e7edc3ac0d69914f0d100bc42d4e776591ca1a6b8896a1
C043 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9650_10.4.42.241\stdout.txt | 9d10ff078051434282b8f7f7a64ec210cee24484d693f1110a6764276ec22a69
C044 | sha | T5\cl1312_keyan10\work\check241b.sh | 687df83c3e5e7f9e8f58d607aa9f3e22dd354135f6014a04f574d92490a0dcd7
C045 | sha | T5\cl1312_keyan10\work\limits241.sh | 1523d6a5167d94a8046e8b9bfddfb27d0c408ecdab57af88a9eab58adfdaf872
C046 | sha | T5\cl1312_keyan10\work\own241.sh | 9d93b6325fd7a330ee905dcfa77804289f53eb4cbdeb413c29092783a5162e88
C047 | sha | T5\cl1314_hp_origin\HP-M-CL1314-a01.exit.json | 4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a
C048 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C049 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C050 | sha | T5\cl1312_hp_origin\changes\cl1307_hp_heldout\sources.py | 035b57895f5768abd4065b10a5131aaa546e980a857e836646fa4b8412435c04
C051 | sha | T5\cl1314_keyan10\work\finish.py | 1f7f47d2d3d68c0d03d1b397518a0555995e75610230ffc0c5db8d882a2ba210
C052 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\state118.sh | 2e07d62ee95d66b5a9ed28e3a50722e7a5168bb103ff5b1ea8691f1f9f3bcdbf
C053 | sha | T5\cl1314_keyan10\work\rvDT.txt | f6353aa680697004111813f7ee8c92a9cc8e7d4676c339404454806f9f2aa3ed
C054 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C055 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C056 | sha | T5\cl1311_keyan10\SUMMARY_CL1311_r2.md | 4fb0e85d73566c592e3a3048a274a6f8a344c7350716f57ce9e365a291239440
C057 | sha | T5\cl1314_keyan10\work\timing.py | f87f074df9d34be74a1c22cf55f7259a6f635a0a8df85c5a068479722be99c2b
C058 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt_terminal\REVIEW_TERMINAL_139_r2.md | 104bfa1f3fc7b51d5b6884c27a7a5dc23a59e6e94eb060aedfe36cced6485a53
C059 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\SELECTION_07_CL1314.json | 83133977701b558fcb9a7301005543ab920db6dcdead1d4a0267dbf74ab6c38b
C060 | sha | T5\cl1308_keyan10\SUMMARY_CL1308_r3.md | d3e24d8d3564480bc5e8f670b3a455057a766d6f151ea14ccc224a0d97be2353
```
