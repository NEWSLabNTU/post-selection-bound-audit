# P06　29L 开发 06 部署依据与独立取证差集验收计划 [C6800][C6801]
Tier 1 - 将两次读到的相同文件当成签发依据会错误放行。只作本机核对，缺独立出处留待统筹核实 [C6851][C6852][C6858][C6859]。
Action: none
台北 2026-12-29 12:15。按第 07 版 research-core、research-analysis、核对纪律 v4。仅本岗开发 06 的本机普通程序、行政原证及人工样例，工作根 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l。不取实物，不查共用试验日志，不访问站点，不调用旧程序，不部署、不评分、不取标签、不转发。绑定的文证程序按自身设计读入本次明列的原件 [C13][C27][C1800][C4038][C6800][C6850]。

## 0　第零步与首跑前固定 [C6800][C6801][C6802][C6803]
派发相邻回执末行、填时后正文、指定两件摘要均已核符。统筹只接首支候选，与本岗旧原件相符，未见具体矛盾。只核共用和第 1 项共 16 个摘要，原核不复跑。29K 限定资料、首支原回执和原口已用范围均不延展 [C6854][C6855][C6856][C6857][C6858][C5042][C5180][C5181][C5190][C5210][C5211][C5212][C5213][C5214][C5215][C6804][C6805]。
冻结本目录 P06_DEPLOY_DELTA_29L.sh a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660 [C6813] 与 read_delta29l.py f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f [C6814]。本目录 accept_next29l.py SHA-256 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815] 只在计划先经文证通过、计划填时后摘要及旁证摘要固定后执行一次，逐例打印观察与预期到 records/accept_next29l.txt。首尾比对脚本、候选及计划。单列旧件凭据关联与新增的 58 个手例，不拿合成输出作实际部署证 [C1800][C6850][C6852][C6875][C6876][C6877][C6878]。

## 1　验收计划 [C6800][C6815][C1800]
R1　accept_next29l.py SHA-256 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815]。原 D03 表第 1696 至 1720 行、06 入口模板、旧部署核对与独立参考按原 15 名匹配。控制根按原登记、父锚与私有模式，包外沿原四件实址且不把旧测摘要写作签发锁。人工完整树必须一次取得 19 个不同文件，单缺任一文件或控制根只许 HOLD。另核原包装器限制和首句，原软件和通道均不运行 [C5040][C5043][C5045][C3206][C4063][C4607][C5060][C5313][C4430][C5510][C5517][C5809][C3895][C6860][C6861][C6862][C6863][C6864][C6865][C6866][C6867][C6879]。
R2　accept_next29l.py SHA-256 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815]。人工相同主机、控制根和 15 个包内版本可取观察帧。分别只变主机、锚、权限、用户、设备、别名、链接、长度、包内一字节、句柄或路径身份、关闭状态，应拒且关闭全部已持句柄。防止错把替换的文件当作原位置 [C6851][C6863][C6864][C6868][C6869][C6870][C6871][C6875]。
R3　accept_next29l.py SHA-256 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815]。四件包外均只取观察值。人工旧值相同仅判 CONTINUITY_ONLY，单变一件包外字节仍给观察帧，收件时因变化拒绝。创建身份另给且相符可核对，未给只记 IDENTITY_PENDING，单变一个身份数拒收。独列旧安装锁、变化对照和无签发的安装观察 [C5182][C6852][C6859][C6867][C6872][C6873][C6874][C6878][C6888][C6889]。
R4　accept_next29l.py SHA-256 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815]。完整、原步、单行规范帧和零退出只到 STATIC_OBSERVATION_ONLY。逐例仅改一处末行、错误流、退出、布尔冒整数、步骤、颗号、主机、控制路径、身份、权限字段、成员、实址、长度或摘要，须拒。独核、装载、真实角色不得由程序自签 [C6852][C6858][C6872][C6873][C6874][C6885][C6886][C6887]。

## 2　前提、保留和扫描 [C1800][C6850]
第 0 节据本单及第零步，第 1 节据原范围、原交件、旧行政凭据与新版文本。双卷临发、四步独批、实际测量及加载另核。完整底单、本会话扫描、两处摘录辅助工具的首次原始信息、原因和差异随交接。计划不执行现场命令 [C4460][C4461][C4506][C5715][C4617][C4618][C4622][C6853][C6880][C6881][C6882][C6883][C6884]。

SUPERSEDED-OK P06_REFERENCE_29H.json 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4063][C6800]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4622][C6800]。
SUPERSEDED-OK P06_P09_ORIGIN_29K.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5042][C6800]。
SUPERSEDED-OK HANDOFF_P06_29K.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5180][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29K.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5181][C6800]。
SUPERSEDED-OK P06_BASE_29K.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5182][C6800]。
SUPERSEDED-OK P06_BASE_ONLY_29L.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5190][C6800]。
SUPERSEDED-OK meta.json 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5210][C6800]。
SUPERSEDED-OK stdout.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5211][C6800]。
SUPERSEDED-OK stderr.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5212][C6800]。
SUPERSEDED-OK request.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5213][C6800]。
SUPERSEDED-OK recv_base_29l.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5214][C6800]。
SUPERSEDED-OK recv_base_29l.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5215][C6800]。
SUPERSEDED-OK ssh_log.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C3895][C6800]。
SUPERSEDED-OK 01_s06_f3.in 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C3206][C6800]。
SUPERSEDED-OK runtime06.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4607][C6800]。
SUPERSEDED-OK HANDOFF_P06_OUTER_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4617][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_OUTER_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4618][C6800]。
SUPERSEDED-OK check_outer.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5809][C6800]。
SUPERSEDED-OK d03_scoring_r3.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5040][C6800]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5043][C6800]。
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5045][C6800]。
SUPERSEDED-OK P06_PATHS_MANIFEST_29I.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5060][C6800]。
SUPERSEDED-OK receive_c.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5313][C6800]。
SUPERSEDED-OK HANDOFF_P06_COMPONENTS_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4460][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4461][C6800]。
SUPERSEDED-OK HANDOFF_P06_CREATE_AND_MEASURE_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4506][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5715][C6800]。
SUPERSEDED-OK check_make.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5510][C6800]。
SUPERSEDED-OK check_measure.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5517][C6800]。
SUPERSEDED-OK P06_DIRS_29I.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4430][C6800]。

```claims
C6800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C6801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_NEXT_29L.txt | 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9
C6802 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_next29l.py | 4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52
C6803 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 79a15b5f4129de8c7fab3623e63642af712f24284f83271ccb85553458e86af2
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5042 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C5180 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36
C5181 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_HANDOFF_P06_29K.txt | 6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4
C5182 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C5190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b
C5210 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\meta.json | f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3
C5211 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stdout.txt | 2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374
C5212 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5213 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\request.txt | 89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c
C5214 | sha | T5\cl_mainline_coord_resume_20261226\takeover\recv_base_29l.py | 711d5597c2cd590c5380ed3ed273fcc35c6065122d3aae38950661101ca80c5d
C5215 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | f12cb4375412acf34b0a593905b72d9e241319eac7f3a39956ebda8dcb9d097e
C6804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384
C6805 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_HANDOFF_P06_BASE_29L.txt | d2ec1c4190dfa1713c38c29a5dd2aaa9bc5e86a64ed2f3a80c47c8771bbb6bb0
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C5809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241
C5040 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C5045 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C5060 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50
C5313 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a
C4460 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_COMPONENTS_29I.md | a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135
C4461 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt | 591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6
C4506 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409
C5715 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt | 8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f
C5510 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd
C5517 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | e509b65e70b5e27bdc83a2410ac8a4c8ab75b1f3ad9c01ede011ec26972e2150
C4430 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C6813 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660
C6814 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f
C6815 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05
C6850 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 4 | contains "限各自前单所引普通源码"
C6851 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "若没有历史部署证"
C6852 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "不能用自己的待验输出当预期"
C6853 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "四笔审批分列"
C6854 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 3 | contains "C6801 last observed RESULT: PASS"
C6855 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 4 | contains "draft sha256 after fill"
C6856 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 44 | contains "RESULT: PASS"
C6857 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | 25 | contains "INSTALL_CANDIDATE_ONLY"
C6858 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | 75 | contains "Narrow install only, no approval"
C6859 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 22 | contains "安装树内记录不能单独证明来源"
C6860 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 2 | contains "PC_REFERENCE_ONLY_NOT_ISSUED"
C6861 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 18 | contains "INNER ="
C6862 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C6863 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 9 | contains "45501673"
C6864 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 87 | contains "0o700"
C6865 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 51 | contains "ALL_LISTED_MATCH"
C6866 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 40 | contains "CREATED"
C6867 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 38 | contains "no independent pin"
C6868 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 94 | contains "def snapshot(fs)"
C6869 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 132 | contains "private"
C6870 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 160 | contains "inner_digest"
C6871 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 166 | contains "DEPLOYMENT_OBSERVATION_ONLY"
C6872 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 13 | contains "def receive("
C6873 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 53 | contains "IDENTITY_PENDING"
C6874 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 54 | contains "CONTINUITY_ONLY"
C6875 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 352 | contains "class Tree"
C6876 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 480 | contains "new synthetic cases"
C6877 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 260 | contains "BEGIN 15 REGISTERED SOFTWARE JOINS"
C6878 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 308 | contains "PROVENANCE only 3 historical byte locks"
C6879 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 88 | contains "d03_scoring_r3.sh"
C6880 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 8 | contains "首步的采集器不得当其他三步使用"
C6881 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 27 | contains "01_s06_f3"
C6882 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 28 | contains "02_s06_score"
C6883 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 29 | contains "03_s07_f3"
C6884 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 30 | contains "04_s07_score"
C6885 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 25 | contains "deployment_sha256"
C6886 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 26 | contains "不得把 A 或 B 回传改名充作独立签认"
C6887 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 32 | contains "SIBLING_ONLY"
C6888 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 157 | contains "continuity checks only"
C6889 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 18 | contains "未把本次观测当作此前独立锁定值"
```
