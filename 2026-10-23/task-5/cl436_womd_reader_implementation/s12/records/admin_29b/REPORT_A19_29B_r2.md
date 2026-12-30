# 29B AutoBot A19 三颗首交与一次行政只读请求

Tier 1 - 核对已完成运行的发行、状态与成员清单。读错批次会误认产品来源，故请求先核原发行身份，再核完成状态和清单。
Action: none

## 1 首交

本岗原已签执行令列 `20261006 → 20261007 → 20261008 → joint`，固定 dev35 正式入口、外部启动计划与正式 release，通知原签发器已成功。CL970 第 21–24 行给签前配置、代码清单、控制器与签发器的原审核定位。签发器第 141–150 行将签署、裁定、时间戳、正式 release、配置、代码清单和控制器接入同一外部计划。本段沿原令，不再次计算已确认的签发信息。[C01][C03][C04][C05][C06]

| 种子 | 同一正式版的接点 | 尚未取得 |
| --- | --- | --- |
| 20261006 | 原计划首颗，完成清单核验后由本颗写运行发行记录 | 当次实际运行发行记录、完成状态和本颗清单的同批确认，独立统计签收 |
| 20261007 | 原计划第二颗，先核首颗写出的同一发行记录 | 当次完成状态和本颗清单的同批确认，独立统计签收 |
| 20261008 | 原计划第三颗，先核首颗写出的同一发行记录 | 当次完成状态和本颗清单的同批确认，独立统计签收 |

接点见 `seed_main.py:84–98,178–183,346–347`、`release.py:342–365`。控制器在各颗退出后核本颗完成历史和同一 release、清单、运行根。joint 要求三颗完成及其清单摘要一致，逐字节核实际消费的成员。条目、状态与后续独立交接对应仍待证。[C06][C07][C08][C09]

**P12 首读边界。** 原首读版本定位为已签 dev35 正式入口和 CL970 所列代码清单，逐颗现场版本接点待核。可确定为无标签的类别是场景和种子／账本键、动作键、折、索引、顺序及其行政校验元数据。代码的原预测输入另有轨迹、概率及 Top-1 等预测字段。带这些键的正式 `ARM_GAINS.csv`、原动作评分和评分库仍是产物。最终资格和真门是读取后字段。禁止按列名将混存文件视为可独立读取的无标签材料。本次请求只核这些产物的清单条目。[C04][C07][C09][C10][C11]

已查本岗原执行令、先前 CL970 签前审核定位、原签发器和控制器、读者及 joint 普通源码。独立接收岗、签收号、统计出站凭据未查到。现有普通来源无该链的实际接收记录，本站拟核的发行及产品清单也不含接收证据。原签收未由本岗补签。若后续只余签收，明确列出现有摘要链与另批可独立核的范围，由负责人定用途。[C03][C04][C05][C06][C08]

## 2 一次合并请求，待统筹核字节与当班资源

待确令只在原 241 使用既有 SSH 账号和原包装器。按 v4 首条静态设备检查静默执行。请求只读原正式根的 `run/RELEASE.json`、`run/STATUS.json` 及三颗各自的 `SHA256SUMS.txt`，各读一次。它检查发行身份、正式模式、运行根、完成状态和清单原字节摘要，再核各颗所需成员是否列入同一清单。逐级禁止符号链接。最早不符即返回固定检查名及相关种子。回传仅含每颗状态、清单及覆盖结论，交接保持未证。成员内容、顺序、真门、折和历史签收留待其获准程序处理。[C01][C08][C12][C13]

固定请求为 `a19_241_admin_read_once.sh`。固定本机入口为同目录 `send_a19_29b_once.ps1`。统筹明确发令后，从任务根执行以下命令一次。[C12][C13][C14]

```powershell
& 'cl436_womd_reader_implementation/s12/records/admin_29b/send_a19_29b_once.ps1' -ApprovedRequestSha256 '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775' # [C12]
```

本机入口先核请求及原包装器摘要，再排他建一次尝试标记，最后调用原包装器。标记存在、响应不明或失败均不补发。包装器严格校验主机密钥，并在自己的日志目录按编号保存此次请求、两路输出和远端回执。完成后仅核本次新号对应的请求摘要、远端退出码和脱敏输出。包装器自身退出码只用于判断本机包装过程。本次与共享访问日志无接触。[C12][C13][C14]

## 3 第零步、验收与首错

来件、相邻回执、任务表及纪律摘要符合派发，回执绑定同一填时字节且末行为 `RESULT: PASS`。第 07 版两技能在本会话沿用，未发现原令理由与已核证据矛盾。[C01][C02][C03][C18][C19]

先固定验收计划与请求，随后本机内存替身首轮的正反例全部符合预期。原发行异版、第二颗未完成、清单摘要不符、清单缺成员和受限成员打开请求均按计划停。合成正例只访问五件行政替身并且只输出许可字段。验收前后请求、计划及核验器摘要一致。[C12][C15][C16][C17]

本机发送入口的 PowerShell 语法核验通过，发送入口未运行。额外的 Git Bash `-n` 在本机 MSYS 初始化处被系统拒绝，尚未解析现场请求。保留首错及原工具结果，未以其他路径重做。现场脚本未发令。若审查接续，Shell 语法这一项仍未核。[C20][C21]

前提索引为第 1 项的 C03–C11、第 2 项的 C01、C08、C12–C14、第 3 项的 C01–C03、C12、C15–C21。原签发审批语句来自本会话原正式执行令。扫描及本机首次输出在 `records`，无现场命令和 SSH 编号。[C17][C20][C21]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md | 54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt | 81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1
C03 | sha | cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md | 5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a
C04 | sha | cl970_keyan3_gate_womd_formal_presign/GATE_CL970_WOMD_FORMAL_PRESIGN.md | 4c9dd931f11ac4b736608d02fd0676af3ff67724ebe9201734dc13687dd42268
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/ISSUE_CL436_FORMAL_RELEASE.py | 2ad544615bcd13c573faf1529a2acc5d41c47eaafddd17eba24fc8ff75ea2599
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/joint_main.py | e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C11 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C12 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/a19_241_admin_read_once.sh | 26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C14 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/send_a19_29b_once.ps1 | 117ef1f9c125bd1c4e4b34b04fa9be47cd7a74d3527526d59fffc4175eaedbd6
C15 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/PLAN_A19_29B.md | fc9c87b0ce1a742d72eeb37c0de87e4ed909333f0f1560288932346ba5281fd5
C16 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/verify_synthetic_a19_29b.py | f2543f43350c78d1d2546f769682b56f4e18d01abc0709d58c305f8b05734cf4
C17 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/records/synthetic_first.txt | aa92b8bf07d22dc6a2675021df79888e9065a1110394f166f204da935ccb23cc
C18 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C19 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/records/bash_syntax_first_failure.txt | 8c537551454caee2ab036658538a1b28e8c67edffd489fc4ac1e25999c28156f
C21 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/records/command_scan_29b.txt | cce077453f0a5d1e0523c22c9d7916e76b96497bd3150cd800b480b41b06c9a0
```
