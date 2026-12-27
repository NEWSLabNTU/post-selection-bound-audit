# CL1157｜DenseTNT 三颗派生件到站验收

Tier 1 - 动作和窗口错配会破坏后续读取。已完成无标签验收，交回后停在此处。[C01][C07][C08][N01]
Action: none
Kind: disclosure

**241 上三颗 A-1 至 A-5 全部通过。** 12 月 14 日台北时间 01:53:31 至 02:03:45，三个子进程与 SSH 均以零退出。三颗各 5858 窗、3299254 行、每行 2933 字节、净长 9676711982 字节。原始总回执为 #7614，逐颗输出已按服务器所报 SHA-256 原字节拆回本目录 records。[C07][C08][C09][C10][C11][C12][C28]

|种子|A-1 字节与摘要|A-2 行布局|A-3 键与窗口|A-4 有限及首最大|A-5 来源|整颗约秒|其中首次全流散列约秒|峰值 RSS，KiB|
|---|---|---|---|---|---|---:|---:|---:|
|20261006|通过|通过|通过|通过|通过|243|49|106780 [C09][C34][C35]|
|20261007|通过|通过|通过|通过|通过|263|139|110472 [C10][C36][C37]|
|20261008|通过|通过|通过|通过|通过|108|81|107800 [C11][C38][C39]|

**机时口径。** 三颗脚本墙钟合计约 614 秒，精确值见 records/readback.txt 及 C34 至 C40。[C12][C40] 每颗单独重读共用历史表，先顺读主件核全流摘要，再逐窗读回重建键，07 含内存反例。首遍散列已计入各颗用时，峰值取各自 Linux 进程 ru_maxrss。三颗等长但用时差异大，原因未测。正式几何、标签解码、拟合和重抽均未计时，不能由此推出正式总耗时。[C03][C07][C12][C13][C15][C40][N01]

## 1 核过哪些内容

- A-1、A-2。主件的实测长度和全流 SHA-256 分别与到货标志及随附清单相同，完整摘要在 #7614 第 22、47、78 行及文末 C41 至 C43。各颗另核清单、窗口索引、源回执及源端复核件的长度和散列。定宽解码到流尾，无缺行或尾随字节。[C07][C09][C10][C11][C13][C14][C19][C25][C27][C41][C42][C43]
- A-3。按窗口 ID 将原动作表与 k31_a.jsonl 双向接齐，槽位与外部候选原序一致。逐行由全局序号重建动作、消耗对象和进出对象。逐窗核起点、行数、物理键散列和切片散列，无缺重。每颗 S0、D、R、O 分别为 5858、148468、2996460、148468 行。[C07][C09][C10][C11][C13][C14][C20][C27]
- A-4。六模态前三十帧坐标和六个原生对数分数逐行有限，原序首个最大值下标均等于 top_index。随附原勘误 ERRATUM_CL1152_R9_DENSE_SCORES.md 及相邻 PASS，取代 R9 第 17 行对 DenseTNT 的分数和要求。既不核六分数之和，也不核指数之和，未做归一化。[C05][C06][C07][C14][C19]
- A-5。三颗的种子、权重和源库 SHA-256 按 CL1084 独立绑定，与随附清单及源回执逐颗一致。这里只核来源身份及接收字节，没有重新打开源 SQLite 或权重，也不独立证明源端后半轨迹。[C07][C13][C14][C18][C21][C22][C27][N01]

**反例原文。** #7614 第 57 至 61 行依次为改清单一位、少末行、交换两行、改单行赢家、拿 06 清单身份验 07。预期和实报分别同为 A1 manifest、A2 size、A3 ordinal、A4 first maximum、A5 seed。241 只改内存副本或传入长度，PC 另用实际截行的合成文件。PC 三颗各 225 行与合成 SQLite 对照，额外单改非有限值、权重或源库也被拒绝。[C07][C10][C13][C14][C16][C17][C18]

## 2 第零步、计划和前提文件

派发相邻回执末行 PASS，登记摘要与实件和来件相符。未发现相反证据。前四次探测未见标志，只查标志后即退。首次查到标志为 #7605 的 01:48:54，随后 #7608 只核随附材料及其格式。#7614 写前查 /home 余量，CPU nice 19，数值库单线程。现场脚本和逐颗记录只写在 /home/thsxw/womd_recv_v1/reader_check/cl1157_run01 下。未读标签、原评估分片或真值，未占卡、删件或写访问登记。[C01][C02][C07][C08][C15][C23][C24][C25][C26][C27][C29][C31][N01]

**运行前绑定。** PC 计划及测试见 C16 至 C18。实物计划 PLAN_CL1157_r3.md 和相邻 PASS 见 C03、C04。主脚本 arrival.py、arrival_core.py、check_241.sh 的路径及完整 SHA-256 见 C13 至 C15，现场 Python 文件在运行前后均核过，SSH 请求与脚本摘要相符。实物首次通过，未改程序或判据。计划首稿因缺少派发已写的原包装器沿用标注被退回，工具只输出终端文字，转存 records/PLAN_CL1157_gate_01.txt。第二稿补标注，版本说明句又缺证据标签，第三稿补齐。各稿及退回记录均保留。[C01][C03][C04][C07][C08][C13][C14][C15][C16][C17][C18][C29][C32][C33]

本版取代报告首稿。文档检查对七个小数报引用覆盖不足，正文改用约整秒，精确读数按原始行引用，原稿和拒绝回执保留。结果及记录未变。[C12][C34][C35][C36][C37][C38][C39][C40][C44][N01]

**审计范围。** records/access.jsonl 为本轮 Codex 命令和写件底单，逐项标前提、背景或工具。scan.py 的原始输出 records/scope.txt 列出本次七条 SSH 的路径、时点、行范围和摘要，破坏性命令词扫描无命中。到货五次探测支撑时序，随附件探测支撑 A-1、A-3、A-5，验收命令支撑全部五项。无应交而缺的输入。扫描覆盖至三颗回执拆回核对，之后仅本机扫描、摘要、报告及文档检查，未做操作系统调用跟踪。[C23][C24][C25][C26][C27][C28][C29][C30][C31][N01]

```claims
C01 | sha | T5\cl1157_dispatch_reader_arrival_check_densetnt_241\DISPATCH_CL1157_READER_ARRIVAL_CHECK_DENSETNT_241.md | dae6c7f226a76db4fc221948e51744414733bfc5cf5b81b89578f600859fdfe7
C02 | sha | T5\cl1157_dispatch_reader_arrival_check_densetnt_241\CLAIMS_DISPATCH_CL1157_READER_ARRIVAL_CHECK_DENSETNT_241.txt | 1b41d3d5d575d0df9ad09422728978ef56caac611c725c4d38c7cff4691a55d0
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\PLAN_CL1157_r3.md | a2f3d1ef4a3749b0c37f80639012f7ee9042c0d3d82c473e51a7c85e8ae8c4cd
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\CLAIMS_PLAN_CL1157_r3.txt | 1df5e4ea921b53c0e4ca5930af4bab2bf0dafe9187a77662f88f4f1e0cc629dc
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\ERRATUM_CL1152_R9_DENSE_SCORES.md | 7abf6f9cf7c07a1e4d7131c5962858ffa4da28ac191f391ef80aa593ee987fb7
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\CLAIMS_ERRATUM_CL1152_R9_DENSE_SCORES.txt | 130e27751aec168718d30679f5b6f335c4197edcabbcbfc391b5775d4a77edf7
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt | 25624665d5b45b81595944128273307e5c281b9af7d44e13f325087526e40cac
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\meta.json | ec00ffa2dbfb0e9de29842f576c731fba8070fdf38b95aed922896fe37f0ac61
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261006.txt | f55569818206337536a8349b823411c1306a59eda44f6fb14b9d33400d62d40f
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261007.txt | 61706133339a642b345b18473c11cc2ce4a44a95176da06cf7c626da85ed6270
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261008.txt | a7cca9dd6f460844c4f8c3496bc263393600adbc7d9d4a45bef1c36bba9a5bd1
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 9d4e99a7ac76bc50ee0c8627e663e159a6aedcbe090118c7b07e1c9fa44ba0e0
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\arrival.py | 29fe66db0a89cf44a31d2bb3bb7087e0efab7409f0c65906c02d5550ba76d79c
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\arrival_core.py | a61d930f9d0c9e8624a037a6211c03de446c53e147e7ee8232a5eaa2c132b80a
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\check_241.sh | ffa45c4bdc161ee0144708ee42cdd363e8106a85950e43b94036f5e8c33b91f5
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\PLAN_PC.txt | c2cf0110b3f7700d4dbd40d9cca4f89b569fe8a9e544d663a6e88fe44bd1cfef
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\check_pc.py | 5c9eee3f173df83333cf5e548a0a439bf2f3d28502f026fbe1c92093c031b93c
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\PC_01.txt | cd9c9c4797990ca3d6112fefd46b33f5ed4e0a113bbad7782d47336fe66b26b4
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 85f2ce4b6506fb4ceb78855a5014801a86c49e2208c06b6519e45f30853387ac
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\poll_landed.sh | 455e391970ce2cf6869b27f281a06a4a59c9b64af1bfff00203c51f27f939e34
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\wait_pc.py | 1f8962f93c3acfdd9578a3d5334447e63c8d22d0c1ff3354f5acc8285b2702f9
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7605_10.4.42.241\stdout.txt | ef5a0da6e0e067e05279651989ab60192e1e10d9d8f1a7f6111b440464cc4086
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\inspect_layout.sh | dd9df074efe48c468bffceabd29400debe53ad539e74e1e22a9eae1eb14283ba
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7608_10.4.42.241\stdout.txt | f3438c1e06f4cbcdca3b8ef01cbc9eb3be4b6b862aae5345664b753e59498567
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\split_log.py | b26404b14ef96a3cef4a538d394ef243a77240cf78c8a8c6c6bb1be22df210da
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\access.jsonl | 07eda5784a7bfd87ad6e27f05d24d58c5ab6c64b6af9602ca38fd507bba0111c
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\scan.py | 78de1d6c3694a87ee688427932091a643f2d3a56f80f2dfee8f3f293f2606d8b
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\scope.txt | f9a144babc9e2d945a43c093bcbd06dbeac59d7abbacf5d387e1db9a7754e689
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\PLAN_CL1157_gate_01.txt | a3720ebbd379068985bc23f794d174fa42af87d8b323ea628fa9f0b3eaac0eb4
C33 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\CLAIMS_PLAN_CL1157_r2.txt | d2fa3073f085e46be46b3d592cecde4a8696009cada2c73e1b8465863197cf55
C34 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 2 | contains "49.17"
C35 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 4 | contains "243.1466 peak_KiB 106780"
C36 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 6 | contains "138.8784"
C37 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 8 | contains "262.922 peak_KiB 110472"
C38 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 10 | contains "81.0441"
C39 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 12 | contains "108.1564 peak_KiB 107800"
C40 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\readback.txt | 13 | contains "614.2250"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt | 22 | contains "0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt | 47 | contains "35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt | 78 | contains "64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9"
C44 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\CLAIMS_REPORT_CL1157.txt | 2db0f5f2ffb050c5578bfb800887de3985453d96a9c61fe1f52080971c76214b
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
