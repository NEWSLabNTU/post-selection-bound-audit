# A19 29I 同一行政请求与新本机标记

Tier 1 - 限本机静态准备及待核发入口，未安排站端执行。[C01][C03]
Action: none

## 第零步与原证

恢复派单和相邻文证的填后绑定、末行 PASS 相符，沿用第 07 版与 v4。原一次请求只在连接建立前超时，现场脚本未起跑。原行政编号及脱敏终态留存，原次数未用的处置沿恢复派单。本机原尝试标记保留。[C01][C02][C03][C04][C05][C13][C14]

## 待审入口

拟发仍走原请求、原包装器和原 40 秒前台时限。新入口仅变更本机请求路径定位和工作区定位以指向同一份原件，将排他标记换到本次新目录。全差异附后。新标记当前不存在。统筹核发确切命令与独占时段后，从任务根执行下列入口。原占用、重复、在途、冲突或撤回检查、原口归槽及异常停步仍按原确令，不补发。[C01][C03][C06][C07][C08][C09][C11]

```powershell
& 'cl436_womd_reader_implementation/s12/records/admin_29b/29i/send_a19_29i_once.ps1' -ApprovedRequestSha256 '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775' # [C06]
```

发送入口保持原摘要入口参数、CreateNew 排他标记和原包装器调用。将来有正式收件时只核本次新 SSH 号的远端退出和行政投影，原证保留原位置，产品文件不随请求打开。原口自用的编号与回执仍由原包装器按其设计保存。[C03][C06][C07]

## 验收、前提及扫描

验收计划和入口先固定，首轮本机静核通过。复原四处声明变动后与原入口同字节，改时限的反例拒绝。PowerShell 只解析语法。未运行入口、未建新标记、未接站。原请求的历史静态检查继续适用。所用前提见正文各段，首份输出、命令底单和全差异留在本目录。[C08][C09][C10][C11][C12][C15]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C03 | sha | cl_mainline_coord_resume_20261226/takeover/A19_KEEPER_ONCE_29B_r2.md | 6d0fe4e66b04e7003717aabc85202f4c2d2c52a07ce1b264b21c196f46b1bb1c
C04 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_A19_KEEPER_ONCE_29B_r2.txt | 0513b0ee460c87f4150c653a7b81f92211fa6b804a6c4b637b64a97656fd9d3a
C05 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/records/A19_29B_TERMINAL_12763.json | 5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0
C06 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/a19_241_admin_read_once.sh | 26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/send_a19_29b_once.ps1 | 117ef1f9c125bd1c4e4b34b04fa9be47cd7a74d3527526d59fffc4175eaedbd6
C09 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/29i/send_a19_29i_once.ps1 | 273895ec7c00035be4c23a40e2937eadde41c5322f84e856b54e2efb45704838
C10 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/29i/PLAN_A19_29I.md | 9e016be37706467acb8c01a5ce2ebc85af585ec33403a6f8598121d6b49efd12
C11 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/29i/records/preflight_first.txt | f37c3fabb7f60af74c87b3ede2ae8284265b31b56e2e8b130163350a9d9355e2
C12 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/29i/records/send_a19_29i_full.diff | f10f8a8dc7c80294512f27f6f1068f2cf6ddde8da76b290e54ab33b1ccb32139
C13 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/records/PC_A19_29B_ATTEMPT.txt | 03cfc3eecb722f951ed15e550c737ff429d1e1970864a9511ad9e1295366f7c5
C15 | sha | cl436_womd_reader_implementation/s12/records/admin_29b/29i/records/command_scan_a19_29i.txt | 12689d42d3b9d0c8b63e500744b80e4a03542856d409679dba7002749861e349
```
