# CL1015：Wayformer nuPlan 31 槽正式转换交付 [C32]

Tier 2 - 已发生的开发打分访问不可撤销；本件逐颗闭合，不重跑。[C34]
Action: none

## 第 0 步与前提

派发摘要与相邻签发 PASS 回执相符；本机运行包、配置、授权、快照摘要与派发一致，并按授权的字节边界核对预留 85 至 87。未发现与“只转换、CPU、不读留出集”的授权范围冲突的证据。[C32][C35][C36]

241 只读预检（#6818 原始输出 1 至 40 行）：17:57:48 台北，可用磁盘 1,942,963,916,800 字节；可用内存 89,450,299,392 字节，大于门槛 23,553,313,872 字节。开发打分仅执行 stat；输出、作业与部署目录当时均未出现。[C01][C02][C20][C24]

| 种子 | ACTIONS 字节 | WINDOWS 字节 |
| --- | ---: | ---: |
| 20261006 | 1,959,252,461 | 886,921 [C21] |
| 20261007 | 1,961,889,570 | 886,586 [C22] |
| 20261008 | 1,959,570,702 | 886,546 [C23] |

## 部署、提交及终态

传输命令和回显在本目录 records 下的 CL1015_DEPLOY.sftp 和 CL1015_SFTP_OUTPUT.txt。#6821 原始输出 30 至 38 行核对归档、配置、授权、访问快照、解包清单和转换包装摘要，47 项运行清单核验通过；台北 18:15:49 提交独立后台进程 3372001。[C25][C26][C27][C28][C29][C30][C31][C03][C04]

#6823 的快照源和执行端副本摘要匹配，31 槽计数为 2,915 窗、1,915 可替换窗、2,484,681 替换行、59,365 删除行；三颗预检在首次打开前全部完成。[C05][C06][C07]

台北 18:19:45.857 退出码 0。这次只做 CPU 转换，未运行拟合；转换回执与三个分片完成行配对一致。原始组装表头与分片摘要见下方回执。[C08][C10][C13][C16][C19][C32][C36]

## 预留 85 至 87 闭合草稿（不追加正式访问记录） [C34][C35]

目的：Wayformer nuPlan 第一轮 31 槽开发分数转换。程序为绑定的 wrap_convert_241_r2.sh；下列为 2026-12-11 台北时间，同一次 a01 作业，各首次打开恰有一条。每条状态为已打开且分片完成。公共起止及原始退出信息见 EXIT。[C07][C08][C35][C36]

| 预留 | 种子 | 开始 | 首次实际打开 | 分片完成 |
| ---: | ---: | --- | --- | --- |
| 85 | 20261006 | 18:16:26.867 | 18:16:26.867 | 18:17:34.776 [C11][C12][C13] |
| 86 | 20261007 | 18:17:34.809 | 18:17:34.809 | 18:18:36.297 [C14][C15][C16] |
| 87 | 20261008 | 18:18:36.297 | 18:18:36.297 | 18:19:43.185 [C17][C18][C19] |

## 原始回执

EXIT.json（原文）[C08]

```json
{"ended_at": "2026-12-11T18:19:45.857+08:00", "first_error": null, "returncode": 0, "started_at": "2026-12-11T18:15:51.964+08:00"}
```

CONVERSION_RECEIPT.json（原文、摘要见 C09/C33；副本使用原始 LF）[C09][C10][C33]

```json
{"label_header_sha256": "d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568", "slice_header_sha256": ["ef3cbe7c62b82842013860cb4b590a6f2cf380db58ebd2d1f82abdb20c900eca", "e979634158d5ad9610dd4777ae1eee20f143dc75516361dc81ca89a439603976", "adc75954ae6ef06be7a8652131ada07695a55e9d21ffc9350f1749a9acd3cf71"]}
```

## 前提与命令范围

- 前提：CL1015 签发件和运行授权决定访问范围；CL1012 访问草稿决定何时结账。[C32][C35][C34]
- 前提：#6818 的 request、meta、stdout 记录只读预检；#6821 的 request、meta、stdout 记录部署、摘要与唯一提交；#6823 的 request、meta、stdout 记录只读回执、逐颗访问及完整终态，stdout 38 至 50 行与 51 至 63 行为同一次读回中的重复展示，并非重复打开。[C01][C04][C05][C08][C10]
- 工具：本线预检、部署与状态脚本、已保存 SFTP 批次、Windows SSH 包装器；未使用子代理、未查其他作业或数据。未读取任何受保护真值、确认或留出集；未直接打开来源打分内容。未写正式访问日志。[C32][C36][N01]
- 按三份已保存任务请求和 SFTP 批次核对：只读 nvidia-smi、stat、回执日志；新目录及复制限指定部署目录；唯一运行调用为已经授权的转换包装。未见删除、覆盖旧运行根、发信号或 sudo 动作。拟合回执不属于本次交付。[C32][C36][N01]

```claims
C01 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 30 | contains "2026-12-11T17:57:48+08:00"
C02 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 39 | contains "available_bytes=89450299392 requested_bytes=23553313872"
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 37 | contains "WF31_RUNTIME_CHECKED 47"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 38 | contains "WF31_DETACHED_SUBMITTED 3372001"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 38 | contains "WF31_ACCESS_SNAPSHOT_VERIFIED"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 39 | contains "WF31_31_SLOT_PASS"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 40 | contains "WF31_ALL_CONVERT_PRECHECKS_PASS 20261006 20261007 20261008"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 65 | contains "{\"ended_at\": \"2026-12-11T18:19:45.857+08:00\", \"first_error\": null, \"returncode\": 0, \"started_at\": \"2026-12-11T18:15:51.964+08:00\"}"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 68 | contains "13b668166893b456e4930e9003d5cf371f4202e21f1c770521895db0bddaec5e"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 69 | contains "d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 41 | contains "18:16:26.867+08:00 WF31_PROJECT_BEGIN 20261006"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 42 | contains "18:16:26.867+08:00 WF31_ACTUAL_SCORE_OPEN"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 43 | contains "18:17:34.776+08:00"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 44 | contains "18:17:34.809+08:00 WF31_PROJECT_BEGIN 20261007"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 45 | contains "18:17:34.809+08:00 WF31_ACTUAL_SCORE_OPEN"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 46 | contains "18:18:36.297+08:00"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 47 | contains "18:18:36.297+08:00 WF31_PROJECT_BEGIN 20261008"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 48 | contains "18:18:36.297+08:00 WF31_ACTUAL_SCORE_OPEN"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 49 | contains "18:19:43.185+08:00"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 35 | contains "1942963916800"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 36 | contains "ACTIONS=1959252461 WINDOWS=886921"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 37 | contains "ACTIONS=1961889570 WINDOWS=886586"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 38 | contains "ACTIONS=1959570702 WINDOWS=886546"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6818_10.4.42.241\stdout.txt | 40 | contains "CL1015_READ_ONLY_PREFLIGHT_PASS"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 30 | contains "2026-12-11T18:15:49+08:00"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 31 | contains "CL1012_RUNTIME.tar.gz: OK"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 32 | contains "FORMAL_PROFILE_CANDIDATE.json: OK"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 33 | contains "AUTHORITY_CL1015_WF31_CONVERT.json: OK"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 34 | contains "ACCESS_SNAPSHOT_CL1015_CONVERT.bin: OK"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 35 | contains "RUNTIME_SHA256.txt: OK"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6821_10.4.42.241\stdout.txt | 36 | contains "wrap_convert_241_r2.sh: OK"
C32 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\DISPATCH_CL1015_WF31_CONVERT_FORMAL.md | ad371e3fec481768db2a6669f82e353cb412d7505fd21ee95c342a54273abb39
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\records\CONVERSION_RECEIPT.json | 13b668166893b456e4930e9003d5cf371f4202e21f1c770521895db0bddaec5e
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
C35 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\AUTHORITY_CL1015_WF31_CONVERT.json | cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208
C36 | exec | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
N01 | nocode | executor scope and report bookkeeping; no further execution or release
```

