# CL1157｜DenseTNT 到站验收计划

Tier 1 - 动作错配会使后续读取失效。仅核已到站的三颗无标签派生件，性质失败就停，保留原件和现场记录。[C01][N01]
Action: none
Kind: disclosure

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，按派发继续用原件 [C01][C11]

本版取代前两稿，补上述工具标注及本行证据标签，检查及预期不变。[C01][C08][C09][C10][C11][N01]

第零步先核派发摘要及相邻 PASS，未发现与派发理由相冲的原始证据。已等到 LANDED_CL1156.json，格式按到货标志和随附清单，数值及顺序按 R9 与分数勘误。PC 先行合成计划和记录另存。[C01][C02][C03][C04][C05][C06][C07][N01]

以下各行共用本目录 arrival.py、arrival_core.py 及 check_241.sh，完整路径和 SHA-256 分别见 C08、C09、C10。使用原包装器，在 241 CPU 逐颗串行核实物，独立进程，nice 19，数值库单线程。计时从脚本入口至核完该颗，含整流散列、共用表重读和该进程内反例，峰值为单进程 ru_maxrss。仅写 reader_check 下的新目录。[C01][C08][C09][C10][C11][N01]

|性质|须通过的实物及期望|只改一项的反例及期望|
|---|---|---|
|A-1|三颗主件逐份实测字节数及 SHA-256 同时等于到货标志和随附清单。另核随附件。[C01][C04][C05][C08][C09][C10]|改清单一位十六进制摘要，拒绝。[C01][C09]|
|A-2|每颗 3299254 行，每行 2933 字节。依序小端序号、单字节赢家、六模态各三十帧双坐标及六分数。[C01][C02][C08][C09][C10]|去末行，长度拒绝。PC 实截合成件，现场只缩短传给同一检查的长度。[C06][C07][C09]|
|A-3|每颗 5858 窗，按 ID 对齐共用表，原序号逐行逆推物理键，核起点、行数、逐窗键和切片散列，双向无缺重。[C01][C02][C05][C08][C09][C10][C12][C13]|对调两行，序号拒绝。[C01][C09]|
|A-4|所有坐标和分数有限，原生首最大下标与 top_index 相等。分数及其指数均不求和。[C01][C03][C08][C09][C10]|单改一行赢家，拒绝。[C01][C09]|
|A-5|每颗种子、权重、源库和回执摘要对上独立绑定。仅核元数据，不打开源库或权重。[C01][C08][C09][C10][C14][C15]|将 06 清单身份用于 07，种子拒绝。[C01][C09]|

反例只用副本或内存参数，在 07 正例通过后执行一组。原始输出按颗保留并在本机原 SSH 日志留全份。此处无读取真值、评分或出正式实验读数的授权。[C01][C08][C09][C10][N01]

```claims
C01 | sha | T5\cl1157_dispatch_reader_arrival_check_densetnt_241\DISPATCH_CL1157_READER_ARRIVAL_CHECK_DENSETNT_241.md | dae6c7f226a76db4fc221948e51744414733bfc5cf5b81b89578f600859fdfe7
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\ERRATUM_CL1152_R9_DENSE_SCORES.md | 7abf6f9cf7c07a1e4d7131c5962858ffa4da28ac191f391ef80aa593ee987fb7
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7605_10.4.42.241\stdout.txt | ef5a0da6e0e067e05279651989ab60192e1e10d9d8f1a7f6111b440464cc4086
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7608_10.4.42.241\stdout.txt | f3438c1e06f4cbcdca3b8ef01cbc9eb3be4b6b862aae5345664b753e59498567
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\PLAN_PC.txt | c2cf0110b3f7700d4dbd40d9cca4f89b569fe8a9e544d663a6e88fe44bd1cfef
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\PC_01.txt | cd9c9c4797990ca3d6112fefd46b33f5ed4e0a113bbad7782d47336fe66b26b4
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\arrival.py | 29fe66db0a89cf44a31d2bb3bb7087e0efab7409f0c65906c02d5550ba76d79c
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\arrival_core.py | a61d930f9d0c9e8624a037a6211c03de446c53e147e7ee8232a5eaa2c132b80a
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\check_241.sh | ffa45c4bdc161ee0144708ee42cdd363e8106a85950e43b94036f5e8c33b91f5
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 85f2ce4b6506fb4ceb78855a5014801a86c49e2208c06b6519e45f30853387ac
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
