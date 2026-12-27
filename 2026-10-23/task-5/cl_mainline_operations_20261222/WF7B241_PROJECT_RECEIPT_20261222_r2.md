# Wayformer nuPlan 7b　241 历史投影终收复核

Tier 3 - 主线只核已存行政回执、签署材料和原程序。未读取站端场景、历史分片、预测或标签。本件不发放任何后续权限。研究规范版本见 [C26]〔[C01]–[C11][C23]–[C25][C42][C44]〕。
Action: none
Kind: supplement

## 终收结论

WF7B241_PROJECT_A01 已在原 241 私域完成历史投影。原票沿用已通过的逐键和 30 位掩码独立比对，按规定截取 21 帧历史。正式完成件确认 4817 窗、4975485 个候选动作。该数为前向应覆盖的动作数。本次只收到投影计数，未产生任何模型效果结论〔[C01] 10–19 [C03]–[C06][C10][C20][C22]–[C25][C35][C37] 内 build142.py 第 126–157 行、wfledger/history.py 第 59–77 行、forward142.py 第 83–103 行 [C52]–[C55]〕。

投影订单为 b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e〔[C12]〕。正式 accepted.json 摘要为 40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801〔[C20][C22][C36]〕。本次同号核验已结束。原始三次通信、排他受理和收讫原件各自保留〔[C01][C12]–[C22][C27]–[C36]〕。

## 时序与字段核对

台北 2026 年 12 月 22 日，#10475 在 14:57:30 受理。计量父进程结束后，站端在 15:42:27 写入完成时点。#10481 在 15:46:21 开始查询，收到 READY。#10482 于 15:47:16 取回 COMPLETE。三个原请求与回执对应，通信退出均成功，错误流均空，实际子进程 wait_rc=0，完成件与 READY 引用的摘要相符〔[C03][C04][C12]–[C22][C27]–[C35][C39][C47]〕。

辅助核对曾按状态格式要求完成件顶层也有 placement。正式程序只在启动与状态回执的顶层提供该项，完成件将它保存在 began 内。三处完整 began 相同，内层值与两处顶层值相同。主线按原程序和同一组原字节核实此差异，保留报停，不改原程序、判据或回执。随后原受托岗仅在本机执行剩余一次接收，15:49:11 成功返回。主线再次核对接收件和前序。未重发终收请求〔[C03] 134–158、172–221 [C04] 191–195、248–267、274–289 [C17]–[C22][C27]–[C36]〕。

## 后续核验所需的绑定

- 上一阶段的 comparison_sha256 与本次投影的一致。保留七项 project_pin 及单列的批次和清单摘要。原终检用同一份已验索引构造 INDEX 加 4817 个成员的清单，共 4818 项。此处只核终检依据，不声称已经交收各分片〔[C01][C05] 166–188 [C10][C20][C22][C35][C46][C50][C55]〕。
- 交接须取原接收件的 receipt.done 和 receipt.checked.manifest_sha256。前者绑定完成记录，后者绑定全部成员。精确取值分别见 [C51] 和 [C50]，不得用索引文件或接收件本身的摘要替换〔[C20][C22][C46]〕。
- 在前序交接为空的条件下，主线和协调岗用以上行政凭据独立算得相同的首段交接标识。两份逐字记录见 [C57] 和 [C58]，仅供双端核验〔[C07]–[C12][C20][C22][C35][C45][C46]〕。
- send_history_permit 和 truth_join 均为 false。原 241 仅保管本段输出。历史交接须有双方同一段的许可、独立认证和确认，逐件核验、收存读回、双端退出及闭合齐备后才能进入下一段。仍限三份正式账，未准传输、前向、套用或接标签〔[C01] 19 [C09] 15–19 [C20][C25] 50–52、80–83 [C48][C49]〕。

## 基于实收计数的容量更新

原开发比例估算每颗 4235606 个动作，实收比它多 739879 个，即约 17.47%〔[C20][C38]–[C40][C52][C56]〕。不将开发比例估算当作预期动作总数的硬性阈值。账本应按本次实收数核对，并保留原有逐窗动作、身份和批次核对〔[C01][C05][C25][C37][C40] 32〕。

|范围|纯数组字节数|沿原办法计入附加量和余量后的估算字节数|
|---|---:|---:|
|单颗|35952854610|46200363516〔[C37]–[C40]〕|
|三颗|107858563830|138601090548〔[C37]–[C40]〕|

上表按每动作 7226 B、另计 512 B 后增加两成余量。若沿用原历史缓存估算，三账与历史同时保留的单端情景为 147642519318 B。另计实际日志、暂存、传输及其他并存开销。实余和未兑现承诺仍须分端分段核定，不能将估算值充作当前占用或新的写入限额〔[C25] 50–52 [C37] 内 wfledger/ledger.py 第 60–65 行、wfledger/storage.py 第 68–70 行、forward142.py 第 94–103 行 [C38][C39][C40] 32 [C41] 55–67〕。

本次共 269 次采样，计量范围的分配增量峰值为 7632515072 B 和 4832 个 inode。计量包括指定的管理件、缓存、临时目录和六项输出。上述增量不能代替传输时各成员的实际字节数，也不能在实余中重复扣除。其他实验的状态沿各自的时点和更正，本件不涉及 NDPNet S5 的重启〔[C04] 248–253 [C06] 7–42 [C20][C32][C38][C39][C42][C43]〕。

初稿将完成记录、清单和交接标识三个字段按文件摘要引用，文证检查退回。本版改为逐项定位两份原始记录的确切字段和行，保留初稿与回执。原始受理和计量未变〔[C20][C22][C46][C50][C51][C57]–[C59]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_A01.md | 0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_PROJECT_A01.txt | 4749ba5f342bac7c3074a8152489ed77dc6ce0ccc74678804516d7d56b57a4a8
C03 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\project_desk.py | 38b525fa8f7877ee4dad8bbd52272311899850fe7ddc4d5beeec609b7200cd00
C04 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\launch_project.py | 20be8fee82ad2414ec430f876d6e4aaf0d3b57954a18eb0259cbaddc0ca3a83c
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\project_pc02\project_parent.py | 18c717010ed2d21dc20129fddd6644879100d1a8a76784b779cd55ff646bd726
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\project_pc01\meter_project.py | b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca
C07 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json | ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761
C08 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SEAL_20261222.json | c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5
C09 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C10 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accepted.json | 96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1
C11 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
C12 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\order.json | b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e
C13 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\permit.json | d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924
C14 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\budget.json | be572629d5fafe579ee9e63ad2a97699130734933cbfc59dc2d956fbe7717e90
C15 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\start.sh | 2aba8f26f1a4f0e00811b89fb5a729d1370c1ed8c5415f9fdfb8c7e652831427
C16 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\status.sh | 154578f35312361563042baac6a523a29016d22a3716d94f8ff35e8fce4b1eb7
C17 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\ready.json | 218e435a0b42a15effad8590c60e251999ff1ba5eace1365f0fa329bce1d9575
C18 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\collect.sh | f0028845fd47a403eb40903a748707a559b2309eb058df166a5c9985e1155a30
C19 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accept.reserved | e09be3942bdfaaf50a07a4bce6315981e485b6c8a364309dcebfa3e86e8b1f5a
C20 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801
C21 | sha | T5\cl_mainline_operations_20261222\wf_admin_review_01.py | da9abad8fd53adb6a7a498899f15ff9a172c106a135687bc37347240e60206ab
C22 | sha | T5\cl_mainline_operations_20261222\records\wf_project_01.txt | d5f688eebd86b3178528977d31059332dd693e24d451e8d90fd7bb76a68de99a
C23 | sha | T5\cl_mainline_operations_20261222\WF7B241_COMPARE_RECEIPT_20261222_r3.md | 6d079d6b3c7816af6494404ae03cfd50742bee3a9c3ec605b38d906e0634c4ac
C24 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_COMPARE_RECEIPT_20261222_r3.txt | 54f87596fe889d3e81ff08b15281dc41b117c384d75ff1640db517c9c5668d14
C25 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C26 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10475_10.4.42.241\meta.json | f96da6c1f094f5faf2b5e5a408b7708c50b48b90b2c7fa33169073ce8576c34d
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10475_10.4.42.241\stdout.txt | 394721f16c0236438c20d810d3fd6c7ed68c995874cf685814d5c31b22b68891
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10481_10.4.42.241\meta.json | b022e62557dac9fbe75cd14fd6abdd2d09a5f518dca6cc262f228dac9b58d7c4
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10481_10.4.42.241\stdout.txt | c027fd83eaf4ab5bf07a5bbf5daa6e32b07405cde832901b4f62d74c88432d3b
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10482_10.4.42.241\meta.json | e756c8336e77f58999aeaded524a6595e65b8109e9f6e55f5a6f70b6bc0d3c8a
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10482_10.4.42.241\stdout.txt | c1b4184e590b3faab276404a62327bfaeff39754311dbe5d48f3d31e5808ca00
C33 | sha | T5\cl_mainline_operations_20261222\wf_project_frame01.py | 3e548f3c89bc49c32b3e93fc2a96827d96c96513c349f8885683a15763d69069
C34 | sha | T5\cl_mainline_operations_20261222\records\wf_project_frame01.txt | d706df2065da1c9333aea33c7ccba9a9b456bda2c909b3764423be7bdef3078b
C35 | sha | T5\cl_mainline_operations_20261222\wf_project_review02.py | b0809defb7deb765794fb9aee174becbd7a9728d3e443aca8e0c09f76c848375
C36 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\project_accept_pc01.txt | 443e128a7114bdf069969cf4dc905aa2d4c90c702324804ca6132218cdffbb43
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C38 | sha | T5\cl_mainline_operations_20261222\wf_project_estimate_after01.py | 6fdf73c08926345d6a7ff483d161cc1529671532fec1830ccce2242103e8e167
C39 | sha | T5\cl_mainline_operations_20261222\records\wf_project_estimate_after01.txt | ddb549c7fd801f5505fd0905a116393b54b00cd682653a83f4e3e9f0cf8aa994
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_GATE_SUPPLEMENT_r2.md | ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1
C42 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_1457_20261222.md | 71af65e6a3379562dce4b935ed5018dda2762c43dedcbe9b2c9799f292ae3444
C43 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
C44 | sha | T5\cl_mainline_operations_20261222\WF7B_FINAL_RECEIPT_20261222.md | a958b0ad6c97a85c18504ca528068c3ded1fa877a2ffe7ed9d61a9231df8df33
C45 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\link_only.py | 7951ea17e5c77fcf318876902fae31da59b07d39765df6f9aedfa43840e5ecf1
C46 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b
C47 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""wait_rc":0"
C48 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""send_history_permit":false"
C49 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""truth_join":false"
C50 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""manifest_sha256":"310cc3ae7e0f3f469c178cbdf4cd7a7fdcd26c0035a7cad10c832840f135c2b3""
C51 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""done":"99989cc68811d1254973d6559f91f44aadf9973208571d60606f5abc53492e70""
C52 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""actions":4975485"
C53 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""windows":4817"
C54 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""pass":true"
C55 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""comparison_sha256":"c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50""
C56 | value | T5\cl_mainline_operations_20261222\records\wf_project_estimate_after01.txt | 5 | increase percent ([0-9]+[.][0-9]+) | 17.47% | point | single
C57 | line | T5\cl_mainline_operations_20261222\records\wf_project_01.txt | 7 | contains "3980196cabfc2c78a7863559203c2250b8b3042d0309ec8b6d1aa5aa3f48473f"
C58 | line | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | 4 | contains "3980196cabfc2c78a7863559203c2250b8b3042d0309ec8b6d1aa5aa3f48473f"
C59 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_PROJECT_RECEIPT_20261222.txt | 93f8c0f667e758a68aa83454e7817acfba496a219204fbb8f299cedb9cb4d961
```
