# CL1244 | MTR WOMD 两套预测的全量只读比较 [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1244_mtr_womd_formal_single_compare\connect44.py

科研（9） · 2026-12-15 02:22 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 范围和验收 [N01]

依据负责人本轮指令，撤销 CL1240 第一步，不再抽样。现有两种摆放在每颗 5,858 窗、3,150,786 个动作内一一配对。目标是度量两种已存输出的差异，不形成任何收益或评分。只读已有预测，禁止前向、拟合、改账和占用 GPU [C01][C02][C03][C08][C09][C38][N01]。

已核。两机 25 个输入清单或回执摘要吻合，六套分片各有 5,858 个路径。06 证书实际来源按 MERGE.json 划分，零基前 718 窗为 241，其后为 133；08 证书前 3,645 窗为 139，其后为 133。07 两侧为 139。按真实来源分开，跨机不归因于摆放 [C01][C02][C03][C04][C05][C13][C14][C21][C22][C23][C34][C35]。

核验属性。每对先核分片字节与各自清单、窗号及序号、检查点、动作三元键、按槽顺序、原始输入及逐动作张量摘要。分片不可读或文件摘要不符即停报；不对齐的动作写单独清单，不配补。对齐时各自完整 64 路概率取首个最大，逐帧求二维欧氏距离，保留前 30 帧最大和均值，另记首选变化、六编号有序变化和集合变化。按种子、来源、L、动作和替换是否在首批分组，组内每动作等权，线性分位 50、90、95、99 及最大值。空组不填零 [C06][C17][C18][N01]。

部署。只在各自新建的专用目录存程序和诊断文件，不写原树。241 用 3 个 CPU 工作者，139 用 5 个；同机两颗串行。依赖基于现场清点，已有清单对独立回执，运行环境指纹是本轮现场记录。落地后和启用前逐项复核；分片按独立清单逐次先核后用。两端由服务器 tmux 执行，低优先级。若盘位或校验异常保留现场，不自动重跑。PC 通过 connect44.py 调用两台各自的启动、进度、回读脚本。终态核退出码与原始表摘要 [C07][C10][C11][C12][C15][C16][C17][C18][C19][C20][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][C36][C37][N01]。

```access
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
WRITE | pc | T5\cl1244_mtr_womd_formal_single_compare\*
READ | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal
READ | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate
READ | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal
READ | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate
READ | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal
READ | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate
WRITE | 241 | /home/thsxw/cl1244_mtr_pair_v1
READ | 241 | /home/thsxw/cl1244_mtr_pair_v1
WRITE | 139 | /home/thsxw/cl1244_mtr_pair_v1
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_CERTIFICATE_DIGESTS_20261213.tsv | 4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\cert08_m3\RUN_IDENTITY.json | 96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C07 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C08 | sha | T5\cl1242_mtr_womd08_step1_binding\REPORT_CL1242_CL1239_NOTE_CL1240_HOLD_r2.md | ba55fd804612256664c37f420feed6a402dc86381ed3ac9d83c504c44a138f32
C09 | sha | T5\cl1243_mtr_womd_scoring_artifact_audit\REPORT_CL1243_MTR_WOMD_FITS_AND_W2.md | 57711d20c3ff74b8988b1f0e00f24d3459767b44e45cb903e2d11024e6f859fb
C10 | sha | T5\cl1244_mtr_womd_formal_single_compare\bind44.py | 1b11674c0ac22d4de1dcd777d0b3e278fbc395059c0255a9f2c454eeec33a51f
C11 | exec | T5\cl1244_mtr_womd_formal_single_compare\connect44.py | 6da76b8e02232fed71b27e5f4d2f72d4552a3626684751742948418c5959c5a6
C12 | sha | T5\cl1244_mtr_womd_formal_single_compare\site44.py | 736699fb2dbc8ebb1b583c7d2bab16f2bd6c533ae95352772602e64b03c78c43
C13 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_241.out | 2dd57ad5d1753c39662d2e8909824d637b38e641bf29aacbff8eaebfa5d53856
C14 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_139.out | be4909ab00108b95029802884ef42e786776b636642bc954a2e81b6ffed2ba63
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_241.out | 055d4356ebc0cc0fe09ef65c5102a66fe8144668c9a24ad219b0c9e18ca7d2a3
C16 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_139.out | 2f2812053ee338aa7d05b12f4b721574af0aef4e57aba46d970510c18226de97
C17 | exec | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C18 | exec | T5\cl1244_mtr_womd_formal_single_compare\summary44.py | 02f4e2cb865b06ab957019072d0dd7b27ac917cd0ce525707039dbc49d9ee63e
C19 | exec | T5\cl1244_mtr_womd_formal_single_compare\run44.sh | aea9413943961e94fefdf58a8922de172e91652c320ebca408c40b897dbc40b5
C20 | sha | T5\cl1244_mtr_womd_formal_single_compare\build44.py | 6c2688c475ad276ba475fcde0b09116e1a19133723b95a2eeb20b5846d9fb4c7
C21 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots06.json | 3d213705448a1abd7d9132504d3fe4953988b2f5b15a8bf7a6952296846ed983
C22 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots07.json | da0775179b0d173ce31f1ae820de14fd31787cd120d9cfb681673d8ed583cda9
C23 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots08.json | dd3b16885e0aa0f41f8dd531eca63ca33f4d8868189307f63236ba2a10b1c6dc
C24 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_241.txt | 411e126c8e3dd4c56d574942b8978dae7e2ecdb20ddb639d6518aea98ce6afb2
C25 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_139.txt | 45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02
C26 | exec | T5\cl1244_mtr_womd_formal_single_compare\stage_241.sh | 75d74296f1a17fb49dec61fe9265794c9cf9b0495241263defbadb910e57a9cc
C27 | exec | T5\cl1244_mtr_womd_formal_single_compare\stage_139.sh | e701bfe62da4b65d94ea4de45496e395dc1be906ecc7173989d8106fd6180ebc
C28 | exec | T5\cl1244_mtr_womd_formal_single_compare\status_241.sh | 7caca922b8bc8c4be9d0a518ea26bef4764adcfac549141b22aa17075248ccb8
C29 | exec | T5\cl1244_mtr_womd_formal_single_compare\status_139.sh | 7caca922b8bc8c4be9d0a518ea26bef4764adcfac549141b22aa17075248ccb8
C30 | exec | T5\cl1244_mtr_womd_formal_single_compare\read_241.sh | 017f16ee240a5364c398ac8ed2ee9cfb34c9121842de81aa7ef16fad6655f6f3
C31 | exec | T5\cl1244_mtr_womd_formal_single_compare\read_139.sh | a44a1755796188bbc469b2cd431b832a2507a581ae275e5f4987de190e027f74
C32 | sha | T5\cl1244_mtr_womd_formal_single_compare\check_241.sh | d6ffcba153fdb6743c1c153e0a1d0e22f0f99f6090b80854eb6a10d99827e7ee
C33 | sha | T5\cl1244_mtr_womd_formal_single_compare\check_139.sh | d26b66842f4e65525e706af479af052817312d3a2a46801cc83eb09c59e62e05
C34 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_241.json | 6342ec03f712a9d542efaaf81b4bcb75ff9858257e65230265ec161120153526
C35 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_139.json | d8d3f93b191bb6baf70ad3275ce7f17285dd93c22967aabbd1e1a6f25071d406
C36 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_241.json | 208e5b3263fe1013dd4aa652bb0951a2b1bdae6e9aaaead8ab6394451a4ead89
C37 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_139.json | 2465e495a101c3f3365418ce63f9ab9e9dd1d51bfa6d8639a1f4ce111174beb6
C38 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
