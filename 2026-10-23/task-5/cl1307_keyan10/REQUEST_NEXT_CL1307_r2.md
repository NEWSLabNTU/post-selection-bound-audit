# CL1307 · 跨架构两项条件执行申请 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 12:37 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 原端回执与执行准备 [C002][C003][C001]


## 逐项选择，既有许可不变 [C001][C004][C005]

负责人第 65–85、365–385、439–481 行。以下两个范围可以独立批准。只授权相应原执行会话在原身份原域按指定范围接入、现场核查、部署和一次生产及列明的回读。各项只在既有同范围成品未找到、原依据和本单相邻回执核准、最终程序清单和参数经必要复核、现场资源核足、原端回传非敏感准入凭据、实际入口及预记一次性绑定后生效。科研（10）只协调非敏感原始收货。请允许与各项原端直接交接相应任务材料和回执。若另需独审，请一并允许 Review WOMD launcher changes 仅作本机非敏感最终技术复核与必要修正复核。不得以本单代替任何独立签字。[C001][C006][C004]

**共同停止规则**　保留实际 PID、命令摘要、卡 UUID、解释器及实载源与库、Torch、精度、确定性、原始时刻和外层退出。任何冲突停在相应范围。正式发令后异常或不明锁号，保留原件，不自动重试或续写。不含评估真值、正式评分、训练调整、无关站点、改权限、外部发送、切源或额外噪声。未签仅作准备。[C001][C006]

## O · Wayformer WOMD 训练外的无标签顺序对照 [C007][C008]

拟由 Wayformer WOMD Codex 负责 WF-O-CL1307-a01。仅用 241 物理 GPU0 的 RTX 5090、原 unitraj_cu128 及原 P7 同构环境。等 MTR 06 验收和实际放卡，HP07 已就绪即让其先用。仅在不延误 HP07 时插入，或排在 HP07 后。GPU1 报错不排。此项不等私封。[C009][C010][C011][C006][C001]

按 APPLICATIONS r2 第 26–34 行的 P6 必需模型、action_cache、F 原账封记与同窗预测限定读取。原端 origin.produce_one 每颗全新解释器，按 06、07、08 顺序，前颗完整提交且原退出 0 后才接下一颗。/home/thsxw/WF_O_CL1306 下按种子独占新建。三颗各 5,858 窗、148,468 动作，空窗无动作无参照。末槽移回同行输入逐字节核同，按真实两臂批位置核首选、分数及 30 和 60 帧差异，不能都归于顺序。[C006][C011][C008][C012][C013][C014][C015]

请同时批准独立无标签回读一次，按 order.reread 核完整动作序、同输入、数值参照、文件集合和实尾，每颗清洁解释器。只返原准非标签汇总、身份摘要和退出。生产净量 3,218,489,304 字节，另计索引和临时件。等行速约 0.182 卡时，现场装载、收货另计。08 的历史 S0 比较峰值未查到。不批则顺序对照继续缺实件。未完成的受控父端、原 F 进程参照与同构核对须在发令前落实，不要求先出运行时凭据。[C008][C016][C007][C006][C009]

## D · DenseTNT WOMD 统一 B，分别授权 B1 与 B2 [C001][C017]

拟由 NDPNet and DenseTNT codex 原端承接，限 118 原双 4090。子集 288 片、三颗总检退出及真实放卡后执行。DD17 第 11–14、38–49 行解释器、双 UUID 与三份 last.pt 和原 SHA，DD01 原 Dense 类，B1 与 B2 取同源同构单样本、highest、两处 TF32 关、实载核对，不混域。控制端在原许可内绑定输入、独算和容差、隔离落点、配额及预记。原作业和旧账不动。[C018][C019][C020][C017][C001]

**B1**　DT-B1-CL1307-a01，按 APPLICATIONS r2 第 44–48 行限定原无标签历史、动作表及权重。site118.main_ledger 接 b12.b1。两盘独占根 /home/thsxw/dense_B1_cl1306 与 /mnt/renegade/thsxw/dense_B1_cl1306。三颗各 3,299,254 动作，每行 5,845 B，原生精度六路 60 帧、原始对数分数和首最大。整窗分盘与负载分卡独立。逐窗写后核，另准一次 stream.b1_close 独立全读收货，核每个物理键、姿态、次序、末尾和完整摘要。约 28.009 卡时，前两颗约 18.67 卡时。[C006][C017][C021][C020][C022][C023]

优先三颗同批。12:32 两盘余 48.182 和 38.501 GB，按旧规划三颗差 18.234 GB，两颗合余 1.098 GB。须按实际配额、块、索引临时量、训练共存和逐盘整窗分配重核。不能同批则先 06、07，08 等实余量足再接，不重复扣已落盘件。不删旧账，不让资源估算冒充通过。[C001][C024][C025][C026][C022]

**B2**　DT-B2-CL1307-a01，独立范围按 APPLICATIONS r2 第 50–52 行，限原 CL1148 的 100 根、每颗 36,854 条指定训练自车及其原包，原包包含训练字段。只用训练域同字节代码，禁接 B1 数据。前向经 dense_input 剥掉未来，三颗预测约 646,234,890 B，私根 /mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306。另准训练校正进程按键一次配对训练目标、核预测回读与表独算。按原朝向、资格、速度至少 0.5、九切点右归、高层同值、各层至少五条和分量中位数。仅返行政凭据，预测、训练目标、表不出域。约 0.389 卡时。[C006][C027][C028][C029][C030][C017][C022][C031]

## 现在需要负责人决定的事项 [C001]

建议条件批准 O 和 D，其中 D 的 B1、B2 可分选。仅批 B1 可先取得统一动作账，训练校准仍缺。D 全部约 28.40 卡时，双卡理想约 14.20 小时，旧转运合计代理约 15.23 小时。实际 I/O、签署和复验另计。B3 转运、B4 和 B5、私封开封、WF-T 生成表、MTR 07 和 08 及任何正式主读均不在本单。[C006][C001][C004][C005][C032]


SUPERSEDED-OK order.py 本版逐窗算法。order_origin.py 仅提供原始身份与路径常量，未替代算法。[C008][C015]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，授权范围与实际执行分别列示。

ZX00 [C001]　H91 [C002]　H92 [C003]　ZW13 [C004]　ZH02 [C005]　CC33 [C006]　ZW02 [C007]　ZX36 [C008]　ZV08 [C009]　ZV11 [C010]　ZW00 [C011]　ZX37 [C012]　ZO00 [C013]　ZO01 [C014]　ZO02 [C015]　ZX35 [C016]　ZM22 [C017]　DD17 [C018]　DD01 [C019]　OB87 [C020]　DD09 [C021]　OB90 [C022]　OB92 [C023]　ZV00 [C024]　ZV15 [C025]　ZV17 [C026]　DD05 [C027]　DD06 [C028]　DD10 [C029]　DD11 [C030]　OB91 [C031]　OB88 [C032]

```claims
C001 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1307_keyan10\OWNER_WFT_REVIEW_CL1307.txt | ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c
C005 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C006 | sha | T5\cl1306_keyan10\APPLICATIONS_CL1306_r2.md | 14bef71e2570765a37fc8279ea17eaf363b4a718ec1ccb6da63b9f18f9d2c98e
C007 | sha | T5\cl1307_keyan10\work\result3.txt | 9c2e32745a2708cf9d6ff6349b76c3d73e4b6182c90d81240a6237f8353e0007
C008 | sha | T5\cl1306_keyan10\wayformer\order.py | 6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9499_10.4.42.241\stdout.txt | c8549f3dda46a62935cde620a5761a5524996414d0bb3f22723dc132ea881d48
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9499_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C011 | sha | T5\cl1307_wf_womd_origin\origin.py | ee8c18bd9d31771118ab35bf8cd8c74acc6843c4c4adcd2f0b470179ba9df1db
C012 | sha | T5\cl1306_keyan10\wayformer\archive.py | a2b975de1e48b106cfb5c71ef8edec6de3abf50c53dad2094a53e4aa40f31c35
C013 | sha | T5\cl1306_keyan10\wayformer\ORDER_SOURCE.tsv | d70549d03c662e7483caaf730957dec5cb5897713aea9941d77d3269e19d5bce
C014 | sha | T5\cl1306_keyan10\wayformer\MODELS.tsv | 9456d69a76c44c7755af2f802ea2a7e5bd754625966face539bd0c2292c4fadd
C015 | sha | T5\cl1306_keyan10\wayformer\order_origin.py | 896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133
C016 | sha | T5\cl1306_keyan10\wayformer\site.py | f476b1d8d33f15a2a0c48527260bfe8aa689fe40bb1058c4ad3805eff204da57
C017 | sha | T5\cl1307_keyan10\dense\site118.py | d1148dc6e74a44a1062eff644ab3c0d8bfdb5a37e2267d892dce3892d4838499
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C019 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C020 | sha | T5\cl1306_keyan10\dense\b12.py | 59eb53abe962325a50030da6e7c115206bbe2c078513480cec9127c3716b08e9
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C022 | sha | T5\cl1306_keyan10\dense\stream.py | d62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666
C023 | sha | T5\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C024 | sha | T5\cl1307_keyan10\work\obs118v.txt | 8b11f8e01dd6012af5cd1abde6228b423f078c32fcdf59786a8cce29cba15528
C025 | sha | T5\cl1307_keyan10\dense\SPACE.tsv | 0efb645214c29d9a04a71038e8ca7865edf239412465469af70a1ba866c512a0
C026 | sha | T5\cl1307_keyan10\work\eta7.py | 177517bea9930dc273ae09e51668894cc72d9189a14c11cca3ca3660be3e88a3
C027 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\build_table.py | 82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2
C029 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C030 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ctrain_lib.py | 652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129
C031 | sha | T5\cl1306_keyan10\dense\train_check.py | 85ec9e535cdc4fe318f720c168015c99970d9e51f20e3c1474d474968299a2b2
C032 | sha | T5\cl1306_keyan10\dense\b3.py | bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878
```
