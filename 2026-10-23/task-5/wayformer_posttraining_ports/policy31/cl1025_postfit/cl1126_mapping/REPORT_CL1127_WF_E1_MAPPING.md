# CL1126 补充 01 交付｜Wayformer 训练录制与 m0 一致，开发侧普查按摘要沿用

Tier 1 - 错认成员来源会使开发侧复用依据失效。映射与差集可由已存回执和本机输入复核。[N01]
Action: read-only

**E-1 通过。** Wayformer 训练录制 564 个，AutoBot m0 录制 564 个，Wayformer 独有 0，m0 独有 0。**E-3 成立**，结合已接受的 E-2，按历史摘要绑定两项开发侧产物，未重跑普查。[C11][C14][C15][C17][C20][C32]

**证据边界**　Wayformer 的成员和场景来自自身构建记录。场景到录制的转换使用 AutoBot P1 索引，与 m0 共享录制来源。结论依赖 CL447 构建时同批逐键和记录对核对，不能作为两套独立录制标注相互验证的证据。[C03][C09][C10][C11][C16][C18][C30][C31]

## 1　映射和成员同源核查

三颗正式运行 20261006、20261007、20261008 共享 f20 成员，顺序各异。CL1120 身份记录第 58、62、77、81、96、100 行分别验证配置和有序清单摘要。因此交付一份共享映射与名单。[C19][C21][C22][C23]

| 项目 | 实测 | 原始依据 |
|---|---|---|
| M-2a | 20/20 根的 f20 文件清单摘要与 CL447 通过回执相同 | 旧表及本次结果第 12 至 31 行 [C05][C11] |
| M-2b | 20/20 份 provenance 实际字节摘要与同一根同一份回执相同 | 结果第 127 至 146 行 [C10][C11][C26] |
| M-2c | 20/20 根逐键核对，逐根两向差集均为 0 | 结果第 183 至 202 行及逐根表 [C11][C12] |
| M-1 | 705,832 个不同成员，重复 0，缺失 0，多出 0，每个成员一个录制编号 | 结果第 181 至 203 行 [C08][C11] |
| M-3 | 705,832 行均为两栏，第一栏为 JSON 数组 [root_id, record_key]，第二栏为 recording_id。无表头，制表符分隔，LF 结行 | [C08][C09][C11][C13] |

逐根表 records/proof_s1.tsv 保留 CL447 通过回执来源摘要、原始 H5 摘要和 f20 的 LZF 摘要。原始摘要缺失的六根以短横线表示。这两列作历史记录，未互比，未打开或计算任何 H5。每根清单与 provenance 都追溯到同一份回执。[C01][C05][C10][C12]

20 份记录都有 group_name、scenario_id、center_objects_id、slot_object_ids、n_valid_slots，均无 recording_id。以根名和 group_name 标识成员，取其 scenario_id。按补充件保留的场景分支，核对 P1 索引压缩字节摘要后，将其中的场景和录制两列用于转换。69,149 个不同场景全部解析到单一录制，缺失和歧义均为 0。直接录制字段贡献 0 行，经场景转换 705,832 行。[C03][C09][C11][C18][C26]

核回 CL447 的 20 份 R5，键、顺序、训练序键集均相符，场景和中心对象的记录对差异各为 0。核查见 records/pre_s1.txt 第 48 至 105 行中各 R5 行。此处引用原构建证据，没有重做数组检查。[C10][C30][C31]

## 2　交付与沿用范围

| 文件 | 内容 | SHA-256 |
|---|---|---|
| mapping_s1.tsv | 705,832 行，74,993,867 字节 | 4bf95d2a7eecaf56aacb831c5e51aab45ac8c2aeca6ac762fe63cb3162d27f09 [C13] |
| wf_recordings_s1.txt | 排序去重后 564 行 | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98 [C14] |
| records/proof_s1.tsv | 20 根的摘要、成员计数与双向差集 | ee224c6d7a9001a4574249584c26cefde527378a719654420062f4e8a6e57a48 [C12] |
| E3_dev_reuse_s1.json | 开发侧沿用清单及证据依赖 | 9fbf86f006e13ef8a49c659f1819af28c93bda310232e5594b0d416ad5ed8521 [C15] |

E-1 在 PC 逐项比较，见结果第 209 行。E-2 沿用 CL1120 的开发窗核对，两侧各 2,915 个不同键、双向差集均为 0。按 CL999E 开发正对照原记录第 28 至 30 行绑定 SAFE_HIT_KEYS.json 与 SAFE_WINDOW_AND_DAY_STATES.json.gz 的开发产物摘要，完整值见 E3 清单。未重新打开这两份服务器产物。结论限开发侧，未涉及留出普查、7b 放行或跨机前向授权。[C11][C15][C17][C20][C32][C33][C37][C38][C39][C40][C41]

## 3　第 0 步、验收计划与操作

CL635 发布，核对纪律 v4，工具 v6。补充件和原派发 r2 的相邻回执均 PASS，摘要与来件一致。上一轮停报及证据表匹配。统筹在原始和重打包摘要差异已知后正式改写 M-2，本轮按改写后的三项执行，未见与补充件理由矛盾的证据。[C01][C02][C03][C04][C05][C10]

PLAN_CL1127_S1.md 和两脚本摘要在第一次 243 读取前记录。正例通过，反例覆盖少一个成员、多一个成员、清单及记录摘要各翻转一位、多一栏、换一段录制、E-3 缺一项。结果见预检第 32 至 43 行。未修改检查脚本或重试采集。本机检索时一次通配路径未被 rg 展开，改用 PowerShell 读取同一派发的指定章节。[C06][C07][C08][C09][C10][C27]

243 单次 SSH 7376，PC 回执时间为台北 2026-12-13 22:36:16 至 22:36:28，退出码 0。主机自身 UTC 读钟见结果第 39 行，与 PC 时钟有偏差。先查 GPU 编号，后以 nice 19 单进程 CPU 只读。未使用 GPU 计算，未在服务器写文件或发信号，未连接 142 或 118，未执行 CL1116 第 2 步，未触及留出、确认清单或真值。[C09][C11][C24][C25][C26][C27][N01]

- 20 个实际路径为 /mnt/disk1/thsxw/cl447_wayformer_h5/h5/ 下逐根表第一列目录内的 provenance.jsonl。0001 取 full-a2，0011 取 full-a3，其余取 full。全路径逐项列于结果第 40 至 59 行。[C11][C12]
- 条件读取 /mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz，路径与摘要见结果第 120 行。[C11][C18]

## 4　前提文件与复核路径

第 1 项依据现有 CL1120 本机 2829 输出、既有逐根表和 CL447 通过回执。逐根表指明本地文件或归档成员，归档用 runtime/ 前缀。verify_s1.py pre 核回这 20 份回执，read243_s1.sh 生成两栏投影，verify_s1.py 7376 从 PC 原始输出重建和比对。第 2 项另据 m0、E-2、CL999E 开发正对照及派发条款。缺失输入为记录中的直接录制字段，已走获准的场景分支。没有缺失的根文件。[C03][C05][C08][C09][C10][C11][C16][C17][C20][C22][C23][C32][C33][C34][C35][C36]

第 3 项工具为本线 SSH 包装器和 Codex 自扫。7376 请求第 1 至 118 行、输出第 1 至 87 行，stderr 为空。原始扫描覆盖本会话第 522 至 637 行，危险词出自扫描表达式。动态依赖由以上段落、脚本和逐根表补足。扫后只做本机报告、摘要及回执复核。背景为历史停报、构建写出格式和先前授权记录。未派代理。[C24][C25][C26][C27][C28][C29][N01]

```claims
C01 | sha | T5\cl1127_supp_cl1126_m2_revised\SUPP01_CL1126_M2_REVISED.md | dbd36fdd7f956af46d38299f9c2844c2bb7077fb977aa5d389facaee3dcf4155
C02 | sha | T5\cl1127_supp_cl1126_m2_revised\CLAIMS_SUPP01_CL1126_M2_REVISED.txt | d116ff0a8ec3e02a00a00b017fb961d41e8eff7cbac3ee4395f3d5cfb06706af
C03 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.md | 1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1126_E1_STEP0_STOP_r2.md | cca5dd29852ec65cc2291aa3a726fa54e7458ad79bf48b1c57be64f4f89197ff
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\root_evidence.tsv | accf148002a73f5b25777d88549b68401a2951cd73f1faa58841e57aa3b13c9b
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\PLAN_CL1127_S1.md | 4ded456cc6db22776a133d39bc21bd1289c72ba0d499197a9372a37f54c0db21
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\plan_s1_sha.txt | 3bd0fcb1690797335395fb8091db21f555094d8f572d4797b47a3027753c4427
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\verify_s1.py | 452907aab6050194dce81ff63c47f0cb729b3c36ad74e7cf3232be01c0137824
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\read243_s1.sh | cf636edea4f1b2a1ab4f8ffc189d6cb9e12aaa4dc3affba79c4e4f27fb644a8d
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\pre_s1.txt | 57a529b90ce9f52c7a9a960051cbf48ea0c117d00da7a423f2b16f7888cea338
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | 1a26c688b90112a7805ca2e068d16fa0048d49c381c2298307f80c7c0c4f7795
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\proof_s1.tsv | ee224c6d7a9001a4574249584c26cefde527378a719654420062f4e8a6e57a48
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\mapping_s1.tsv | 4bf95d2a7eecaf56aacb831c5e51aab45ac8c2aeca6ac762fe63cb3162d27f09
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\wf_recordings_s1.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\E3_dev_reuse_s1.json | 9fbf86f006e13ef8a49c659f1819af28c93bda310232e5594b0d416ad5ed8521
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\REPORT_CL1120_B_r2.md | 92c1c4f04737ed28085a676a1381a27799d9cd167870e4af09c5315c1e8cb17d
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\m0_recordings.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 7181dc3370e8e72cda1049a51be66959f7fcd37c92a65623d09d614f7a6e7461
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md | 9eacb55777c42f92d7b3e2ae2208a3394f757e33d2708cb5b97013fd2673dc91
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\e2.txt | 783026ddfc022b35dc58dd936116f1904b635441eb578ceafa8438965de2d007
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\identity_r2.txt | d3a028c0888de8a4fb8871474ca3b11a1dfea629b155d5fe729f8298e92406c0
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\inputs.py | 4dd4380f15ad23ceb16ca1529d38edcd1805198769d04cffbead9117d4a9b61d
C23 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2829_10.2.15.142\stdout.txt | d3839be28817d409607676ec7f30e20423fad90cbfc02198a690edda6d5e340e
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7376_10.4.42.243\meta.json | ea1cbb0966ea2f97d5601e9badabab37bd8a53b05fbf93598bf461ffbb82dd55
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7376_10.4.42.243\request.txt | ae2bd6c4d101f3b36f3bcd1b7544f8243c80a0b5a03ee850158d9aa2d12d94d7
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7376_10.4.42.243\stdout.txt | 6f2132c2655b4d0fe97c8fc132fbcb553ce24395bf90137755977e3d8be8d880
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\scan_s1.txt | 1dcd05161e242ce579f0cf61c3317f48c50f9ffe20a4f035042a877e6e32db7e
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\scan_s1.py | 03fbab22b2ce5edd8a8b2cb058b4954ede464a1d0e836bedecd453b34047d96d
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C30 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C31 | sha | T5\cl447_wayformer_train_h5_build\code\wf_xcheck_v3.py | c87a8a5c2442ee118e88bd0dfab3174c86135e4fb829eb12172037638816af68
C32 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C33 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\step0_r2.py | 2af9dd78bda60e642f3840d489088e65e49eecd8a5ad31f09adaa891019c6433
C35 | sha | T5\cl447_wayformer_train_h5_build\raw\watch_v3g_v7\state_20261123T085751.b64 | 222a9bd2b92f3f2ce780292de1578f9f8efd5b4b0b4bf75c49e534e9407ae6e7
C36 | sha | T5\cl447_wayformer_train_h5_build\records\watch_v8\fetch_0020_20261123T085751.txt | 6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351
C37 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\dev_window_keys.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\wf_dev.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C39 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 28 | contains "SAFE_HIT_KEYS.json: control sha256 2ddc69f5963d7e6cf9aecf7245b39e1218326d06f32bd0e29c48ad3d6371f652"
C40 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 29 | contains "SAFE_WINDOW_AND_DAY_STATES.json.gz: control sha256 fbac1787a3d0266a92e20fa5a348668a1d2d275ed12ee6ea98efcf0681414578"
C41 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 30 | contains "POSITIVE CONTROL VERDICT: PASS"
N01 | nocode | 执行与阅读边界、工程说明和判定范围
```
