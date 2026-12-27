# CL1126 r2 第 0 步停报（第 2 版）｜原始 H5 与 f20 重打包件的摘要不能直接相等

Tier 1 - 直接互换两种摘要会误判训练成员的来源。可在修订 M-2 后从本机证据继续。[N01]
Action: read-only

执行范围为 Wayformer 线。CL635 发布，核对纪律 v4，审查工具 v6。派发 r2 摘要和相邻 PASS 回执一致，派发中的 sha 声明逐项重核相符。依据派发第 2 节、核对纪律 A9 和 C 第 0 步，停在远端读取之前。[C01][C02][C03][C07]

## 1　M-2 的直接比对

按 CL447 终报的通过批次和尝试号取原始回执，对齐 CL1120 已保存的 f20 冻结根。20 份回执摘要均匹配其完整清单，状态均 PASS，根名一一对应。结果见 records/step0_r2.txt 第 97 至 104 行，逐根全长摘要见 records/root_evidence.tsv。[C06][C07][C08][C09][C10]

| CL447 原始 H5 摘要与 f20 的比对 | 根数 | 批号 |
|---|---:|---|
| 相同 | 0 | 无 |
| 两边都有但不同 | 14 | 0001、0004、0006、0007、0009、0010、0011、0012、0014、0015、0016、0017、0018、0020 |
| 通过回执缺原始 H5 摘要 | 6 | 0002、0003、0005、0008、0013、0019 |

0001 对应通过的第 2 次构建。原始与 LZF 摘要分别以 a60b7cca 和 71385a5b 开头，全长值在 records/root_evidence.tsv 第 2 行的第 5、6 列。[C08][C30][C31]

原因可由生产程序定位。repack_daemon.sh 第 11 至 15 行复制文件清单，重打包 H5 为 LZF，并逐元素检查。make_frozen.py 第 13、30 至 47 行从 LZF 目录计算 artifact_sha256，另存验收依据。CL447 终报第 168 行已说明部分回执缺原始 H5 摘要。两边对应不同物理文件，直接摘要不同不能推断成员不同。六份缺项也不能据此推断 243 文件不存在。[C09][C13][C14]

## 2　可用证据与待定事项

**建议修订 M-2，保留按根追溯和换摘要必败的要求。** 20 根的 file_list.pkl 摘要逐根相同，20 份通过回执均有 provenance.jsonl 摘要。冻结根还绑定了验收依据的路径及摘要，未读取这些路径的正文。启动前检查程序核对重打包验证记录、源清单标记和冻结目标，训练入口复核冻结文件与清单。程序说明核对逻辑，不能代替本次未取的验收正文。[C07][C08][C13][C14][C15][C16]

对录制归属，建议以已核实的 f20 及成员为训练侧依据，逐根核同一通过回执里的文件清单摘要与 f20 相符、243 实际 provenance 字节与回执摘要相符，再按完整成员键检验覆盖与唯一性。保留原始 H5 和 LZF 两列及各自来源，分别与自己的绑定核验。该方案未获采用，本轮没有替换判据或访问额外路径。[C01][C08][C17][N01]

**本轮远端调用 0 次**。243 记录文件的在场性、字段、样例和录制编号均未查。未读 P1 索引、训练数组、真值、留出或确认数据，未访问 142，未重算 H5，未执行 CL1116 第 2 步。没有生成映射或录制名单，行数、重复数、映射摘要及 E-1 两向差集均无读数。已接受的 E-2 保留，E-3 仍不沿用、不重跑。[C01][C24][C28][C29][N01]

## 3　验收计划、工程修复与前提记录

- 先存 PLAN.md、step0.py 摘要。三组本机合成正反例覆盖删成员、改单个摘要位和多一栏。合成检查通过的范围限于比较逻辑。M-1 和 M-3 没有实际映射可验。[C04][C05][C07][C26]
- 首次离线解析未识别清单的 CRLF 行尾。诊断记录为 24 行 CRLF，修订在原字节验摘要之后规范化行尾，使用同一批输入，检查范围和预期不变。首次输出、诊断、修复说明和差异均保留。最初查看 0002 时 evidence/runtime 下该候选路径不存在，按终报清单定位到 code/versions/runtime 的正式回执。[C06][C07][C10][C20][C21][C22][C23][C27]
- 第 1 项前提为 CL447 终报、清单和 20 份通过回执，来自 code/versions/runtime、最终轮询包和 0020 补取包。逐条来源及包内路径见 TSV，轮询与补取的包内路径在 relative_path 前加 runtime/。f20 由 CL1120 本机解码器从既有 SSH 2829 的 stdout 第 1 至 27 行恢复，原始请求不再发送。第 2 项另据重打包、冻结、预检和训练入口源码，以及既有开发对照与覆盖记录。[C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C28][C29]
- 自扫原文 records/scan.txt 取自当前 Codex 会话第 339 至 477 行。扫描只匹配工具请求，脚本中的危险词列表是扫描表达式。动态路径依赖以上述逐根表和本节为准。背景为构建与训练的历史说明，工具为诊断、扫描、摘要和提交门。扫后为本地报告、摘要与回执操作，未派子代理。[C24][C25][N01]

首稿回执保留。第 2 版修改标题和原第 18 行的摘要标注，补上表格行证据、本说明及 C30 至 C32。数据、判据和停点未变。[C32][N01]

```claims
C01 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.md | 1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74
C02 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\CLAIMS_DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.txt | 590f775562a46d8f3464852f644a4a72a0b262a9e423bed6dc72168517b7ea6e
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\PLAN.md | b35afa089ffc6439ab7c64ca95bc9e14ff0c60cc91126b4f3291cf9a7fa26605
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\pre.txt | 6285f6e0c4dfd6d3571b73f6548f0a2e955a75b2f5cf240655ef551fd02929cc
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\step0_r2.py | 2af9dd78bda60e642f3840d489088e65e49eecd8a5ad31f09adaa891019c6433
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0_r2.txt | f007916da39436d3c31e1118c305a32e3e921418a466150353836c44f774f0be
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\root_evidence.tsv | accf148002a73f5b25777d88549b68401a2951cd73f1faa58841e57aa3b13c9b
C09 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C10 | sha | T5\cl447_wayformer_train_h5_build\records\cl556\receipt_inventory_v2_final.txt | 3f5ef75ea149438e61587b3ae5af869a92aa325869042fafde667bc52de30b11
C11 | sha | T5\cl447_wayformer_train_h5_build\raw\watch_v3g_v7\state_20261123T085751.b64 | 222a9bd2b92f3f2ce780292de1578f9f8efd5b4b0b4bf75c49e534e9407ae6e7
C12 | sha | T5\cl447_wayformer_train_h5_build\records\watch_v8\fetch_0020_20261123T085751.txt | 6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351
C13 | sha | T5\cl471_wayformer_training\remote\make_frozen.py | 21fdbbdbab00ff488af3431a6319abeacdc091ab71f2e039bf3aa3a16b96dd3b
C14 | sha | T5\cl471_wayformer_training\remote\repack_daemon.sh | b8ed3159e9a48b4e55ac453aaa002d677361b5803ed015592287dfb157f6fb2a
C15 | sha | T5\cl471_wayformer_training\remote\launch_preconditions_v1.py | bc5105365f8ade8e05abdd55576a9b4d905faf7dea6f4d1eb502789193e0d901
C16 | sha | T5\cl471_wayformer_training\entry\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md | 9eacb55777c42f92d7b3e2ae2208a3394f757e33d2708cb5b97013fd2673dc91
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\inputs.py | 4dd4380f15ad23ceb16ca1529d38edcd1805198769d04cffbead9117d4a9b61d
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2829_10.2.15.142\stdout.txt | d3839be28817d409607676ec7f30e20423fad90cbfc02198a690edda6d5e340e
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0.txt | bb8a8c3f912fe474e1af32b6f3d89df801dbe6d87bf3c039f3a91981d984f8d9
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\diag.txt | 6d7d9a86962b1e2469d4c26da2ccc5f16223e961104e213d39d007e1fb158987
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\repair.txt | 4b83236305c1cd7d7cd074baf82565472379c5bf1f4d4be6581e09080e09a076
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\repair.diff | 0622b025d7debba2d5d0d7187f9953032dbd72645abd273f9e08483c1660dff2
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\scan.txt | fead466751ec315ec01b5c78c86c28867951f0ff813a0a8106b69384bd2ca38e
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\scan.py | c4a71b9f8392616ede51accbe68baa65b344a7dc769b2b5d03d91525fe98155f
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\step0.py | b7292d7a2da059a77e980c3e695a3ecc0c6ece0256cfb23086cc3f8931a67906
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\diag.py | 749dc1727db13f11d953f7c0cf350aff8701939501e0bae044f8ec12a7746fa3
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\e2.txt | 783026ddfc022b35dc58dd936116f1904b635441eb578ceafa8438965de2d007
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\coverage.txt | 3371f1a232ba0097cbb6a12b64dd7900bb183e3dd91552ea305bbcc4f4388ca8
C30 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\root_evidence.tsv | 2 | contains "a60b7ccaada4d215"
C31 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\root_evidence.tsv | 2 | contains "71385a5ba14c4e15"
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\CLAIMS_REPORT_CL1126_E1_STEP0_STOP.txt | f15d5810a13314e4a2aa4f4dd0d9595601052c5cdaad2bf37185246059ddf5b6
N01 | nocode | 本次停点、执行范围与尚未采纳的修订建议
```
