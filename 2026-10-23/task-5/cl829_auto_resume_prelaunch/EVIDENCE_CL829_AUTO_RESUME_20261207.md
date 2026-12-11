# CL829 MTR WOMD 241 seed 20261006 自动续跑监督程序：会消失的证据清单 r1

Tier 2 - 若部署后某项续跑证据没有落下，事后无法证明自动续跑与手工相同、从最新已发布检查点续起、RNG 已恢复；补救：签字前补齐写入点，部署后任何写入失败即停，由人工按现行办法续跑并补记录。
Action: none

本清单写于 2026-12-07 01:40，对应的走查见 [C01]，验收计划见 [C02]。每行的“写入者”取自将要运行的代码：监督程序 [C03]、部署脚本 [C04]、作为模板的人工 a0012 stage 与 launch_verify 脚本 [C05][C06]、PC 指针同步脚本 [C07]。状态目录指 /home/thsxw/mtr_formal_241/auto_resume_s06，attempts/a{n} 是其下每轮续跑的子目录。

## 清单

| # | 需要者 | 证据 | 写入者（条件） | 只存在于 | 比对方式与时间 | 状态 [N01] |
|---|---|---|---|---|---|---|
| E01 | 用户条款“最新已发布检查点、新尝试编号、父链与配置校验、RNG 恢复、实时指针更新、每次续跑落记录” [C08] | records/RESUME_a{n}.json：resumed_from（run_id、完成 epoch、global_step、检查点路径与摘要、RUN_LINEAGE 末行、nas_archive、失败信息、最后一步）、previous_failure、binding、files、documents、card_at_admission、submitted、verification、problems、readback | auto_resume_s06.py:690-701，提交之后执行，回读通过或不通过都写 [C03] | 提交之后；失败尝试的源文件留在 241，不删 | 审查时对照失败尝试的 RUN_LINEAGE 与 run_events；状态读回 | 由运行保留 |
| E02 | 同上：“新尝试编号” | 新尝试 id 与四个根路径；日志 resumed 或 launched_verification_failed 事件 | :605-608 先确认四个根不存在；:701、:704 写记录与日志 [C03] | 长期 | 状态读回 | 由运行保留 |
| E03 | 同上：“父链与配置校验” | 七份新包文档的 base64 与摘要（CL829_CUDA_FILES 行），在 attempts/a{n}/stage_stdout.txt；记录中的 documents 摘要；新包 evo_nas_cuda_recovery{n} 本身 | stage12:33-37 打印 [C05]，经 :633 写入文件；:509、:694 写摘要 [C03]；核对失败时 STOPPED 的 problems 列出前 40 项（:508） | stage 时刻；新包长期留在 241 | check_documents 白名单与 parent_roots 规则（:458-509），stage 之后立即 | 由运行保留 |
| E04 | 同上：“RNG 恢复” | 回读中的 recovery_events（含 rng_restored 及其 at_completed_epoch、parent_chain_verified）、首步 epoch 与 global_step；新尝试 run_events.jsonl | lv12:64-66、lv12:74 断言与打印 [C06]，经 :657 写入 attempts/a{n}/launch_stdout.txt；:686-687 再核，:699 写入记录 [C03]；run_events 由训练写 | 回读时刻；run_events 长期 | 回读段断言，提交后 700 秒内 | 由运行保留 |
| E05 | 同上：“实时指针更新” | 服务器 CURRENT.json 当前值（活动尝试、训练与驱动 pid、start_ticks、绑定摘要、最新完成检查点、历史尝试、状态、记录路径） | :702、:726-746 原子替换，提交之后执行 [C03] | 当前值长期；旧值不保留字节 | 状态读回 status_auto_resume_r1.sh [C09] | 当前值由运行保留；服务器指针旧值只能由 INIT.json 与各轮记录重建，没有条款要求旧值字节 |
| E06 | 同上：PC 指针 | PC 上 CURRENT_WOMD_241_NAS.json 的新值、更新前的字节副本、POINTER_SYNC 说明（前后摘要与改动字段） | sync_pc_pointer.py:41-43 先存副本，:55 写新值，:58-63 写说明，仅在状态读回显示服务器指针已指向新尝试时执行 [C07] | 每次状态读回之后 | 人工对照保存的状态输出 | 状态读回后由同步脚本保留；两次读回之间 PC 指针落后于服务器 |
| E07 | 同上：“每次续跑落记录” | log.jsonl 事件序列（supervisor_start、failure_seen、failure_facts、stage_start、launch_start、resumed 或 launched_verification_failed、supervisor_stopped） | :527-530 追加并 fsync [C03] | 长期 | 状态读回最近 30 行 | 由运行保留 |
| E08 | 用户条款“给出它自己停下的条件” [C10] | STOPPED.json（reason、details）；日志 supervisor_stopped；heartbeat 的 stopped | :806-812，任何 Stop 或意外异常 [C03] | 停止时刻 | 状态读回 | 由运行保留；若 INIT 不可读或 /proc 读失败发生在 lock 之前，没有 STOPPED，只有 supervisor_stderr.txt（部署读回可见） |
| E09 | 会话授权第 18 行“正常报告同期 GPU、CPU 和 I/O 读数就行” [C11] | stage 与 launch 时的 nvidia-smi、vmstat、uptime、df、内存读数、训练进程 io 与 TMPDIR | stage12:3-8、stage12:26 [C05]；lv12:73、lv12:83-85 [C06]；经 :633、:657 写入 attempts/a{n} 的 stdout 文件 | stage 与回读时刻 | 人工读取 | 启动时由脚本采集 |
| E10 | 会话授权第 19 行“需要恢复计算时沿用原运行身份及既有恢复流程。” [C12] | 每轮渲染文件及其摘要、PREPARE_DIFF、模板摘要核对 | :611-617、:650-652 写文件，:692 记录摘要，:543 核模板摘要 [C03] | 长期 | 部署前已由渲染演练 R1、R3 与 241 只读回放比对 [C13][C14] | 由运行保留 |
| E11 | 判断监督程序加载的是签字字节 | deploy_record.json 的各文件摘要；PC 上 ssh_log 输出中的 CL829_AUTO_DEPLOYED 行；supervisor_start 日志中的 INIT 摘要 | deploy:26 写前核摘要，deploy:30-32 写记录并打印 [C04]；:560 记 INIT 摘要 [C03] | 部署时刻 | 部署读回与签字摘要对照 | 部署时由部署脚本采集 |
| E12 | 监督程序进程身份 | lock.json（pid、start_ticks、boot_id） | :548-551 [C03] | 启动时刻 | 状态读回 supervisor_alive | 启动时采集 |
| E13 | 准入时的卡与磁盘 | 记录 card_at_admission；日志 stage_start 的 card 与 disk_free_bytes | :621、:632、:694 [C03] | 准入时刻 | 人工读取 | 启动时采集 |
| E14 | 新训练进程身份 | submitted（驱动 pid）、回读 launch（训练 pid 与 start_ticks）、指针 active_training_pid 与 start_ticks | lv12:27-29 [C06]；:668、:697、:733-734 [C03] | 提交与回读时刻 | 状态读回 child_alive | 启动时采集 |
| E15 | stage 与 launch 的错误输出 | attempts/a{n}/stage_stderr.txt、launch_stderr.txt | :148 独占创建 [C03] | 运行时刻 | 人工读取 | 由运行保留 |
| E16 | 负责人 12-06 17:18 裁定“不动 run_three_seeds_nas.py，不对 1693931 或 1693936 发任何信号” [C15] | 监督程序没有发信号、删除或改名的代码路径；部署目录脚本不含包装器拒绝的命令 | 静态扫描输出 [C16]；运行时无对应写入者 | 部署前 | scan_static_r1.py，部署前一次 | 由扫描输出保留；运行时“未发信号”无直接记录，以代码无此路径为证 |
| E17 | 负责人 12-06 17:18 裁定中“用 06 的 epoch40 权重”的吞吐量实测 [C17] | seed 06 第 40 个 epoch 的检查点 | 训练进程写；监督程序不写不删，失败发生在第 40 个 epoch 完成之后即停（:255-256）[C03] | 长期 | 实测任务届时核对 | 由训练保留 |
| E18 | 交接文件第 15 行“No autonomous training restart loop has been added” [C18] | 一份新的交接说明，写明部署时间、部署记录与状态目录 | 运行不写；部署后由操作员另写新文件 | 部署之后 | 统筹 | 运行不产生；部署后须另写 |
| E19 | 部署与每次状态读回的原始输出 | PC 上 ssh_log 的 N_10.4.42.241 目录（请求、stdout、stderr、meta） | ssh_log.py 每次调用 | 调用时刻 | 请求摘要对照签字摘要 | 由包装器保留 |
| E20 | heartbeat 历史 | 每分钟替换的 heartbeat.json | :522-525 原子替换 [C03] | 只有最新一份 | — | 不保留历史；没有条款需要，时间线由 log.jsonl 提供 |

## 演练外的外部模块

stage 运行的 prepare_resume{n}.py 会调用既有 entry 资格检查（resolve、check_flow、check_options、qualify_row）。本包没有读这些模块，也没有在替身中模拟；它们的证据是人工 a0012 的 stage 在 #6181 用字节相同的 prepare 实际跑通 [C19][C20]。部署后 a{n} 的资格检查第一次运行时，其输出完整写入 attempts/a{n}/stage_stdout.txt（E03）。

## 写入顺序与失败代价

提交之后的写入顺序是记录（:701）、指针（:702）、日志（:704）[C03]。记录写失败会转为 supervisor_error 停：训练继续跑，指针未更新，launch_stdout.txt 已在状态目录里，人工可据此补记录与指针。指针写失败同理。没有一项写入的失败会停掉或改动训练。

```claims
C01 | sha | T5\cl829_auto_resume_prelaunch\WALK_CL829_AUTO_RESUME_20261207.md | 50205c37a629991c876e3119e8535402c7bab23d8d6cc8182114407fcb67a6d7
C02 | sha | T5\cl829_auto_resume_prelaunch\ACCEPTANCE_PLAN_CL829_AUTO_RESUME_r1.md | 9aca34ef539fbeb3d4fbd0f05e6ba5df9a1891dee8a6dfffe8545c601a9225f7
C03 | sha | T5\cl829_auto_resume_prelaunch\code\auto_resume_s06.py | 1cad45afc4d6ba51d539e9b5d15c9d8d6f65d1208b7a9b69cbef654bc9f70f48
C04 | sha | T5\cl829_auto_resume_prelaunch\deploy\deploy_auto_resume_r1.sh | ff10d9ed554c6f9548f708d9e936a9fb2917bad154e1208175984b10cb24eae3
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\stage_and_prepare12.sh | 31920c324ed3b06a5c5458a356526bcaab7a8a2973428213c75e7eedd0b5483c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\launch_verify12.sh | 04c2cd8a5ef32d17e0a7f928d5810913d2bd2b9904b6c6395c9bc18aec990033
C07 | sha | T5\cl829_auto_resume_prelaunch\code\sync_pc_pointer.py | 4c6b7644cd7981cf6692f06d61a19dc1c1d53b6cf8e59901fdf9a9600de6a90c
C08 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "最新已发布检查点、新尝试编号、父链与配置校验、RNG 恢复、实时指针更新、每次续跑落记录"
C09 | sha | T5\cl829_auto_resume_prelaunch\deploy\status_auto_resume_r1.sh | d5874bea0dd76665ad332fbb589422cf6382cc928ffddbae0d2cee111b8a426b
C10 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "给出它自己停下的条件"
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 18 | contains "正常报告同期 GPU、CPU 和 I/O 读数就行"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 19 | contains "需要恢复计算时沿用原运行身份及既有恢复流程。"
C13 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\render_stdout.txt | c9931e842941237446b7a3cc0742108cead22b69fe5d6bddbc40e9ea45e78aa2
C14 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\DRYRUN_6202_READ_1.txt | 320a10df151d73d6d66ee843257ffebba36188b640c0a99c4c6152dd3502c81e
C15 | ruling | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "不动 run_three_seeds_nas.py，不对 1693931 或 1693936 发任何信号"
C16 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\scan_stdout.txt | 9d28971f8c182583003e4d91bf860d6d89b0e87c8109b906ccffba137f1e1bfc
C17 | ruling | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "用 06 的 epoch40 权重"
C18 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 15 | contains "No autonomous training restart loop has been added"
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6181_10.4.42.241\stdout.txt | dc27ef7f04262d65feaaa3298af1274c9a9b162b0dcc741ded59f1235a1f75ba
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\prepare_resume12.py | 400fc46c2bee684f133b306176fe99edece8c9e86d5104cbd8cf333312a21a5a
N01 | nocode | 表头只说明各列的含义，不陈述代码行为。
```
