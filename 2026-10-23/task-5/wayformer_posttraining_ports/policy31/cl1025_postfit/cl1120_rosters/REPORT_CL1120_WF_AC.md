# CL1120 甲、丙交付｜开发窗逐键一致，训练录制映射缺失

Tier 1 - 误判会让名单未经核实的普查进入后续依据。保留只读输入，可在 PC 补比。[N01]
Action: read-only

按 CL635 核对纪律 v4、审查工具 v6 执行。结论为 E-2 通过，E-1 未判定，E-3 不沿用、不重跑。[C01][C03][C14][C17]

## 1　甲节训练侧与丙节 E-1

**142 指定的 11 项均存在且可读，缺失 0 项。** 三份配置、守护状态、三份运行谱系和四份 f20 控制文件在同一次 SSH 中以 nice 19 读取。逐项路径、大小、原始摘要见 records/identity_r2.txt 第 9 至 30 行。[C08][C12][C22][C23]

| 运行 | 配置绑定与按种子重建的有序成员摘要 | 训练录制数及文本摘要 | Wayformer 独有 / m0 独有 |
|---|---|---|---|
| 20261006 v1 | 两项匹配，记录第 58、62 行 | 未取得 | 未计算 / 未计算 |
| 20261007 v1 | 两项匹配，记录第 77、81 行 | 未取得 | 未计算 / 未计算 |
| 20261008 v1 | 两项匹配，记录第 96、100 行 | 未取得 | 未计算 / 未计算 |

以上行号指 records/identity_r2.txt。三份正式配置与启动记录、运行状态、谱系、冻结记录及三个 f20 输入摘要相符。按配置重算绑定摘要，依据数据顺序种子逐根洗牌，再将有序清单与对应 run_start 比较。三份谱系均到第 150 轮。三颗使用相同的 20 个根、705,832 个互异训练成员，顺序各异。[C11][C12][C31][C32][C33][C35]

成员核实后，逐行检查 f20 的四个字段。record_key 形式如 train-s02-batch-0001_sample-0-0-0。另三个字段为 root_id、artifact_sha256、h5_name。覆盖记录第 40 至 52 行核查所有成员及 11 个控制文件，未找到 recording_id 字段或 m0 格式的录制编号。[C12][C13][C14][C35]

AutoBot 的 m0 为 564 个不同录制编号。乙节交付的是编号集合和开发键，未附 Wayformer 成员到录制的对应关系。即使三颗共享成员，也不能从这些位置键独立恢复训练录制名单，或用 m0 代填。三份录制文本均未生成，录制集合相等性未直接核实，未观察到可报告的非空训练差集。[C14][C18][C19][C21][C36]

## 2　甲节开发侧与丙节 E-2

241 上只取已绑定的历史缓存 INDEX.json。核验原始摘要、逐窗身份、整数锚点和 ego，按 recording_id、anchor_us、center_id 组成竖线分隔的规范键，排序后以 LF 结行。两份文件在 PC 逐键比对。[C09][C10][C15][C24][C25][C34]

| 侧别 | 文件 | 行数 | 重复 | SHA-256 |
|---|---|---:|---:|---|
| Wayformer | wf_dev.txt | 2915 | 0 | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703 [C16] |
| AutoBot | dev_window_keys.txt | 2915 | 0 | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703 [C20] |

Wayformer 独有 0，AutoBot 独有 0。乙节导出摘要已按其通过回执的 r2 报告复核。本会话没有执行乙节。[C14][C17][C18][C19][C20][C21]

## 3　丙节 E-3 与缺件

E-1 仍未知，未绑定沿用任何普查结果。补齐所需的最小信息为一份可追溯到该 f20 的无标签映射，按 (root_id, record_key) 给出 recording_id，覆盖已核实的全部成员，共享一份即可。若来自其他模型，须另有证据证明对应键指向同一场景。仅凭根计数或位置序号不能建立这种对应。本轮没有扩大服务器路径范围。[C01][C03][C14][C36][N01]

## 第 0 步、验收计划与修复

三份来件逐一核对所给摘要及相邻回执的摘要、末行 PASS。既有报告所述两侧逐项证据缺口与派发理由相符。派发没有预断 11 项存在或足以恢复映射。CL1119 为抄送，CL1116 已有先行脚本，按用户说明未重复执行，未对跨机结果作判断。[C01][C02][C36][C37][C38][C39][N01]

计划与采集及比较脚本摘要先记入 records/pre.txt。E-1 替换一段录制后两向各差一项，E-2 删除一窗后检出缺项，E-3 的一项为假或缺失均阻止沿用。等集和双真正例通过。反例使用合成键。[C04][C05][C06][C07]

PC 首次解析因 Windows 规范化 Linux 路径时改写分隔符而停止。原始配置未动，诊断对照两种路径语义，r2 为导入的两个配置校验模块提供 POSIX 路径运算，原检查保留，使用同一份 2829 输出。原始诊断展示中中文理由有转码损失，判定读取 SSH 原始字节。[C10][C11][C26][C27][C28][C42]

r2 显示管道在三份完整摘要核实后截断了逐根示例，最后一行在第 3 根。另存的 coverage.py 直接读原始回执，独立遍历 20 根全部成员，核对根归属、文件名、制品摘要和计数，完整输出至 END。[C12][C13][C14]

## 前提文件与操作范围

- 第 1、3 项前提为 142 的原始回执、训练入口与冻结生成逻辑、身份和覆盖记录，以及乙节 r2 和 m0。第 2 项前提为 241 原始回执、索引原绑定、两份开发键和比较记录。没有打开训练数组、真实标签、留出、确认或封存数据。[C08][C09][C12][C14][C15][C17][C18][C22][C23][C24][C25][N01]
- 142 回执 2829，台北时间 22:05:29 至 22:05:36，request 第 1 至 31 行、stdout 第 1 至 27 行。241 回执 7366，22:05:19 至 22:05:20，request 第 1 至 21 行、stdout 第 1 至 6 行。日期均为 2026-12-13，远端退出码均为 0。命令原文的 PC 副本按 LF 还原后核摘要。[C22][C23][C24][C25][C29][C40][C41]
- 生成顺序为两端各一次采集，PC 上 inputs.py dev 与 raw，compare.py dev，身份解析及修复，coverage.py。比较过程无远端调用。工具及前提底单见 records/audit.txt。背景包括旧版训练入口对照、既有报告、技能说明和派发去重所查目录及会话标题。[C10][C11][C13][C29][N01]
- 附 Codex 自扫原文，覆盖本会话至第 286 行。工具调用按字面路径初分，动态路径与导入依赖按上述前提和 claims 补足。两端 del data 释放内存变量，其他危险词出自扫描表达式。后续为本地摘要、报告和回执操作。无代理、无服务器文件写入或信号操作。[C08][C09][C29][C30][N01]

```claims
C01 | sha | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.md | b4692d7d7fe0002292f0bb9ae9c5ce32bf091e61db524294faee8a2c7defa97c
C02 | sha | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\CLAIMS_DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.txt | f878a2fb810d77a13bcea556ad7b29016b4105a5b953a389e4898433b328a613
C03 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\PLAN.md | 03b2e62ca7cf09e649f9b33a6c5b180ff14e03b8f7efee837757dc1323bead48
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\pre.txt | e9671d348e2999ab8717befc88fa16dc6b54a6dc987af4c374c9707e20b2d04e
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\compare.py | c1bbb6969b7bfe324bc218956edb7fbd2312636acad8b1aa90bc0a83a4327bd0
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\controls.txt | 72db2ace9cde6f8d2c1130eeae13f3c5f1b7ded5d3c497195eb0d3c5c70974bf
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\read142.sh | f181fc9af6645e41a9249e927af555e84fb4509b9ee11ecda07c9f01ad49ca40
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\read241.sh | 029ff35a92012848d283af9ef32a2e5bb9d369e8303e70f6aba43a745abef34c
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\inputs.py | 4dd4380f15ad23ceb16ca1529d38edcd1805198769d04cffbead9117d4a9b61d
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\identity_r2.py | c39a95241c7730d7d1103727d10a3e0c2583aba96d56e50aa7b414ac459d4b72
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\identity_r2.txt | d3a028c0888de8a4fb8871474ca3b11a1dfea629b155d5fe729f8298e92406c0
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\coverage.py | ff9443a3714ca625c3eba0b91e637974ecc182d7ea27a5addb2bfe5a9cc14471
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\coverage.txt | 3371f1a232ba0097cbb6a12b64dd7900bb183e3dd91552ea305bbcc4f4388ca8
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\dev.txt | a180b0e83df98f0f8df0416a93d49397e0e5edbd6ada2ec39151cf94a4080f1e
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\wf_dev.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\e2.txt | 783026ddfc022b35dc58dd936116f1904b635441eb578ceafa8438965de2d007
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\REPORT_CL1120_B_r2.md | 92c1c4f04737ed28085a676a1381a27799d9cd167870e4af09c5315c1e8cb17d
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\CLAIMS_REPORT_CL1120_B_r2.txt | 7130dd399e9c0aa192e09ef131a616da07e13bfefb81f5a11db8bb2a81d756cb
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\dev_window_keys.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C21 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\m0_recordings.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
C22 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2829_10.2.15.142\meta.json | 22ef1ea9973f53348e61f2b933ca1755b42787bd80029c96d1b97fcfabfcefd0
C23 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2829_10.2.15.142\stdout.txt | d3839be28817d409607676ec7f30e20423fad90cbfc02198a690edda6d5e340e
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7366_10.4.42.241\meta.json | 58c59ae249553cefcdb86b2c57efc4a835265e7966ca85ed5de713035029c9f4
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7366_10.4.42.241\stdout.txt | 716946bab65ac5c56b2df4db5583fac30faad29ad726f8e655cbb19c6b1e5eac
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\identity.txt | 8a0dae3c72faaaafbc33562d692a1ffbe0389218caf5244c1afadea07549fbf4
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\diagnostic.txt | 50fcd9998a5805b4bbdfb526663b0a068519fff9b953a122f8890a925ece5a8a
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\parser.diff | c9f0643d4ecd25bedad27b58b3e67a2030ed654b42f88501db6c54ad093c87fa
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\audit.txt | 36dacbe69fd5846b560583c05fa64c8a83812fe392ada8c0801db79aa13eb8d9
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\audit.py | 706dfe477b54fd91936e544f2c01878b5cb7683271c859ea90a15ced7e7b59c2
C31 | sha | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
C32 | sha | T5\cl471_wayformer_training\entry\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C33 | sha | T5\cl471_wayformer_training\entry\entry_determinism.py | 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\check_cl1025_blindfit.py | 8c72d74c3981d688eee6393fd0f610c02d31dc825c8e5e8802f86ce59000974f
C35 | sha | T5\cl471_wayformer_training\remote\make_frozen.py | 21fdbbdbab00ff488af3431a6319abeacdc091ab71f2e039bf3aa3a16b96dd3b
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | e52ed778cd87bd7e4f13a90a315f9a5b20f220ae440c567c38a69a05efe58707
C37 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C38 | sha | T5\cl1119_gate_wf_nuplan_cl1025_sections_3_4_5\GATE_CL1119_WF_NUPLAN_CL1025_SECTIONS_3_4_5.md | 0b4127bdc18b843cfa6219abad97e3d27fbb581c8c8cea1352558234335f50ba
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\READ_CL1116_STEP1_243.sh | be6e2d2248e958a6e9e32745ba66b297ab86cdc9cc5d754cda94823fb4a5b587
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C41 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\repair.txt | 23a65339c1e78ee1a31aa486dfde2a58eab196151826b7211d9850ee460c6f58
N01 | nocode | 执行范围、判断边界、缺少的证据和本轮交付操作说明
```
