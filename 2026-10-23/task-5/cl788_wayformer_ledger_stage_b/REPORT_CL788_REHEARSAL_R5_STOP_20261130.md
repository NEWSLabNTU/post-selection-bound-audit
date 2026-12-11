# CL788 四窗演练 r5 停步报告

Tier 1 - 四窗运行已有终态，留存回执与检索偏差供审查。
Action: none
写于 2026-11-30 12:03（台北时间）。

## 1. 第 0 步和执行验收

补充 03 与 04 的两份本机 SHA-256 各自与用户提交值及旁置 CLAIMS 一致。两份回执末行均是 `RESULT: PASS`。补充 03 的依据与保留的 r4 原模型控制一致。补充 04 的代码差异和绑定文件由 I1 核实。本次依核对纪律 v4 执行 [C01][C02][C03][C04][C05][C18][C27]。

验收计划在首次本机测试前锁定，包含控制入场、账本头原字节、I1 源文件、I2 同步置换及 I3 槽序。四项替身测试成功。实机 r5 共 45 项代码清单摘要匹配，部署回执在案。按放行提供的选项，本次证书用单进程逐动作 [C06][C07][C08][C09][C10][C11][C14][C20][C29]。

## 2. 已发生的四窗结果

- I1 核实 142 的绑定模型摘要和历史写入器。写入器按锚帧到中心的距离升序取前 K，无效锚帧设 `1e10`。I2 同步重排诊断副本的槽位置参数后，16 次全部通过，最大坐标差 0.0038204 mm，Top-1 翻转 0，支持预先写定的假设甲。I3 四窗检查 4 个 S0、239 个候选、124 个删除和 7,409 个替换，逐类逐窗 0 处违反 [C13][C14][C18][C21][C22]。

- 142 #180 至 #183 记录 `formal` → `certificate` → `compare` → `access_check`，四步均 rc=0。两份账本各 7,537 个动作。装批最大坐标差 0.022892845 mm，Top-1 翻转 0，比较 ready，访问前裁定为 settled、include。远端比较与访问前裁定都验证两账本头绑定原 `hold` 控制内容。科学解释待审查 [C01][C12][C13][C14][C23][C24][C25][C26][C27][C30]。

| 账本 | 前向动作/s | 含写入步骤动作/s | 逻辑落盘 B | 逐批显存峰值 allocated / reserved |
| --- | ---: | ---: | ---: | ---: |
| 正式批 128 [C23] | 720.44 | 369.01 | 57,041,069 | 21.335 / 25.990 GiB |
| 串行证书批 1 [C24] | 20.56 | 19.78 | 57,204,032 | 226.805 / 272.000 MiB |

正式与证书期间第三颗训练步时中位数最大升幅分别为 3.9105% 和 1.6898%，在 10% 护栏内。11:41:56 只读核对时，20261008 完成 83 轮并在跑第 84 轮，60 个完整步时的中位数 0.388311 秒。当前可交付证据来自已有历史缓存、模型与无标签比较输出 [C12][C14][C19][C23][C24]。

## 3. 停步原因和未回读项

本轮本机检索违反 v4 D。以下均在 `D:\Codex\2026-10-23\task-5` 发出，时间为台北时间。命令和结果保留在本会话的原始记录中 [C05][C15][C16]。

| 时间与原始记录行 | 命令与越界范围 | 屏幕返回内容 |
| --- | --- | --- |
| 11:51:37，2978 [C15] | `rg --files '.\cl471_wayformer_training'` 后接名称过滤，递归枚举了整个训练目录。 | 两个文件名 `remote\known_hosts_142` 和 `remote\ssh142.py`。 |
| 11:51:51，2986 [C15] | 在 `cl787_wayformer_ledger_stage_a` 递归执行 `rg -n`，按 `packing.py` 和比较字段过滤。 | 该检索无匹配输出。 |
| 11:52:34，3016 [C15] | `rg --files` 后按 `unitraj/models/wayformer/wayformer.py` 过滤并取前 10 条，枚举了工作区根目录。 | 10 个 `wayformer.py` 文件名，来自 `cl124_ba_repo_additivity`、`cl187_third_model_candidates`、`cl186_code_backup_repo` 和 `task_D_v0_48_streaming_feasibility` 下的副本及其备份。 |

11:46 已把四个账本步骤交给同一串行命令。证书仍在运行时发生了上述操作。我到 11:54 才识别这一范围错误。先前提交的命令已接着执行，`compare` 与 `access_check` 分别在 11:53:35.258 和 11:53:38.286 结束。识别后停发新的远端请求，保留首轮输出 [C05][C14][C15][C23][C24][C25][C26]。

待恢复时直接取回两账本 `HEADER.json`、`INDEX.json`、`COMPLETE.json`、逐批 GPU 统计 JSON、装批 `RECEIPT.json`、`DIFFERENCES.jsonl` 和 `access_check.json`，然后复核 SHA。现有 #180–#183 的 stdout 已保存终态回执内容或文件身份，逐动作原表与每批资源条目尚无本机原文件。远端收尾探针也待执行。全量缓存和全量前向留待后续派发 [C05][C06][C14][C23][C24][C25][C26]。

## 4. 前提、原始输出与执行审计

| 角色 | 材料 | 支撑的陈述 |
| --- | --- | --- |
| 前提 [C01][C02][C03][C04][C05][C06] | 补充 03 与 04、旁置 CLAIMS、放行 r2、纪律 v4 | §1 接续及 §3 停步依据。 |
| 前提 [C18][C19][C21][C22][C27] | #176–#177、#179 stdout，原模型控制及 I3 原始输出 | §2 三项调查、前置观察时间与训练基线。 |
| 前提 [C23][C24][C25][C26] | 142 #180–#183 的 `CL788_R5_START` 与 `CL788_R5_END` | §2 终态、账本身份、装批处置和资源实测。 |
| 背景 [C31] | r4 停步报告 | 既有构建、迁移、输入验收和原模型控制。 |
| 工具 [C07][C08][C09][C10][C11][C14][C17][C20][C28][C29][C30] | 验收计划、替身输出、新清单、差异、部署与运行脚本、本机终态复核 | §1 r5 验收、§2 终态和 §3 本机回读缺项。 |
| 工具 [C15][C16] | Codex 父层扫描脚本及原始输出 | §3 检索范围和步骤顺序。 |

父层扫描以用户本轮 `Reply` 为界，覆盖原记录第 2690–3111 行的 56 个工具调用。删除、移动和进程信号规则无匹配。父层脚本无法展开已传运行包装器的实际服务器文件访问，手工补记 #176–#183。142 的请求、输出、错误输出与返回码在各自 SSH 记录；SCP 传入已绑定 r5 代码包，回取 I2 回执与其 GPU 文件。本机记录目录由终态复核脚本列出，只有代码包和两份 I2 文件 [C14][C15][C16][C17][C18][C19][C20][C21][C23][C24][C25][C26][C29][C30]。

本机首次生成安装脚本时，成员数的宽匹配替换同时改了摘要文本，生成守卫在写盘前拒绝。原始命令和拒绝保存在会话第 2858–2869 行。更正将替换从 `50` 限定到 `!= 50` 和 `members=50`，摘要和安装验收值保持原设定。第二次生成的字节对应 #178 安装回执。另有一次清单复核以 PowerShell 内联 Python 执行，未按 v4 B 先保存脚本。停步后已用绑定脚本对同一组本机证据生成正式核对记录 [C05][C14][C15][C17][C20][C28][C32]。

[更新的 WALK](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/WALK_CL788_REHEARSAL_R5_STOP_20261130.md) · [更新的 EVIDENCE](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_REHEARSAL_R5_STOP_20261130.md) · [r4→r5 差异](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R4_TO_R5.diff) · [终态原始核对](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_TERMINAL_RAW.txt) · [父层执行扫描](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_CODEX_SCAN.txt) [C11][C12][C13][C14][C15]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.txt | 103a7e7ca1a66393fd61f2dc55c24c713e25aec02ab5d876d334e3c44d72cba6
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_04_CL788_I1_I3_SCOPE.md | 3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777
C04 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_SUPPLEMENT_04_CL788_I1_I3_SCOPE.txt | 12cd32e0848905ec30ab37a2eb1b62ed3afba04fe9fec58f8a9c28c2f0b710fd
C05 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C07 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_REHEARSAL_R5.md | 88137fed01b09f1a3f628d3b052ba16521976fc95be96f427a4807fbe5791dea
C08 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_ACCEPTANCE_PLAN_CL788_REHEARSAL_R5.txt | e2a35b9e396c95d7903b2bcbc296c6d2513d61e998275178c24a1a9421e2a972
C09 | sha | cl788_wayformer_ledger_stage_b/records/R5_TEST_RAW.txt | 7bcdda05d716548c324cd83ac2cce6eae6e02d91b5f05406c7fd5e5cce5f5264
C10 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r5.txt | 5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a
C11 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R4_TO_R5.diff | 10fc5eeebdefb5d33d3e5d4bc970b37087dd29f041bd1ce6f657bb5a76928d28
C12 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_REHEARSAL_R5_STOP_20261130.md | b4898d162fa4218b7a202a490fb2f4017c169837ec0a13db920b2426778b6f96
C13 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_REHEARSAL_R5_STOP_20261130.md | 21d03a065481552edbbbbd943a2422ea02bb80acc7cedfc0dd1873f002378ac1
C14 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_TERMINAL_RAW.txt | cf9e99d1b339312ea9643ad2230e706148902b76aecb448247cc7a6bd0d13bcf
C15 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_CODEX_SCAN.txt | 06413274868069a7979ae560e3d841b037d7b4a6ff17f6d5071cdc68b41aeb48
C16 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_rehearsal_r5.py | 1a140a1b1c3c3566a8211a63604e60d581187e00377512fef17d673c95171c59
C17 | sha | cl788_wayformer_ledger_stage_b/records/summarize_r5_terminal_stop.py | 3a28bb372152bc20ae54c8192c5840073300704eda659492d472edebda27799c
C18 | sha | cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt | 25eae52d2fc1c6f6f1403728a7fc856eb627d5455832a36580a4e2460d165f21
C19 | sha | cl471_wayformer_training/remote/ssh142_log/0177_10.2.15.142/stdout.txt | 45e8194c9f8b95e983ba12334824fa42e56baf194dfa517ac057d7ae413df751
C20 | sha | cl471_wayformer_training/remote/ssh142_log/0178_10.2.15.142/stdout.txt | 3c433c8ad861a58b375636f57aba5e2b668f073f35412cc3e466d2b8b5e2275e
C21 | sha | cl471_wayformer_training/remote/ssh142_log/0179_10.2.15.142/stdout.txt | 7960a6c552abf3ef2426df77bb2911cd35ea255445cf7f5230f547c0129e071e
C22 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C23 | sha | cl471_wayformer_training/remote/ssh142_log/0180_10.2.15.142/stdout.txt | 650f2e67b38605801e0ca86e98d46411a593b5a15a41a1fce8fe6f571df66951
C24 | sha | cl471_wayformer_training/remote/ssh142_log/0181_10.2.15.142/stdout.txt | 343ebf559bd2212798252b15d34e26849f99dda7f8d68fe1ed04b7a5403591d0
C25 | sha | cl471_wayformer_training/remote/ssh142_log/0182_10.2.15.142/stdout.txt | 04f17ec840f6ab191d77de4b41bbe0ec58c7268b569f36ab4533e721eab9ed1c
C26 | sha | cl471_wayformer_training/remote/ssh142_log/0183_10.2.15.142/stdout.txt | 45358e90e2c6601f3d827c7544a5b087eac58f1e3201dafeb40539c7b6e15617
C27 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C28 | sha | cl788_wayformer_ledger_stage_b/records/install_bundle_142_r5.sh | 3227593626c4a0f6410b03fa8f4cd46239057918581266c341aa63f179388fef
C29 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_PACKAGE_RAW.txt | 8fe52ee908f9972be93b93cd9786be33817698ee44286ab742a1a07ec8e6510a
C30 | sha | cl788_wayformer_ledger_stage_b/records/run_rehearsal_step_r5.py | ff5c98a9b51ac7392572920357af549f62ac79bcabd9e37968e47ad97a1748e3
C31 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R4_STOP_20261130.md | a58ba6ec479fcd8d2abfd449882fc864848d5312b6bc3cfd3a5284c496da5e19
C32 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
```
