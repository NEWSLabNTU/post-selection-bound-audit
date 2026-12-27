# MTR nuPlan 06、07 开发评分　旧预检出处与准备续办 [C36][C69][N01]

Tier 3 - 事前属性不全会使文件变更无法及早识别。只交旧证与工程安排，不申请打开 [C03][C36][C40][N01]。
Action: none
台北 2026-12-26 15:33。原 MTR nuPlan 岗继续同一笔本机准备，原六项、目录、权限和限制均不变。未签四次读取。未给现场查询或新采样，不接触 H5，不重开任何研究件 [C36][C37][C69][C70][N01]。

## 原 07 行政证据

核收 Wayformer 岗的本机来源定位。其 113 份范围内查到预检命令与两次对账，未找到实测属性。统筹用两份预检原稿的完整摘要在包装器的本机编号索引精确定位，仅在原请求匹配后核对应记录。判定前为 6368 号，评分前为 6391 号。下列旧证补入第 4 项，保留原定位说明 [C48][C49][C52][C53][C54][C55][C57][C60][C61][C62][C64][C65][C66][C67][C68][C72]。

| 证据 | 时点和适用范围 |
|---|---|
| 07 判定前预检 | 台北 2026 年 12 月 8 日 00:06:55 至 00:07:01，241 第 6368 号原输出第 8 行。与 MTR 已绑开发集 H5 同一路径，大小 **50936357525 字节**，修改时间 **1795341705**，Unix 整秒，即台北 2026 年 11 月 22 日 18:01:45。命令取整秒，没有亚秒证据 [C03][C54][C60][C61][C62][C63][C64]。 |
| 07 评分前预检 | 第 6391 号原请求没有上述 H5 属性检查，未取该号输出。两次开发访问的 H5 内容摘要一致。具体打开时刻的大小与修改时间没有直接观测，不能把前一行复制为评分时点读数 [C48][C49][C55][C61][C65][C66][C67]。 |

给候选前置比对的来源是第 6368 号原行。按完整路径、原字节数、同精度整秒分别核，取原行作参照，未知或不符即拒绝。现场实测留到另批。原开件后整份摘要检查不动。不得宣称属性相符就证明内容未变，也不把该单时点延伸为两次开件的实测。将其证明力和仍缺的部分写入同一份交付 [C03][C36][C61][C63][C69][N01]。

## 原岗本机摘录

原岗取配置首行交解析器，实际只有左花括号，产生未完结报错。原记录保留。准原岗对同一原件按全文一次解析，取真实字段结构，保持原范围与判据。查明字段层级再取，不推测顶层有某键，不访问配置指向的任何研究文件。改动的只是本机读取配置的方式。记明原命令、诊断和改法。首个目录已由本单原岗建立，在原目录续办，原输出不动。若另有实质冲突仍停报。此处没有改动已钉源码、输入、验收期望或启动任何一次性步骤 [C69][C70][C71][C73][N01]。

SUPERSEDED-OK ssh_log.py 原索引编号格式以本次定位程序绑定的通用包装器为据。另一件 ssh_log_cl447_s15.py 另含 CL447 的目录清单，非本次定位所用。只核历史行政凭据，未运行两个包装器 [C57][C60][C61][C74][N01]。
SUPERSEDED-OK SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226.md 初稿因同名前缀提示未发，本稿保留其原摘要与输出，仅作修订出处 [C75][C76][N01]。
SUPERSEDED-OK SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r2.md 上稿未单列初稿取代关系也未发。此稿补齐两处来源说明，取代两份未发稿，核验范围及数字不变 [C77][C78][N01]。

```claims
C03 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C36 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C37 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt | 5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292
C40 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C48 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_F3_S07_OUTPUT_01.txt | 5126b09f03afed51185601b46a6f1f4ee342035dda17404a9ddceae70cb8b583
C49 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | abf339fceaea350d20176d0078689965a7134e6628802542c6b5bf84cce6ec5d
C52 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF07_EXISTING_H5_METADATA_20261226.md | b5ee7920cd32787894dfdb725b157d03b30c1123e5a6cca8db0c398dc048ebf5
C53 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WF07_EXISTING_H5_METADATA_20261226.txt | 32a8521477218caad4b9d298ced8c1b827c1ad95fcb7509cf734eeeb65259c01
C54 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\real_f3_s07_01\prelaunch_s07_241.sh | eb47c6883e7e193019dc12578ad036d4b33474d0e0c0e4274e721458a2a6f8e8
C55 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\real_score_s07_01\prelaunch_s07_241.sh | 790f4576e831edf9f6c6ebefc1b18f5c21b401401aa1b26e3b386f7ab44a63e5
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C60 | sha | T5\cl_mainline_coord_resume_20261226\takeover\locate_wf07_preflight_by_digest26.py | dccf0e50bd9f0c2bc0b95d396277e4023fdd9dad519a30a0cfb9447c8165cc8d
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\locate_wf07_preflight_26_01.txt | 36ad90a73ae94485a6e24e10d3a6688a29914ce541482e88ac9fbadbf95b7e79
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\meta.json | d3bbcd227d969b88500fcded2b6ab478a9bfd052f4d9e4760147e4ed7d1a26e7
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\stdout.txt | 7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec
C64 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\request.txt | 9b7d8c6ba71ac0c5bc4aaca8d8bc850a7caf68911f4306b4b7ece0f4fb3f2c69
C65 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6391_10.4.42.241\meta.json | 767c8f487325dad6ee790733164f162edbea647ddf8521c045cf7c4cee3e13a2
C66 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6391_10.4.42.241\request.txt | e7db4a61e8cbbbbb4a6a489f4c30fbd83c10d55c436641d31479fd9d6a367344
C67 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\wf07_meta_pc_20261226\SOURCE_WF07.md | 6b3be08d838067afd045a41e41c5130f72168841598502e0da9839f4ef386a78
C68 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\wf07_meta_pc_20261226\records\sources.tsv | a8d56605ef60b6bc0bc36777e6d23fe137ce31632bac8adb6d3508751bfa9e83
C69 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C70 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.txt | a7a893a00eaab76141179480a667303631766bbb6afa228607833974371a12e9
C71 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\source_lookup_01.txt | 98c6c4350c3a16f9ce8e8e20d4aec1a0f7dfd7c3e40de60cd3fec5ebfe03b6e7
C72 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\wf07_meta_pc_20261226\records\trace.txt | 5b8eb735cb954efd43f163af542b0d56b639faf9348f4352c68795ade4d0c274
C73 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\S03_INPUTS.json | 56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9
C74 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C75 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\devsupp01_initial_check.txt | 8487e983d1561a27d0b2660df84335eb17577d005c3300eca3610667a5ab122b
C76 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226.md | 36525a466e216a47cae007075e2e1ce809a80d2193a456f2485030b06d49bbc7
C77 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\devsupp02_initial_check.txt | e21a866206d3f574d955494f5cb1195c4b4c34383b0e4fc3aa05668e101c196b
C78 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r2.md | 927ab0c47b412bd4ec4c2d0bf6f648b5002fcf18ab5eb001b73f40cb7ea0dd1c
N01 | nocode | 本次统筹的分工、工程排期、验收边界与后续办理建议
```
