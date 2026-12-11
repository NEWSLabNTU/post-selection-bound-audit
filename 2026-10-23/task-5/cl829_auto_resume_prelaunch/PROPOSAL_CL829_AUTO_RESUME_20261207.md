# CL829 MTR WOMD 241 seed 20261006 服务器端自动续跑程序：方案 r1

Tier 2 - 若自动续跑与手工续跑不一致或该停不停，会把错误的检查点或配置交给正式训练、重复已计入的 epoch 或多占 GPU1；补救：签字前不部署，部署后任何不符即停并留记录，由人工按现行办法续跑。
Action: none

本方案写于 2026-12-07 01:42，只准备、未部署：部署脚本从未发送 [N01]，241 上与本包有关的连接只有一次只读回放 #6202 [C18]。用户要求原话：“另请准备（只准备、不启动）：一个服务器端自动续跑程序的方案，续跑步骤与你手工续跑完全相同” [C01]；“并给出它自己停下的条件（例如同一轮连续失败若干次、检查点缺失或校验不符即停，不再续）” [C02]；“按二级启动交 WALK/EVIDENCE 与验收计划，经审查（4）与统筹把关后交负责人签；签前不部署” [C03]。同一条消息还要求 06 照现行办法：“断了就从最新已发布检查点续为新尝试，不重跑” [C04]。

交付物：本方案、真实运行走查 [C05]、会消失的证据清单 [C06]、验收计划 [C07]、监督程序 [C08]、部署脚本 [C09]、只读状态脚本 [C10]、PC 指针同步脚本 [C11]、打包脚本 [C12] 及其构建记录 [C13]、部署用初始状态 [C14]。

## 1 做法：与手工续跑一步一步对应

| 手工续跑（a0010→a0011→a0012） | 监督程序（auto_resume_s06.py） |
|---|---|
| 读失败事实（#6179 的读回） | gather_failure，:232-302 [C08] |
| make_recovery12.py 与 make_launch12.py 以同时替换、长键优先改写上一轮文件 | adapt 与 render_first、render_second，:181-184、:397-421，映射逐项照搬 [C08] |
| 发送 stage 脚本：落控制目录、跑 prepare_resume{n}.py、取回七份文档 | 运行渲染的 stage 脚本，:633 [C08] |
| check_prepared12.py 核七份文档 | check_documents，:458-509 [C08] |
| 发送 launch_verify：提交有限驱动并在 700 秒内回读 | 运行渲染的 launch_verify，:657 [C08] |
| update_pointer_a0012.py 改指针，写启动记录 | 写 records/RESUME_a{n}.json 并原子替换 CURRENT.json，:690-746 [C08] |

用户列出的六项分别落在：最新已发布检查点——run_failed 的 last_complete_checkpoint 须等于 RUN_LINEAGE 末行与最后一次 nas_archive_complete，副本大小与张量摘要相同，且没有下一 epoch 文件（:249-282）[C08]。新尝试编号——k+1，四个根事先都不存在（:605-608）[C08]。父链与配置校验——七份文档只在白名单字段变化，parent_roots 追加失败根及其 lineage 摘要，收据的续跑来源与绑定逐项核对（:445-509）[C08]。RNG 恢复——verify 脚本原样断言 rng_restored，监督程序再要求回读中有 rng_restored 与 parent_chain_verified，首步在 epoch e+1 且 global_step 等于续跑点（:680-687）[C08]。实时指针更新——每次提交后原子替换服务器 CURRENT.json（:726-746）[C08]；PC 指针在下一次状态读回后由同步脚本更新 [C11]。每次续跑落记录——独占创建的记录、追加的日志与 attempts/a{n} 下全部文件及其摘要（:692-705）[C08]。

## 2 自停条件

停下即写 STOPPED.json、记日志、把 heartbeat 写成 stopped，然后进程退出；不重试、不发信号、不删文件、不碰训练（:806-812）[C08]。停下之后由人工按现行办法续跑。

| 类别 | 条件（停止理由） | 代码 | 演练用例 |
|---|---|---|---|
| 操作员 | 状态目录里出现 STOP 文件（operator_stop；stage 之后为 operator_stop_after_stage） | :562、:622、:653、:721 [C08] | F01、F35、F36 [C15] |
| 结束 | 驱动正常结束（completed）；serial_exit 不是 seed 06 的 preserve，包括 07、08 的失败（serial_exit_outside_scope） | :577-580 [C08] | F03、F04 [C15] |
| 进程 | 驱动消失却没有 serial_exit（driver_gone_without_serial_exit）；serial_exit 后 180 秒进程仍在（processes_alive_after_serial_exit） | :572-574、:597-599 [C08] | F02、F05 [C15] |
| 次数 | 同一轮再失败、没有新的已发布检查点，第一次即停（no_new_published_checkpoint）；自动续跑满 6 次（auto_resume_budget_exhausted）；失败发生在第 40 个 epoch 完成之后（failure_after_final_epoch） | :253-256、:581-582 [C08] | F08、F34、F38 [C15] |
| 失败性质 | 子进程退出码不是 1；native run 或 run_failed 不止一个；不是 AcceleratorError 启动超时（failure_type_outside_scope） | :237-250 [C08] | F06、F07 [C15] |
| 检查点缺失或校验不符 | RUN_LINEAGE 末行不符；NAS 归档不是一次完成；检查点或其摘要旁文件缺失；副本或其摘要旁文件缺失；副本大小或张量摘要不同；下一 epoch 文件已存在；包、收据、驱动绑定不符 | :257-292 [C08] | F09–F16 [C15] |
| 渲染 | 模板摘要不符；序号用尽；长十六进制摘要被改坏；改动行与参考不同；映射键不在模板中；stage 的 files 行不是一行 | :366-401、:543 [C08] | F18 [C15]；MF2–MF6 [C16] |
| 资源 | 可用空间不大于 50 GiB；GPU1 身份不符；GPU1 在 6 小时内未达到 22528 MiB；stage 前仍有本任务进程 | :618-630、:715-720 [C08] | F19–F23 [C15] |
| 执行 | stage 失败或 900 秒未结束；收据行、落盘驱动或 prepare 与渲染不符；文档核对不符；未提交；提交后回读不符（先写记录与指针再停） | :633-707 [C08] | F24–F32 [C15] |
| 其他 | 任何意外异常（supervisor_error）；同一状态目录第二次启动被拒 | :800-809 [C08] | F37、F33 [C15] |

关于用户举例的“同一轮连续失败若干次”：本方案取第一次即停——每次自动续跑都要求失败尝试发布了比上次续跑点更新的检查点，没有进展就停，不在同一个检查点上再续（:253-254）[C08]。因此 seed 06 剩下的自动续跑次数本身有上界：续跑点从 epoch 27 起 [C19]，每次至少前进一个 epoch，第 40 个 epoch 之后的失败即停 [C08]，最多 12 次；6 次上限是另加的第二道界（第 7 节 Q3）。

NAS 归档只接受一次完成（attempts 为 1），沿用手工读回 #6179 时的判断 [C17]；归档重试过的检查点不由程序判断，停下交人工（第 7 节 Q2 一并裁定）。

## 3 范围

只处理 seed 20261006：preserve 文本与全部路径都是 seed 06 的（:52、:236）[C08]。07、08 的首次续跑须先由人工做一次，才有模板；本方案不覆盖。seed 06 完成后，驱动在同一尝试里接着跑 07、08，此时没有 serial_exit，监督程序继续只读观察直到驱动结束，07 或 08 失败即停 [C05]。建议：状态读回看到 seed 06 完成后，放一个 STOP 文件让它结束。

部署依赖 a0012：部署脚本断言 fr12 的驱动仍在、没有 serial_exit（deploy:15-19）[C09]。若 a0012 在签字前断掉，照用户要求人工续为 a0013 [C04]，本包须以 a0013 为起点重建为 r2 并重做演练后才能部署。seed 06 共 40 个 epoch [C20]，a0012 从 epoch 27 续起 [C19]，最多还剩 13 个 epoch；本包没有重新估算剩余时间。

## 4 部署、停止、状态、PC 指针

部署：以 ssh_log.py 一次连接发送部署脚本，字节不改；该次调用记录的 request_sha256 必须等于签字所列摘要 [C09]。脚本里 release 字段是字面值 FILLED_AFTER_SIGNATURE，签字以请求摘要绑定，不重建脚本（第 7 节 Q6）。脚本只写状态目录，以脱离会话方式启动监督程序，90 秒后读回 heartbeat、lock、STOPPED 与日志 [C05]。ssh_log 超时设为不少于 300 秒。

停止：一次连接在状态目录建 STOP 文件。监督程序在观察的每一分钟、GPU 等待的每一轮、准入之后和 stage 之后检查它，不打断正在运行的 stage 或 launch 脚本，不需要任何信号 [C08]。

状态：只读状态脚本一次连接读出监督程序状态、服务器指针、日志尾部与当前尝试进度 [C10]，频率与现在相同（按需或在一个 epoch 应结束时），不增加 SSH 次数。会话授权第 25 行“连续多次SSH等操作容易被台大计算机中心的防火墙识别导致SSH超时” [C21]：监督程序在服务器上运行，自动续跑本身不再需要 SSH。

PC 指针：状态读回后运行同步脚本，先存 PC 指针的字节副本再更新 [C11]。监督程序不发任何通知；两次状态读回之间 PC 指针落后于服务器指针。

## 5 签字须一并处理的现行约束

会话授权第 7 行写明“No new monitors, protection framework, unrelated tests or S1 reruns.” [C22]：监督程序是新的服务器端监视程序，并会以人工 launch 脚本提交有限驱动；签字须写明对 seed 06 的例外。交接文件第 15 行写明“No autonomous training restart loop has been added” [C23]：部署后这句不再成立，须另写一份新的交接说明 [C06]。负责人 12-06 17:18 裁定“不动 run_three_seeds_nas.py，不对 1693931 或 1693936 发任何信号” [C24]：监督程序没有任何发信号的代码路径 [C25]；驱动副本只在包与工作根两行随尝试号改变，与每次人工续跑相同 [C08]。会话授权第 17 行“如果GPU1上剩余显存不够那就GPU0” [C26]：程序只用 GPU1，改投 GPU0 仍由人工决定（第 7 节 Q4）。会话授权第 23 行“S1 补充与最终启动审查由审查（4）接续处理。” [C27]：本包交审查（4）与统筹。

## 6 演练与证据

渲染演练 RESULT FAIL 9/10 [C16]。R1（11→12）六份文件逐字节相同，stage 去掉 ps 一行后相同 [C16]。R2（10→11）只有 stage 不同：人工 a0011 的 stage 比 a0010 多了 uptime、df、ps、空间断言与 END 一行，是手工加的，不是映射缺陷；期望值没有改 [C16]。R3 前向渲染 12→13 通过，MF1–MF6 通过 [C16]。

静态扫描 RESULT PASS：监督程序没有 kill、terminate、unlink、rmtree、rename 等调用，两个变体都被标出，三份部署目录脚本对包装器拒绝规则全部为空 [C25]。

整环演练 RESULT PASS，40 个用例 [C15]。用例 A 由监督程序复现 11→12：采集的 a0011 事实等于由 #6181 与 #6179 构建的值，渲染文件等于手工文件，第一轮后的服务器指针与手工指针在 12 个字段上相同 [C15]。

241 只读回放 #6202：判读 RESULT PASS 21/21 [C28]；同一输出改一个字段后判读 RESULT FAIL 20/21 [C29]。回放时 a0012 驱动在、没有 serial_exit [C18][C28]。最终构建与 build_r1 逐字节相同 [C13]。

## 7 待裁定

Q1 R2 stage 的 FAIL 如何处置。我的决定：保留 FAIL 记录，不放宽。生产模板是 a0012 的 stage，R1 去掉 ps 行后逐字节相同，241 回放也只差 ps 一行 [C16][C28]，所以 a0013 的 stage 会沿用 a0012 的形状。风险：若 a0012 的 stage 里还有 R1 没发现的手工改动，a0013 会照抄；改变看法的情形是审查发现这类改动。替代：把 a0011 的手工加行写成映射规则，让 R2 也逐字节相同——那会让程序比手工多做事，我不建议。

Q2 零进展失败与 NAS 归档重试。我的决定：第一次零进展失败即停，归档不是一次完成即停。理由：两种情形都说明这次失败和前五次不同，人工跟进代价小。风险：夜里一次早停会让 GPU1 空到有人读状态。替代：允许在同一检查点再续一次，须改代码为 r2 并重做演练。

Q3 自动续跑次数上限 6。我的决定：保留。理由：进展规则已把 seed 06 的次数限在 12 次以内 [C08][C19]，6 次是另加的界，比到目前为止 seed 06 的五次中断多一次 [C30]；这是判断，没有推导。替代：去掉上限，只靠进展规则。

Q4 GPU1 等待最长 6 小时。我的决定：保留；驱动自身无限等待，监督程序在 stage 之前最多等 6 小时，超时即停交人工，以便人工决定是否改投 GPU0 [C08][C26]。这也是判断，没有推导。替代：沿用驱动的无限等待。

Q5 部署时机与覆盖范围。我的决定：签字时若 a0012 仍在训练 seed 06，就部署；若 a0012 已断，人工续 a0013 后重建 r2；若 seed 06 已完成，不部署。07、08 不在本方案内。

Q6 签字绑定方式。我的决定：签字列出部署脚本摘要，发送时核对 ssh_log 记录的请求摘要，不把签字编号写进脚本 [C09]。替代：签字后把编号写入 release 字段重建为 r2，摘要随之改变，须重新审查。

Q7 主机探针。走查结论是：监督程序语境下的 stage、提交、241 上的记录写入与 07、08 期间的长期观察在首次花费之后且未演练 [C05]。我的决定：建议在部署前用临时状态目录在 241 上跑一次主机探针（只写临时目录），覆盖 Host.card、Host.disk_free、Host.task_processes、Host.run_bash 与文件写入；探针尚未编写，待审查意见。替代：不加探针，以部署后 90 秒读回与第一次真实续跑的记录为准，任何失败都在提交前停下或在提交后留记录。

## 8 自查披露

演练期间我用过一次内联 python -c 查看 serial_launch 的键名与 prepare 的打印行，违反了不用内联 python 检查的规定；它只读、不影响任何结果 [N02]。show_loop_results_r1.py 写于验收计划之后，只是读取整环结果的辅助工具，不是计划中的检查 [C31]。验收计划的摘要在任何检查脚本首次运行之前记录，闸门回执为 PASS [C07][C32]。

```claims
C01 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "另请准备（只准备、不启动）：一个服务器端自动续跑程序的方案，续跑步骤与你手工续跑完全相同"
C02 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "并给出它自己停下的条件（例如同一轮连续失败若干次、检查点缺失或校验不符即停，不再续）"
C03 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "按二级启动交 WALK/EVIDENCE 与验收计划，经审查（4）与统筹把关后交负责人签；签前不部署"
C04 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 5 | contains "断了就从最新已发布检查点续为新尝试，不重跑"
C05 | sha | T5\cl829_auto_resume_prelaunch\WALK_CL829_AUTO_RESUME_20261207.md | 50205c37a629991c876e3119e8535402c7bab23d8d6cc8182114407fcb67a6d7
C06 | sha | T5\cl829_auto_resume_prelaunch\EVIDENCE_CL829_AUTO_RESUME_20261207.md | 47476e086a130dc25d05b7364782ed897d95d2d4450a6bf0050b30ffdaf3211f
C07 | sha | T5\cl829_auto_resume_prelaunch\ACCEPTANCE_PLAN_CL829_AUTO_RESUME_r1.md | 9aca34ef539fbeb3d4fbd0f05e6ba5df9a1891dee8a6dfffe8545c601a9225f7
C08 | sha | T5\cl829_auto_resume_prelaunch\code\auto_resume_s06.py | 1cad45afc4d6ba51d539e9b5d15c9d8d6f65d1208b7a9b69cbef654bc9f70f48
C09 | sha | T5\cl829_auto_resume_prelaunch\deploy\deploy_auto_resume_r1.sh | ff10d9ed554c6f9548f708d9e936a9fb2917bad154e1208175984b10cb24eae3
C10 | sha | T5\cl829_auto_resume_prelaunch\deploy\status_auto_resume_r1.sh | d5874bea0dd76665ad332fbb589422cf6382cc928ffddbae0d2cee111b8a426b
C11 | sha | T5\cl829_auto_resume_prelaunch\code\sync_pc_pointer.py | 4c6b7644cd7981cf6692f06d61a19dc1c1d53b6cf8e59901fdf9a9600de6a90c
C12 | sha | T5\cl829_auto_resume_prelaunch\code\build_package.py | 5ff065cd4b4887531b9bb5b0e795fb144cb8daaf59fd654aa3811d47858703e6
C13 | sha | T5\cl829_auto_resume_prelaunch\out\BUILD_RECORD_r1.json | ba30fbf595fe8b46b0ed43dfec5fea7d1133111a4e06f7f19fa55f4eebe8e8fc
C14 | sha | T5\cl829_auto_resume_prelaunch\out\INIT_production_a0012.json | 8da4056d992f860e49f9658b9d8fd5d8cfa80e0c2dbed6c84dae0d0450789096
C15 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\loop_stdout.txt | a8326b7a7033383b2735f398207203d1bc38a02bde0b63ee438f19fe0b8eddac
C16 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\render_stdout.txt | c9931e842941237446b7a3cc0742108cead22b69fe5d6bddbc40e9ea45e78aa2
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6179_10.4.42.241\stdout.txt | c73b8e4a0652c37cf5f2b385fb4ca712baaa3a715e17296630d7d298f21efc10
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6202_10.4.42.241\stdout.txt | 0e10b89ff94fda6cdcc39ae2f6c4d51743d77164a50d3d134485b2ef28e8d0bb
C19 | ruling | T5\cl829_mtr_formal_training_entry\exec\CURRENT_WOMD_241_NAS.json | 67 | contains "last_complete_epoch": 27"
C20 | ruling | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "epoch40"
C21 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 25 | contains "连续多次SSH等操作容易被台大计算机中心的防火墙识别导致SSH超时"
C22 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 7 | contains "No new monitors, protection framework, unrelated tests or S1 reruns."
C23 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 15 | contains "No autonomous training restart loop has been added"
C24 | ruling | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "不动 run_three_seeds_nas.py，不对 1693931 或 1693936 发任何信号"
C25 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\scan_stdout.txt | 9d28971f8c182583003e4d91bf860d6d89b0e87c8109b906ccffba137f1e1bfc
C26 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 17 | contains "如果GPU1上剩余显存不够那就GPU0"
C27 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 23 | contains "S1 补充与最终启动审查由审查（4）接续处理。"
C28 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\DRYRUN_6202_READ_1.txt | 320a10df151d73d6d66ee843257ffebba36188b640c0a99c4c6152dd3502c81e
C29 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\DRYRUN_6202_READ_MUTATED_1.txt | 1e613bbd6e960b1942ff7151d402d1719aa882081010b1c4d7b5866625551bfa
C30 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\prepare_resume12.py | 64 | contains "Fifth CUDA launch-timeout interruption"
C31 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\show_loop_results_r1.py | caeeb62129d63d1bd99ff0b731114fde9a43fe77564b57bcfebc880399c97a47
C32 | sha | T5\cl829_auto_resume_prelaunch\CLAIMS_ACCEPTANCE_PLAN_CL829_AUTO_RESUME_r1_2.txt | 9912949c1e8aa66ddba0611dde42e724df35514ab3d34ecf3be28c73a83dd94a
N01 | nocode | 部署脚本未发送：本会话从未以 ssh_log.py 发送它，ssh_log 索引中没有请求摘要为 ff10d9ed 的记录。
N02 | nocode | 本人对演练过程的披露，不陈述代码行为。
```
