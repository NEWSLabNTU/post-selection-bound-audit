# CL788 补充 05 r2 · 全量缓存中继停步记录

Tier 1 - 源缓存已完成，传输回读依赖完整归档校验。
Action: none
写于 2026-11-30 13:47（台北时间）。

## 1. 第 0 步与验收安排

补充 05 r2 摘要与用户提交值、旁置 CLAIMS 完全一致，CLAIMS 末行为 `RESULT: PASS`。14 条事实见证与负责人构建签字已逐项复核。按 v4 A6 记录本次本机文件共享冲突 [C01][C02][C03][C04][C05][C06]。

回读、全量构建、并发验收和 r6 范围方案均先锁定摘要。本机并发替身核实了 4 和 8 分片的字节还原、单值改动的检出和 10% 护栏。r6 本机验收了三颗、全量范围、固定控制名单顺序与第三颗末轮回执要求。实际 GPU 并发依赖全量输入验收完成 [C07][C10][C18][C19][C20][C21][C27][C28]。

## 2. 已完成部分

- **演练补回读**　11 份产物逐个 SHA-256 匹配。两账本头保留原 hold 回执字节。逐动作比较 7,537 行，最大坐标差 0.022892845 mm，Top-1 翻转 0，`access_check` 为 `settled / include` [C07][C08][C31]。
- **142 收尾**　#184 的 12:13:16 观测确认 GPU 0 MIG 空闲，20261008 在 GPU 1，完成 84 轮，当时第 85 轮的日志 `batch_idx=1170`，最近 60 个完整步时行的 `batch_s` 中位数 0.387757 秒 [C09]。
- **241 全量构建**　开始记录于 12:19:15 写入。#3346 运行于 12:19:47.447 至 13:07:13.318，rc=0，正好 2,915 窗，历史写入白名单 12 项。构建结束记录已绑定实际回执。#3401 于 13:09:00.916 封装了 2,916 个成员，逻辑字节 4,564,572,160。142 接收代码已部署并验证 [C05][C06][C10][C11][C12][C13][C14][C29][C30]。

## 3. 当前停步

第一段 SCP 到本机在 13:44:16 仍在写。此时部分归档的长度为 3,541,008,384 字节。为恢复传输速度，计划保留此部分文件，在新目录先核对前缀，再续传同一个已封装归档。开始拷贝本机前缀时，Python 在打开源文件处返回 `PermissionError`。随后的零字节句柄诊断记录 `0x80070020`，确认当前文件由另一个进程占用。241 #3447 已读取指定的归档前缀，本机前缀匹配仍待核对 [C03][C14][C15][C16][C17][C24][C25][C26]。

原授权 SCP 当时仍处于 241 到本机的第一段。续传操作在本机文件锁处停下。是否结束这条本机下载连接以释放文件锁，已请负责人裁定。此观察点待交的执行回执为完整中继、142 `receive`、全量 `input_check`、4 和 8 进程实机比对。全量放行 WALK 与 EVIDENCE 的最终排期和并发数仍依赖这些实测 [C01][C03][C14][C15][C16][C21][C24]。

## 4. 前提与原始输出

| 角色 | 精确证据 | 支撑的陈述 |
| --- | --- | --- |
| 前提 [C01][C02][C03][C04][C05][C06] | 补充 05 r2、旁置 CLAIMS、v4、步骤 0 原始核对、构建登记与签字 | §1 授权及 §3 停步依据。 |
| 前提 [C08][C09][C31] | PC 回读核对、逐文件 SCP 清单、#184 的 `CL788_142` 与 `CL788_142_TRAINING` | §2 演练补回读与收尾读数。 |
| 前提 [C11][C12][C13][C14][C30] | #3346 与 #3401 的起止行、访问日志两份回执、142 部署记录 | §2 构建完成、封包与接收程序状态。 |
| 前提 [C15][C16][C17] | 本机首个异常、零字节句柄诊断、服务器前缀读数 | §3 本机阻塞的原因与当时文件长度。 |
| 工具 [C07][C10][C18][C19][C20][C21][C24][C25][C26][C27][C28][C29] | 验收计划、替身、r6 差异与清单、缓存包、传输与诊断脚本 | §1 验收证据及 §3 恢复的字节身份。 |
| 工具 [C22][C23] | 当前 Codex 自有会话父层扫描及脚本 | 覆盖本次派发到首次中继停止记录的执行审计。 |

扫描以本次 `Reply` 为界，覆盖 Codex 记录第 3207 至 4240 行、147 个父层调用。嵌套 SSH 以包装器自身的 `request.txt`、`stdout.txt`、`stderr.txt`、`meta.json` 为原始记录。当前已执行的 SCP 操作覆盖补回读、代码包、构建开始回执和 241 到本机的归档读入。并发脚本中的进程终止命中来自本机替身与程序文本。当前停步点的独立本机诊断只试读句柄，读取 0 字节。活动中的原中继日志留待结束后复算 [C15][C16][C22][C23][C24][C26][C29][C30][C31]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.txt | a67d5f12263dd66055788864f0cfe65bc45409ac6487b87546b185d65242947d
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl788_wayformer_ledger_stage_b/records/S05_STEP0_RAW.txt | 9ff86bd39c1b06bd68614d8dd61e802e36fc6f1a8f6c0b99a1d8f612275f09c1
C05 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C06 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C07 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_READBACK.md | 04f26049fde399c59abdae8e3d67943c5d7360fd018e594803ac303390137ff0
C08 | sha | cl788_wayformer_ledger_stage_b/records/S05_READBACK_VERIFY_RAW.txt | 239108f5c8621603ecfd06429f25c198b7a9b2bfe8fbcd47d3859d4b47789393
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0184_10.2.15.142/stdout.txt | e88290248dfb6094a76f8128605a227bea0764d30bf7ff5470183d36533419b2
C10 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_FULL_CACHE.md | 24954b656162eedba629ab0e15a0771529a255fc76bf6e75dcf7dfd0e91a319e
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3346_10.4.42.241/stdout.txt | 349dfbf6c527999c1909dfc275cbefda9000b41492280c741ce27672a395a6e2
C12 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/full_access_log_start.json | 643ce2bf274cd711b9c73b9e256dcef6e9bd91e9c04d3ff1d5e3abd8fa33366e
C13 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/full_access_log_end.json | 670957d3ae6dc4f9d2ce3470b3726af6156140e335df0a52e9668434d42b413a
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3401_10.4.42.241/stdout.txt | 1746623e00f6ceae700e20de007b9d445ec400a346f5784a90fc3a29c54225ed
C15 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_LOCAL_PREFIX_RAW.txt | 4a6f70a7119befc5bc6b565a204256ee1ce40feadddd186e668435e4547f569b
C16 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_LOCK_RAW.txt | d7db60e42594702f8e1fd7076ebbda7dc8200f8b05050b46b6b7c4fefe02d7df
C17 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3447_10.4.42.241/stdout.txt | 7a5ff08e7a755bbc9828b2efb966320572e536afb9930e2e68455d57bb5832af
C18 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R5_TO_R6.diff | 69d54761f7dbb9fee734ba7794134116a065b2696ea6d65ccda9671945b5c62f
C19 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C20 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_FIXTURE_RAW.txt | 9fc6dbb4331bd6bdd3ce51e5f9a2b54be2c150b8ceb751040bb7759e0a483eeb
C21 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_FIXTURE_RAW.txt | 18d579394dbf2fbe65179e353d25a26debbeca329d4847f56af3325d99b8cd05
C22 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_STOP_CODEX_SCAN.txt | 2802024e7abafe590c34e87f1699ab10e09cb43ae27631fb125bab10dced1da0
C23 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_s05.py | f7125a99c41ea103fd961a3334760387934e8c507eb4454e41aab9cdb50f0c90
C24 | sha | cl788_wayformer_ledger_stage_b/records/relay_full_s05.py | 8f40bde6d96a898478c31a24e58dcc8422bd5ea596a01ff13b2f122552259f17
C25 | sha | cl788_wayformer_ledger_stage_b/records/relay_resume_s05.py | e82929abf2edeaa60edd5a82030665daff698f0b4b3ccac5e9808731eee7bbd6
C26 | sha | cl788_wayformer_ledger_stage_b/records/diagnose_s05_relay_lock.ps1 | 48b3cd003497c56e70cdd3525865f4061a7d9c94562fc2663bfdc572ae5a7f99
C27 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_PARALLEL.md | 0346f17b2cfd6ce4bfc3d407809949c4d742fe6ba2ebfdf2a53e314b3b23be6a
C28 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_R6.md | 631b702e975644a1ab9682d940281bbbcda4f0023035a50c08324c8096d6c85b
C29 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_PACKAGE_RAW.txt | 21bbcf025db924444fef2ed33fe7eea5eb2ff7200fd3e5cf927131ade7570fc7
C30 | sha | cl788_wayformer_ledger_stage_b/records/S05_DEPLOY_142_RAW.txt | 49d412aa376cf00831af8fef2da9e019bf8cfb626592b824159026a62dd52e5d
C31 | sha | cl788_wayformer_ledger_stage_b/records/S05_SCP_READBACK_RAW.txt | d8346aa5696976c93177d570dc0c1eee27a20e89d6b052f2e369b5c9bca3c7a1
```
