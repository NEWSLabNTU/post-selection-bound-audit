# WALK：留出受保护构建的正式运行，按将要运行的代码逐步走（243 作业 v4、241 作业 v4_r2）

Kind: supplement
Tier 2 - 判错的代价是正式构建在某一步停下或写出不能用的产物，丢的是时间与一次重跑；恢复途径：压缩包与共用地图都不改，243 与 241 的产物都能在新根目录重建；本件不读任何真值，不删任何文件。
Action: none
写于 2026-12-07 13:11，会话「留出线7b」。依据：负责人 23:17 要求出受保护构建的 WALK 与 EVIDENCE [C01]；本表按将要运行的生产代码写，代码与演练读数都按摘要绑定。[N01]

被走的代码（都在 `T5\cl999_heldout_protected_build_prep\exec_build\prod\`）：243 作业 `pb243_job_v4.sh` [C02]、243 启动模板 `launch_243_v2.sh.in` [C03]、241 作业 `pb241_job_v4_r2.sh` [C04]、241 启动模板 `launch_241_v3.sh.in` [C05]、计划生成 `pb_make_plan_v2.py` [C06]、资格核对复制件 `protected_eligibility_param_v1.py` [C07]、清单核对 `pb_listcheck.py` [C08]。[N01]

演练记录（开发集 3 段录制、55 个锚点）：243 v4 新建 #6206 [C09]，241 r3 #6207 [C10]，241 停点 #6208 [C11]，241 r4 新建（上限 80e9）#6234 [C12]。更早的 243 停点与续跑：#6177、#6178 [C13][C14]。[N01]

## 1 逐步走查

| 步 | 跑什么、在哪（文件:行） | 读什么 | 留给下一步的状态 | 能在哪里失败 | 失败时丢什么、怎么恢复 | 演练到了吗 |
|---|---|---|---|---|---|---|
| 0 | 本机：清单核对 `pb_listcheck.py` | 确认侧清单的字节、期望摘要文件、开发集清单首行 | 只有四行输出（摘要相等、表头相等、行数、判定） | 摘要、表头、行数任一不符 | 什么都没开始；停下报告 | 逻辑用 3 行开发集清单走过；真清单第一次用（无法事先演练） [C08][N02] |
| 1 | 本机：加密清单；243：在正式根 `transfer/` 生成密钥对 | 清单字节；243 只写 `transfer/` | 两份密文；私钥只在 243 | 密钥生成或加密失败 | 无；重做 | v3、v4 走过（#6205） [N02] |
| 2 | 243 启动 `launch_243_v2.sh.in` 新建模式：过滤自检、根目录只含 `transfer/`、写载荷、解密、核载荷摘要与 5 份 CL968 文件、脱离会话起作业 | 载荷、密文、243 上的 CL968 副本 | `inputs/`（含解出的清单）、`run/job.pid` | 自检不过、根目录不干净、解密失败、任一摘要不符 | 无，作业不启动 | #6206 走过 [C03][N02] |
| 3 | 作业 pre 段 `pb243_job_v4.sh:69–75` | /proc、系统版本、df | `run/pre.out`（主机、库版本、可用空间） | 可用空间低于 PB_MARGIN | 无 | 走过；正式取值见派发 [C02][N02] |
| 4 | list 段 :77–83 | `inputs/list.csv`、期望摘要（正式为 e0a2073f…）、开发集表头 | `list.out`、`list.done` | 同第 0 步 | 无，后面不开始 | 走过；N1–N3 被拒 [C02][N02] |
| 5 | overlap20 段 :85–91 | 12-05 目录下第 1、2 层的目录名（不开文件、不跟链接）与清单录制编号 | `overlap20.out`（只有整数） | 目录不可读或判定不过 | 无 | #6206 走过，含深度对照 C7b、C9–C11 [C02][N02] |
| 6 | allow 段 :93–99 | 清单每行所指压缩包的中央目录 | `allow/`（分片清单、录制清单、split 值） | 某录制 0 个分片，或分片数与 db_shards 不符 | 无，不写输出 | 走过；N4 被拒 [C02][N02] |
| 7 | extract 段 :101–119，逐录制 | 压缩包里获批录制的分片 | `dbroot/`、`extract/<k>.done` | 分片缺、大小不符；某录制有文件却无完成标记 | 已解出的保留；逐录制续跑；有残留即停，由操作者处置 | 走过；残留停点 #6178 [C02][N02] |
| 8 | maps 段 :121–134 | 共用地图树（带摘要快照） | 地图副本、快照 S0、S1 | 共用树变了、副本不等 | 副本保留；重做 | 走过 [C02][N02] |
| 9 | taskb 段 :136–145（Task B 复制件，录制数 = PB_ROWS） | 分片清单、清单、数据库 | `task_b/` | 录制集合或录制数不符 | 部分输出无完成标记即停 | 走过；N5、N6 被拒 [C02][N02] |
| 10 | taskd 段 :147–158（Task D 复制件，行数 = Task B 选出数） | Task B 输出、数据库 | `rows/rows.cbound.json` | 行数或逐锚点核对不符 | 同上 | 走过；N7 被拒 [C02][N02] |
| 11 | readers 段 :160–177：独立枚举器，再转换（PYTHONHASHSEED=0、地图副本） | 数据库、分片清单、转换清单、地图副本 | `enum/`、`out/`、读者回执 | 任一读者非零退出；清单字节在读取中被改 | 部分场景；没有回执。原地不能续跑，要在新根目录整链重来（压缩包不变） | 走过（55 个场景）；正式规模第一次跑 [C02][N02] |
| 12 | coverage 段 :179–187 | 转换清单与枚举器输出 | `coverage.out`、身份摘要 | 遗漏、多余、重复或次序不同 | 无 | 走过；N8 被拒 [C02][N02] |
| 13 | sums 段 :189–196 | `out/` | `scene_sums.txt` | 场景数不等于转换行数 | 无 | 走过 [C02][N02] |
| 14 | receipt243 段 :198–205 | 已有输出 | `receipt243.json`、`list_recording_ids.json` | 判定不过 | 无 | 走过 [C02][N02] |
| 15 | delchk 段 :207–214（只查不删） | 删除清单、读者回执、压缩包目录状态 | `delete_check.json`；删除 0 个 | 回执摘要与清单不符、路径越界 | 无 | 走过；N9 被拒 [C02][N02] |
| 16 | after 段 :216–224 | 共用地图树 | 快照 S2 | 共用树在作业期间变了 | 无 | 走过 [C02][N02] |
| 17 | 正式模式跳过 controls 段 :226 起 | — | — | — | — | 正式分支只比演练少这一段 [C02][N02] |
| 18 | 241 启动 `launch_241_v3.sh.in` 新建模式 | 载荷 | `inputs/`、`run/job.pid` | 根目录已存在；摘要不符 | 无 | r2–r4 走过 [C05][N02] |
| 19 | 241 pre 段 `pb241_job_v4_r2.sh:55–61` | /proc、df /home | `pre.out` | 低于 PB_MARGIN | 无 | 走过 [C04][N02] |
| 20 | pull 段 :63 起（rsync，243 侧 nice 与 ionice） | 243 正式根的场景、转换清单、摘要、243 回执 | `scenes/`、`from243/` | rsync 失败；摘要或文件数不符 | 部分文件即停；241 侧在新根目录重拉 | 走过（57 个文件） [C04][N02] |
| 21 | plan 段 :83–88（计划生成 v2，上限 PB_LIMIT_BYTES） | 转换清单、场景摘要、CL133 计划 | manifest 与两份计划 | 名字与摘要不符、键重复、上限参数缺或非法 | 无 | r4 走过；N17–N21 被拒 [C04][N02] |
| 22 | mcheck 段 :90–94 | manifest、清单录制编号、场景摘要 | `mcheck.out` | 清单外录制、摘要不符 | 无 | 走过；N14、N15 被拒 [C04][N02] |
| 23 | c0 段 :96–97 | CL133 代码 13 个文件 | `c0.out` | 任一摘要不符 | 无 | 每次都跑 [C04][N02] |
| 24 | builda、buildb :99–114（绑定写入器，单进程 CPU） | 场景、计划 | `h5/`、`h5_b/` | 写入器非零退出；超上限时写之前抛错，回执写 FAIL，退出 1 [C15][C16] | 部分 H5 无完成标记即停；241 侧新根目录重建 | 走过（55 个场景，各约 20 秒）；正式规模第一次跑 [C04][N02] |
| 25 | bytes 段 :116–128 | 两份 H5 目录 | `bytes.out` | 0.h5 或 provenance 不同 | 无；同机两遍不同即停，属于要报的事 | 走过；N10 被拒 [C04][N02] |
| 26 | elig 段 :130–145（复制件，参数为两遍相等的 0.h5 摘要） | 转换清单、场景摘要、场景、0.h5、243 身份摘要 | `safe/safe_keys.json`（只有 key 与 qualified）、`elig.out`（只有计数） | 两遍摘要不等；身份投影不符；位差不为 0 | 无投影 | r2–r4 走过；N11、N13 被拒 [C04][N02] |
| 27 | receipt 段 :147–153 | 已有输出与文件摘要 | `receipt/build_receipt_cl999b.json` | 字段缺 | 无 | 走过；N16 被拒 [C04][N02] |

[N02]

## 2 跨步的事

- **等待**：两台机器上的作业都脱离会话跑，作业里没有等待循环；读状态由执行方按派发约定的时点做，读状态只读、只打计数与判定。241 作业在 243 作业正常结束之后才启动。[N02]
- **花费之后才有的检查**：本构建不读真值，没有“花掉就收不回”的步骤；最贵的是 243 的转换（第 11 步）。它失败时丢的是时间。[N02]
- **共用资源**：243 `/mnt/disk1`（压缩包与共用地图只读，作业里有快照核对）；241 `/home`；两台的 CPU 与别人共用；GPU 不用。50 GB 占用上限负责人已取消 [C17]。[N02]
- **没在正式规模演练过的**：第 11 步与第 24 步的时长和占用（演练只有 55 个场景）；写入器上限 80e9 是按第 8 项规划估计留的余量 [C18]。这两步失败都能在新根目录重来，不影响已核的东西。[N02]
- **演练与正式的差别**：正式只是跳过 controls 段、模式字段写 production、清单换成真清单、根目录换成正式根。[N02]

```claims
C01 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "② 出受保护构建的 WALK 和 EVIDENCE"
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243_v2.sh.in | 4886ccaf6ac65d4871a2cdbb8d5d53c3035a57a9dfb43809f9aa5a10acaabff3
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v3.sh.in | eca59c11559ab8ad19f5d1816e0d7cbe23c5c46206615d36d62a51c1f39a8a2e
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | c998d7c4900bb32054a6ab736c41a3b5d7d8a634908c97590ff9df60a72880ca
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_listcheck.py | f14d293fd3f92e0c88c8541d32a2d9468795cb97720d06419ad3f9f5dc70a6f7
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 176 | contains "controls PASS 23 FAIL 0"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 166 | contains "controls PASS 8 FAIL 0"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 97 | contains "partial_elig:"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 178 | contains "controls PASS 16 FAIL 0"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6177_10.4.42.243\stdout.txt | 59 | contains "list skipped (done)"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6178_10.4.42.243\stdout.txt | 54 | contains "interrupted extraction"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 103 | contains "raise RuntimeError('H5 logical ceiling reached"
C16 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 125 | contains "'h5_limit_bytes': plan['limit_bytes']"
C17 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 11 | contains "50 GB 上限按我刚才的决定取消"
C18 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 20 | contains "约 41.4 GB"
N01 | nocode | scope and bound files of the walk
N02 | nocode | the walk table and cross-step notes, each row read from the bound job files at the stated lines and matched to the bound rehearsal records
```
