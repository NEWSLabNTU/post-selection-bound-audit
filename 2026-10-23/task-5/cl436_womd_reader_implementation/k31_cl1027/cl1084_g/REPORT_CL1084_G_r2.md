# CL1084 戊段交付｜DenseTNT 主读取输入与两线数据库适配
Tier 1 - PC 格式校验与合成评分。把这些结果当作正式接入会损失一次读取，故只交候选和准备顺序。[C01][C02][N01]
Action: none
Kind: disclosure

**结论。** 133 取回的三颗 S0 共 17574 行通过格式、有限性和首个最大值下标核对。两线 SQL 适配及 DenseTNT 合成算例通过本段验收。真实 D、R、O 行、三颗真实读数、正式联合和 K6 全规模演练仍无本段实测证据。现在可并行收齐无标签件与审修订稿。正式读取仍需单独放行。[C01][C02][C11][C12][C14][C15][C16][N01]

## 0 来源与预先登记

CL1084 摘要与相邻回执已核。[原问题](STEP0_CL1084_SOURCE.md) 指出第 34 行错把本机目录名当作 118 前向来源。CL1087 的相邻回执末行通过，收到的摘要与记录一致。以其第 1–4 项及负责人选项 1 为准。三颗压缩包及解压流逐颗与 133 取回记录相符，未把这些行作为独立复测或算例评分输入。[C01][C02][C03][C08][C11]

[验收计划](ACCEPTANCE_CL1084_r2.md) 的 SHA-256 为 d615978a391543ddc82b033df727bec27838e91af692c59f21a1b9e145c641ab。[首轮前记录](records/pre_run.txt)、[修订前记录](records/pre_r2.txt) 和 [文档核对前记录](records/pre_docs.txt) 的所有绑定已在封包时重算一致。脚本在本目录以 python -B -X utf8 运行。E-2 独立进程无评分入口，E-1、3–6 为合成进程，后者仅设内存计数器。[C04][C05][C07][C08][C09][C10][C18][C22][C29]

## 1 证据及边界

|项|检查和结论|
|---|---|
|E-1、4|从实际生产脚本解析建表语句并调用原动作生成器造库。NDPNet、DenseTNT 各测 2848 行，含 31×32 和无候选窗。反向名册及非连续 cache 序号仍能对齐。字符串排序、短坐标块、第 60 帧非有限、并列取次项、错检查点和读前读内改回 14 均被检出。另从真实无标签名单重算 S0、D、R、O 各 5858、148468、2996460、148468，合计 3299254。此数是应有动作数。[C06][C07][C10][C12][C13]|
|E-2|[原始输出](records/S0_RAW.txt) 中 20261006、07、08 各 5858 行通过。对点名压缩流按原列恢复内存表，共用解码器逐行核完整六路六十帧及六个分数。未打开 133 整库，未算任何真实读数。[C02][C06][C08][C11]|
|E-3|[合成输出](records/PC_R2_RAW.txt) 覆盖 DenseTNT 首颗 21 窗、两视图、门、折、次序、逐动作六路 ADE、原生赢家、弃权、U32 及供体。六项安慰剂各核点和 20000 次的分子和、支持数、分母和、支持数，另两项基础比值各核点和 2000 次。供体项分子支持 20、分母支持 21。注入逐帧列被拒。未做信息重构试验。[C07][C09][C10][C12]|
|E-5、6|正常时进入一次、合成回调 21 次。注入拟合模块导入失败时，模拟占位和合成回调均未发生 [C12]。缺表和全零表都保留 W4、W2、安慰剂，W3 空且 pending，两次逐窗、门、安慰剂和重抽身份一致。有效训练表的真实来源尚待提供。[C07][C10][C12][C14]|
|E-7–9|[输入清单](INPUTS_E7_DENSE.md)、[规格修订候选](CANDIDATE_READER_AMENDMENT_K31_r2.md)、[正对照方案](CONTROL_E9_r2.md) 各核 13、7、6 行，分别删除任一行均被检出。文档检查只核覆盖和引用，条文待审，演练待批。[C14][C15][C16][C17][C41]|

**候选和检查器 SHA-256。** 检查器 r2 固定并调用首版测试主体。主程序仍只允许合成配置。PC 用合同 D5 的本地网格及场景均值接口调用 dev35 数值核，在本机 Python 解释器上对原 analysis_core 延迟解释类型标注。未认证生产依赖、运行环境或与正式网格实现的逐位等价性。[C06][C07][C09][C10][C30][N01]

- [candidate/ledger.py](candidate/ledger.py) `5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4` [C06]
- [candidate/reader_r2.py](candidate/reader_r2.py) `1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd` [C07]
- [candidate/check_s0.py](candidate/check_s0.py) `d0a63544a194bbb6ed3180a50b8d59103163435fd94cc2ed7b4266dbb01f75be` [C08]
- [candidate/check_pc_r2.py](candidate/check_pc_r2.py) `e71ea93069708cebea6fc35102eeba6dec8bac35666250d248caa8fc4e83c1bb` [C09]
- [candidate/check_pc.py](candidate/check_pc.py) `6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1` [C10]
- [candidate/input_basis.py](candidate/input_basis.py) `beb53010c2eba79581f63e9c6bf5c945793fc71fd6799386322584ab3ffb6731` [C42]
- [candidate/check_docs_r2.py](candidate/check_docs_r2.py) `8ae086c059ca4b0eb32fbd060ab9b2e2e19bbdfd638a92cb3a4481317e5c1745` [C41]

**CL1061 §4 回答。** 生成器第 15–27 行分折交替符号。逐一剔除外折，低速训练侧每次正组多一或两窗，高速均为对半。analysis_core.py 第 50–61 行按拟合侧速度层调用 cl244_core.py 第 22–25 行的逐时逐坐标中位数，低速落在正组一侧而高速在两组之间，故该构造的恢复率（详见方案页和 CL1061 §4）不宜成为正式阈值。[C13][C16][C35][C36][C37][C38]

## 2 距 DenseTNT 20261006 正式读取还有什么

以下是排程估计，按工作量给出人时，现场耗时另列。第 1、2 步可并行，随后依次推进。未核实时不承诺完成日。[N01]

|次序|责任方与交付|耗时和依据|
|---|---|---|
|1|统筹和预测线一次收三份 receipt.json、整库散列、签收记录、历史包和动作表。由来源管理方确认旧 241 定位表、场景不迁移、机器容量及新授权路径。[C14]|整理现成件估半至一人日，依据三套回执和一套共享名单。若须重建来源、重新核整库或等签收，缺现场带宽、权限与排期，暂无时长。[N01]|
|2|统筹读完底本，核 R1 七条、适用输出及 E8。读取线和特征生产方明确历史、CV、K31 上下文、折及原输入第二轮。训练方单列 W3 处置。[C14][C15][C30][C31]|审阅和接口确认估一人日，依据七条与清单。训练表生产耗时未知，缺同种训练 SDC 输入，不应为 W3 推迟可独立的主量。[N01]|
|3|确定真值原机与传输方案后，预测线源端核全表，读取线验收无标签传输件并生成 K31 特征。逐颗核绑定，不搬真值。[C14]|估一至两人日接通传输及特征构建。三颗紧凑数值和序号净负载共 29030135946 字节 [C13]，传输秒数约为 29030 除以有效 MB/s，另计全库扫描、压缩、分片和校验。未实测。[C13][N01]|
|4|读取线完成正式配置、访问前预检、生产分片读法和剩余 T1 模块。重点包括原输入第二轮、适用策略与控制、item 12 后投影、三颗联合、独立重算、正式控制器及披露边界。[C07][C14][C15]|初估三至六人日，按数据接入、剩余计分与联合、控制和核对三组工作估计。若旧实现不能复用需重估。PC 快照不能直接外推整库峰值。[N01]|
|5|统筹和负责人先定 K6 参数，执行方在获准机器通过拟正式入口做全规模正对照、打断与故障注入，回交时间、内存、门和独立复算，按模型验收。[C16][C30]|准备估一至两人日。机时未知，缺正式 K31 流读与嵌套拟合吞吐、试验次数和可用内存。旧 AutoBot 首颗约 168 分钟，槽数和读法不同，不能直接作排期。[C32][N01]|
|6|读取线汇齐冻结字节、WALK、EVIDENCE、预算与放行单，统筹把关，负责人安排访问次序并签发。执行方现场复核后才可开首颗。[C14][C15][C16]|材料汇总估半至一人日，依据单模型三颗同批绑定。签审和现场窗口未知。本轮不启动。[N01]|

## 3 修复、局限与前提

- 来源更正见第 0 节。查找第一颗账本时发现 first_seed_ledger/records 这个推测路径不存在，改由已知生产脚本和 CL1076 引用定位。未据此判定真实回执缺失。[C03][C14][C19][N01]
- 计划第一稿第 14 行表头标记被拒，r2 改表头并在第 24 行补生成器引用。修订候选第一稿第 6、11–15 行补句级标签及幅度值来源。方案首稿被替代检查指出旧脚本有新版，r2 补两者实际调用关系和新版摘要。文档检查脚本仅第 5 行改两个文件名。原件及回执保留，未变判据。[C04][C15][C16][C25][C26][C27][C28][C29]
- 首轮通过后发现 K7 需要实际 S 主视图动作键，不能由 S 收益反推。已另存 r2，仅加门后选择键和弃权，原测试原样复跑，旧字段逐项不变。两套 21 窗中 S 均全弃权，非空键正确性仍须在全规模正对照核。E-2 代码未变且未重读。[C07][C09][C12][C16][C21][C22][C23][C24][C30]
- 两版保留 items18.py 第 215 行全空切片警告。R² 和留出 R² 仅一窗有值，前 2000 抽中 725 抽没抽到它，两个小格只出支持数。门及安慰剂分母另核。未屏蔽警告或调整判据。[C12][C18][C21][C33][C34]
- [前提表](records/premises.tsv) 和 [扫描输出](records/package_scan.txt) 包含第 0 步与本次续办两份底单共 17＋77 项，远端或破坏性命令关键字零命中。截点后仅本机导出、扫描、摘要与报告核验，未跟踪库内部隐式文件读取。未使用代理、服务器、GPU、真实未来或访问日志。未改已签文件。[C18][C19][C39][C40][N01]
- [封包清单](PACKAGE_SHA256SUMS.txt) 共 81 件，含旧原件和合成库。清单自身、扫描输出、本报告和回执在清单之外。未复审旧规格 v0.3 全文、未走生产全链、未签署修订。[C18][C20][N01]

- 本报告首稿因四处数值标注被拒。第 21、24、34、44 行改写及补引，结论和检查均未改变。首稿和回执保留。[C12][C13][C16][C43]

SUPERSEDED-OK check_pc.py r2 用固定 SHA 调用原测试主体，两者都属执行依据。[C09][C10]

```claims
C01 | sha | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 56ab986a1227e624f52c5e782cad490e7a636d2a96b13bf16a1998c6913da30d
C02 | sha | T5\cl1087_supp_cl1084_s0_rows_source_correction\SUPP_CL1087_CL1084_S0_ROWS_SOURCE_CORRECTION.md | 73c53b9902aca8e20a361f31d10570d68d9e13e0762262b57e56ac0576d803cd
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\STEP0_CL1084_SOURCE.md | f25feaa177ae88a2e9773ad1061f09918d997fc75b7644538dc51565cfeb8b43
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\ACCEPTANCE_CL1084_r2.md | d615978a391543ddc82b033df727bec27838e91af692c59f21a1b9e145c641ab
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\pre_run.txt | 5f356d7364b7223aaf8fad3ac28e72c4cd31a8755bd0b9b85338521e4c267d0f
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_s0.py | d0a63544a194bbb6ed3180a50b8d59103163435fd94cc2ed7b4266dbb01f75be
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc_r2.py | e71ea93069708cebea6fc35102eeba6dec8bac35666250d248caa8fc4e83c1bb
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc.py | 6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\S0_RAW.txt | 7c6b74b7b303d5808ea4307e55e2d1af965b7016421c0baac774b3fd0d058e58
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\PC_R2_RAW.txt | c5486c28d9d5ebba957a379a1520405ef04dd73354a0e5c03e1586bb5c559260
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 85f2ce4b6506fb4ceb78855a5014801a86c49e2208c06b6519e45f30853387ac
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CANDIDATE_READER_AMENDMENT_K31_r2.md | 31044b773d41c0195765802e5b9b39fcf3b517f753d654223e69e0ff0ea15096
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\DOCS_RAW.txt | 6b50d068b5c6ec93ded3af674f68fb5619af848e3332150412bc5ecca9521857
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\package_scan.txt | de0c6327192938b5901920516cec11155352e2f5c9c147ff67f9cc28795be318
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\premises.tsv | 228e75209c6a232e99867712d7c81027d1c1364ff5beac7f1f89fe17f8717b9b
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\PACKAGE_SHA256SUMS.txt | 7b3a4acb80cf31e028f38347b72ba889936683ebe8e92a1471ff2c72a41177cd
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\PC_RAW.txt | 881ca325d6cf9edc62b99782d8553d926119f6d14ce6d1a474537e78858c6e3d
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\pre_r2.txt | 0ac85174c204c084c7cac0251f970680241be36cd3689b3e5aad8b9d4155925a
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\reader.diff | e74b23940e8f6115f85770be5d35cca07f9fb637ba1fe6d55f95be31e6544eea
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\reason_r2.txt | cd2829d258fef35dc8369b3e3455776c4ec63000f96dac910176c4838a4fced4
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CLAIMS_ACCEPTANCE_CL1084.txt | bc733ca6e2c65c6d85e2326586ad4cc5c6c26abf0cda2db1f21b9ced147e742d
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CLAIMS_CANDIDATE_READER_AMENDMENT_K31.txt | c6397bf03546cdd8069b53388cb479abb30e40bdd3e984f800643269c596685c
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\CONTROL_E9_gate_first.txt | 7e2d22c69aba1fe784b04681a2fce91b9ce3e4ac16c9bf7ac752820a780e144e
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\check_docs.diff | 1f46c9e6bc523221bc216799f63fce43f4f77d7aad087d5101da9fae1e1c98d8
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\pre_docs.txt | b7d1ffb4a6473f2af9b525f11c9f563adcc9d9423df92ff79d5067eb76059e92
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C32 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C33 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C34 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C35 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\GATE_CL1061_CL1056_READER_POSITIVE_CONTROL_PC.md | 7869eacb123dc4954c9da97afaaef418b5448e1be9365cc9ef2a9ee47f64c65f
C36 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C37 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\generate.py | 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\scope87.jsonl | 991321b81c696267c91b599c5a8c425dd6dec8aaaadb54aacc34a3b0b81dd692
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\package.py | 1de61c176065faeba2ca775f85280f61a983b005002a6770a1949838ae5f3c27
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_docs_r2.py | 8ae086c059ca4b0eb32fbd060ab9b2e2e19bbdfd638a92cb3a4481317e5c1745
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\input_basis.py | beb53010c2eba79581f63e9c6bf5c945793fc71fd6799386322584ab3ffb6731
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CLAIMS_REPORT_CL1084_G.txt | 354f79e7102dc7bddea4b68175ac927a9b4a9e5069afc209eba62224ed9de0c2
N01 | nocode | 本轮边界、处置建议与未执行事项
```
