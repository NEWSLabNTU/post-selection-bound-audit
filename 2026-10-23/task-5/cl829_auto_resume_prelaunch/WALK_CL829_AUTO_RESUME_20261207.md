# CL829 MTR WOMD 241 seed 20261006 自动续跑监督程序：真实运行走查 r1

Tier 2 - 若部署后监督程序与手工续跑不一致或该停不停，会把错误的检查点或配置交给正式训练、重复已计入的 epoch 或多占 GPU1；补救：任何不符即停并留记录，由人工按现行办法续跑；签字前不发送部署脚本。
Action: launch T5\cl829_auto_resume_prelaunch\deploy\deploy_auto_resume_r1.sh

本走查写于 2026-12-07 01:38。它按真实顺序列出签字后要发送的部署 [C01] 及其后监督程序 [C02] 的每一步；部署脚本尚未发送 [N02]。用户要求续跑步骤与手工相同 [C16]，签前不部署 [C15]。读的是将要运行的代码：部署载荷里的监督程序与 code\auto_resume_s06.py 字节相同 [C03]，stage 与 launch_verify 的模板是人工 a0012 实际运行过的脚本 [C04][C05]，驱动是 a0012 的副本 [C06]。验收计划见 [C14]。

进程布局：PC 上 ssh_log.py 发起一次连接；241 上部署 SSH 会话的 bash 运行部署段 python，后者以 start_new_session、空 stdin、输出写入状态目录、cwd /home/thsxw 启动监督程序，90 秒后读回并退出，SSH 会话随之结束。监督程序每次续跑先后启动两个 bash 子进程：stage 脚本（其 python 段再以 subprocess.run 运行 prepare_resume{n}.py），以及 launch_verify 脚本（其提交段以 start_new_session 启动有限驱动，驱动再起训练子进程）。监督程序不改环境变量、模块路径或工作目录；两个 bash 子进程继承的是部署 SSH 会话的环境，和手工续跑时 SSH 会话的环境同类，但这一继承在 241 上没有演练过 [C01][C02][C04][C05]。

## 走查表

| # | 步骤（进程，file:line） | 输入 | 留给下一步的状态 | 此处可能失败 | 失败后果 | 演练覆盖 |
|---|---|---|---|---|---|---|
| W01 | PC：ssh_log.py 发送 deploy_auto_resume_r1.sh，一次连接，超时设为不少于 300 秒 | 部署脚本字节，本包冻结 [C01] | ssh_log 记录 N_10.4.42.241，其 request_sha256 必须等于 ff10d9ed | 网络中断；包装器拒绝 | 241 无写入；重发前先读状态，W02 的断言防止重复部署 | 包装器 DENY/RM 正则作用于原始字节与解码载荷，结果为空 [C07]；发送本身未演练 |
| W02 | 241 部署段（deploy:4-6 读数，deploy:13-23 断言）：状态目录不存在、可用空间大于 50 GiB、fr12 serial_launch 的收据与驱动摘要等于 a0012 绑定、fr12 无 serial_exit、驱动 start_ticks 相符、服务器上 a0012 的 prepare 与驱动等于载荷摘要 [C01] | 服务器实时文件 | 断言前不写任何文件 | 任一断言失败 | 不写、未花费；若 a0012 已结束，本包不再适用，须按 a0013 重建为 r2 | 未演练；同样的断言写法在手工 stage 与 launch 中运行过 |
| W03 | 部署段写状态目录（deploy:24-27）：建 auto_resume_s06、attempts、attempts/a0012、records（0700），独占写入监督程序、INIT.json 与六个 a0012 模板，逐个核摘要 | 载荷 base64 [C19] | 状态目录存在，再次运行同一脚本会被 deploy:13 拒绝 | 摘要不符；写失败 | 状态目录残缺；不得原样重发，人工查看后改用新状态目录（r2） | 未演练 |
| W04 | 部署段启动监督程序（deploy:28-31），写 deploy_record.json（监督程序 pid 与各文件摘要） | 状态目录文件 | 一个脱离会话的长寿进程，其环境等于部署 SSH 会话的环境 | Popen 失败 | 无训练影响 | 同一 Popen(start_new_session) 写法用于 a0012 驱动，SSH 结束后驱动仍在 [C10][C11]；监督程序本身未在 241 启动过 |
| W05 | 部署段 90 秒后读回 heartbeat、lock、STOPPED、log（deploy:33-36），然后退出 | 状态目录 | 无 | 监督程序已停（STOPPED 可见）或启动即崩（lock 与 log 都空，traceback 在 supervisor_stderr.txt） | 无训练影响，改由人工续跑 | 未演练 |
| W06 | 监督程序 main 与 acquire_lock（auto_resume_s06.py:795-803、548-551）：读 INIT.json，独占写 lock.json（pid、start_ticks、boot_id） | INIT.json | lock.json 永不删除，同一状态目录第二次启动被拒 | INIT 不可读或 /proc 读失败：异常在 try 之外，进程退出且没有 STOPPED.json | 无训练影响，W05 读回可见 | 替身 F33 [C09]；Host.identity 未在 241 运行过 |
| W07 | 观察循环（:561-571）：查 STOP 文件、原子替换 heartbeat、读 fr{k}/serial_launch.json；无 serial_exit 且驱动在，则睡 60 秒 | fr{k} 的驱动文件与 /proc | heartbeat.json 每 60 秒替换一次；不持有任何训练进程句柄 | 文件读失败，转为 supervisor_error 停 | 无训练影响 | 替身全部用例 [C09]；Host.alive 在 241 对真实 fr11 与 fr12 的 serial_launch 运行过（a0011 已退出、a0012 在跑）[C10] |
| W08 | 驱动消失而无 serial_exit：再等 180 秒（:572-574） | 同上 | 无 | — | 停 driver_gone_without_serial_exit，人工查看 | 替身 F02 |
| W09 | 读 serial_exit，等驱动与子进程退出最多 180 秒（:575-576、591-600） | serial_exit.json、s20261006/launch.json | 无 | 进程仍在 | 停 processes_alive_after_serial_exit，不发信号 | 替身 F05；a0011 两进程已退出的判断在 241 回放中运行过 [C10] |
| W10 | 范围与次数（:577-582）：退出码 0 则 completed；error 不是 seed-06 preserve 则停；已自动续跑 6 次则停 | serial_exit | 无 | — | 停；07、08 的失败不处理 | 替身 F03、F04、F34 |
| W11 | 读失败事实 gather_failure（:232-302）：子进程退出码 1、唯一 native run、唯一 run_failed 且为 AcceleratorError 启动超时、完成 epoch 大于上次续跑点且小于 40、RUN_LINEAGE 末行、最后一次 nas_archive_complete 的 attempts 为 1、检查点与摘要旁文件、副本与摘要旁文件、大小与张量摘要相同、无下一 epoch 文件、包与收据与驱动绑定 | 失败尝试 a{k} 的已发布文件（只读） | 失败事实（内存） | 任一不符即 Stop | 未花费，人工续跑 | 241 上对 a0011 真实运行，事实等于构建值 [C10]；替身 A（a0011 取自真实片段）、P、F06–F16 [C09] |
| W12 | 新尝试四个根不存在（:605-608），模板摘要（:535-545），render_first（:397-413），写入 attempts/a{n}（:611-617） | 状态目录中的模板，摘要绑定 INIT 或上一轮记录 | attempts/a{n} 下 prepare、driver、stage、read_current、PREPARE_DIFF | 渲染核对失败 | 只写了状态目录，未花费，人工续跑 | 241 上真实渲染 11→12，prepare 与驱动等于服务器副本，stage 只差 ps 一行 [C10]；生产路径 12→13 只在 PC 演练 [C08][C09] |
| W13 | 可用空间大于 50 GiB（:618-620）；GPU1 身份与剩余显存不少于 22528 MiB，每 300 秒一查，最多 6 小时（:711-724）；STOP（:622）；本任务进程不在（:624-630） | nvidia-smi、/proc、磁盘 | 等待期间只替换 heartbeat | 卡被长期占用；磁盘不足；进程仍在；nvidia-smi 出错（异常，转为 supervisor_error） | 未花费；停后人工续跑，改投 GPU0 仍由人工决定 | 替身 F19–F23、P22；Host.card、Host.disk_free、Host.task_processes 未在 241 运行过，所用命令与手工脚本相同 |
| W14 | 第一次花费：运行 stage_and_prepare{n}.sh（:633，bash 子进程，最多 900 秒）。stage 脚本自身：读数（stage12:3-8）、失败子进程退出码 1、空间、无本任务进程（stage12:13-25）、建 nas_cuda_recovery{n} 并独占写入 prepare 与驱动（stage12:27-31）、运行 prepare_resume{n}.py（stage12:32，300 秒，生成 evo_nas_cuda_recovery{n} 七份文档，含 entry 资格检查）、打印 CL829_CUDA_FILES（stage12:33-37） | 渲染的 stage 与 prepare | 241 新建 nas_cuda_recovery{n} 与 evo_nas_cuda_recovery{n}，尝试号 a{n} 已占用 | 脚本失败或超时；超时不发信号，脚本自行跑完 | 停 stage_failed；a{n} 的两个根留下，没有训练；人工看 stage_stdout 后决定手工完成 a{n} 还是另起编号；超时停止时先读状态再动手 | 监督程序语境下未演练（替身以模拟代替 bash）；同形状的 a0012 stage 与字节相同的 prepare 在 #6181 由人工运行 [C12]；a{n} 自己的 entry 资格检查在 a{n-1} 失败前无法演练 |
| W15 | stage 后核对（:634-646）：END 标记、收据行等于磁盘收据、落盘驱动与 prepare 等于渲染；check_documents（:458-509）：七份文档只在白名单字段变化、parent_roots 追加失败根及其 lineage 摘要、attempt_ids 追加、收据续跑来源与绑定 | 新包文档 | 无新写入 | 任一不符 | 停，stage 已花费；人工处置同 W14 | 241 上对 a0012 文档真实运行 check_documents，结果 PASS [C10]；替身 A、P、F26–F29 |
| W16 | render_second（:416-421），写 launch、verify、launch_verify（:650-652），STOP（:653） | 新收据、驱动、配置摘要 | attempts/a{n} 下三份脚本 | 渲染核对失败；STOP | 停 operator_stop_after_stage 或渲染理由；a{n} 已 stage、未提交 | 241 上真实渲染 11→12，三份与手工相同 [C10]；替身 P、F36 |
| W17 | 第二次花费：运行 launch_verify{n}.sh（:657，最多 1500 秒）。提交段（lv12:7-29）：收据与驱动摘要、失败子进程退出码非零、fr{n} 不存在、无 serial_submission、无本任务进程，以 start_new_session 启动有限驱动，写 serial_submission 并打印 CL829_CUDA_SUBMITTED。驱动随后自己核 GPU1 身份，剩余显存不足 22528 MiB 时每 60 秒等一次（driver:43-54）[C06]。回读段最多 700 秒（lv12:38-76）：子进程退出即报错；第一个 batch_idx 不小于 7 的 step 须在 epoch e+1；entry 代码、绑定配置、配置摘要、rng_restored、首步 epoch 与 global_step、训练进程 start_ticks | 渲染的 launch_verify | 新的脱离会话的有限驱动及其训练子进程（GPU1） | 提交前断言失败；提交后 700 秒内未起步（例如准入后他人占了显存，驱动在等）；回读不符；脚本 1500 秒未结束（不发信号） | 提交前失败：停 launch_not_submitted，没有训练。提交后失败：照常写记录与指针（状态 launched_verification_failed_supervisor_stopped）再停，训练继续跑，由人工判断。若 1500 秒到期时还没打印 SUBMITTED，脚本可能之后才提交：停止记录里 rc 为 null，人工须先读状态（看 fr{n}/serial_launch.json）再动手 | 同一脚本形状在 #6184 由人工运行 [C13]；监督程序语境（环境继承自部署会话、输出写文件）未演练；“到期时未打印 SUBMITTED 而脚本仍在跑”未演练 |
| W18 | 解析 SUBMITTED 与 READBACK（:660-669），汇总问题（:671-689） | launch_stdout.txt | 无 | — | — | 替身 A 用真实 #6184 输出（替换收据与配置摘要）[C13]；F30–F32 |
| W19 | 独占写 records/RESUME_a{n}.json（:692-701），原子替换 CURRENT.json（:702、726-746），追加日志（:704）；有问题则停（:706-707）；否则把下一轮模板摘要绑定为本轮文件（:708） | 本轮全部事实 | 记录、指针、日志；k 变为 n | 写失败，转为 supervisor_error；此时训练已在跑，指针可能未更新 | 训练不受影响；人工按记录或状态读回补指针 | 替身 A（第一轮后服务器指针与手工指针 12 个字段相同）、P、F31 [C09]；241 上写这些文件未演练 |
| W20 | 回到 W07，观察 a{n} | — | — | — | — | 替身 A、P 的两轮链 |
| W21 | seed 06 完成后，驱动在同一尝试里接着跑 07、08：没有 serial_exit，监督程序继续只读观察，直到驱动结束；07 或 08 失败则停 serial_exit_outside_scope，全部完成则 completed [C02][C06] | — | heartbeat 持续替换 | — | 不动作 | 只演练了两个结局（F03、F04）；07、08 期间连续数日的观察未演练 |
| W22 | 任何 Stop 或意外异常（:806-812）：独占写 STOPPED.json，日志 supervisor_stopped，heartbeat 写 stopped，进程退出 [C02] | — | 状态目录保留全部文件，lock 不删 | STOPPED 写失败 | 进程退出，状态读回可见 | 替身全部 F 用例与 F37 |
| W23 | PC：只读状态 status_auto_resume_r1.sh [C17]，再用 sync_pc_pointer.py 在保留 PC 指针字节副本后更新 PC 指针 [C18] | 保存的状态输出 | PC 指针与 pointer_sync 副本 | 状态行缺失 | PC 指针不变 | 未演练 |

## 等待

W07 在驱动存活期间不设上限（以 serial_exit 或驱动消失结束），其间不花费。W08、W09 各最多 180 秒。W13 最多 6 小时，其间不花费。W14 最多 900 秒，开始时第一次花费已发生。W17 最多 1500 秒，开始时第二次花费即将发生；驱动自身的 GPU 等待不设上限。到期一律不发信号，只停监督程序并留记录 [C02][C05][C06]。

## 花费之后的核对

W15 的核对在 stage 之后：失败的代价是 a{n} 的两个根被占用、没有训练。W17 回读与 W18 的核对在提交之后：失败的代价是 GPU1 上一个未经确认的训练，直到人工判断。W19 的写入在提交之后：失败的代价是指针未更新，训练不受影响。

## 共享资源

GPU1：他人可能在 W13 准入之后、驱动起步之前占用显存；驱动会等待，W17 回读可能到期，监督程序写记录后停，驱动之后自行起步；不会重复提交，因为监督程序已停 [C02][C06]。/home/thsxw/mtr_formal_241 所在磁盘：他人可能写满；监督程序只在 stage 前查一次（stage 脚本再查一次），自身写入只有记录、日志与 heartbeat；训练检查点的空间需求与手工续跑相同 [C02][C04]。/proc 与 nvidia-smi 只读。NAS 与 Lab Drive 由训练自己归档，监督程序只读副本大小与摘要旁文件。

## 演练与真实配置的差别

替身以 FakeHost 映射本地树，不执行 bash：stage 与 launch_verify 由替身根据脚本中的断言与字面值模拟，所以 W14、W17 在监督程序语境下记为未演练 [C20]。替身的 a0011 树取自 #6179、#6151、#6181、#6184 的真实片段；替身 prepare 只移植了 prepare_resume12.py 的 JSON 部分，entry 资格检查（resolve、check_flow、check_options、qualify_row）未模拟 [C20][C21]。替身用虚拟时钟，等待不按实时；每个用例一个状态目录。

## 尝试号的状态机

W14 之前停：不建新根，a{n} 仍可用，人工续跑照旧用 a{n}。W14 到 W16 之间停或 W17 提交前停：a{n} 的根已存在、没有训练，人工在手工完成 a{n}（W16 已到时 launch 文件已在状态目录）与另起编号之间决定。W17 提交之后停：a{n} 在训练，记录与指针照常写入，人工判断 a{n} 是否可接受。每次自动续跑都要求有新的已发布 epoch，已计入的 epoch 不会重算；续跑只重复未完成的那个 epoch，与手工相同。

## 结论

首次花费（W14）之后、在监督程序语境下未演练的行是 W14、W17、W19、W21。可补的演练：在 241 上用临时状态目录、以同样的脱离会话方式运行一次主机探针，覆盖 Host.card、Host.disk_free、Host.task_processes、Host.run_bash 与文件写入；a{n} 自己的资格检查与真实提交只能在真实失败时发生。本走查的结论：在审查（4）与统筹确认上述各行的处置、并决定是否先补主机探针之前，部署不应放行；放行须负责人签字。

```access
READ | pc | T5\cl829_auto_resume_prelaunch
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl829_auto_resume_prelaunch
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
```

241 上的写入范围与手工续跑相同：监督程序本身只写 auto_resume_s06 状态目录，其余写入由 stage、launch 脚本与训练进程按手工续跑的方式发生 [N01]。

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是已退役的证据副本（前缀放行表），从不用于发送；发送只用原 ssh_log.py。

```claims
C01 | exec | T5\cl829_auto_resume_prelaunch\deploy\deploy_auto_resume_r1.sh | ff10d9ed554c6f9548f708d9e936a9fb2917bad154e1208175984b10cb24eae3
C02 | sha | T5\cl829_auto_resume_prelaunch\code\auto_resume_s06.py | 1cad45afc4d6ba51d539e9b5d15c9d8d6f65d1208b7a9b69cbef654bc9f70f48
C03 | sha | T5\cl829_auto_resume_prelaunch\out\BUILD_RECORD_r1.json | ba30fbf595fe8b46b0ed43dfec5fea7d1133111a4e06f7f19fa55f4eebe8e8fc
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\stage_and_prepare12.sh | 31920c324ed3b06a5c5458a356526bcaab7a8a2973428213c75e7eedd0b5483c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\launch_verify12.sh | 04c2cd8a5ef32d17e0a7f928d5810913d2bd2b9904b6c6395c9bc18aec990033
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\run_three_seeds_nas.py | 112f8d8d77e3968f703e355fda3ed89d68ec59d5c99f43237a7f4c34ad903519
C07 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\scan_stdout.txt | 9d28971f8c182583003e4d91bf860d6d89b0e87c8109b906ccffba137f1e1bfc
C08 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\render_stdout.txt | c9931e842941237446b7a3cc0742108cead22b69fe5d6bddbc40e9ea45e78aa2
C09 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\loop_stdout.txt | a8326b7a7033383b2735f398207203d1bc38a02bde0b63ee438f19fe0b8eddac
C10 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\out_r1\DRYRUN_6202_READ_1.txt | 320a10df151d73d6d66ee843257ffebba36188b640c0a99c4c6152dd3502c81e
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6202_10.4.42.241\stdout.txt | 0e10b89ff94fda6cdcc39ae2f6c4d51743d77164a50d3d134485b2ef28e8d0bb
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6181_10.4.42.241\stdout.txt | dc27ef7f04262d65feaaa3298af1274c9a9b162b0dcc741ded59f1235a1f75ba
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6184_10.4.42.241\stdout.txt | 69cee7d556fd73439fba748fcd3d811c950b8b9dff3740c3373f4680b2ed3b4f
C14 | sha | T5\cl829_auto_resume_prelaunch\ACCEPTANCE_PLAN_CL829_AUTO_RESUME_r1.md | 9aca34ef539fbeb3d4fbd0f05e6ba5df9a1891dee8a6dfffe8545c601a9225f7
C15 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "签前不部署"
C16 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "续跑步骤与你手工续跑完全相同"
C17 | sha | T5\cl829_auto_resume_prelaunch\deploy\status_auto_resume_r1.sh | d5874bea0dd76665ad332fbb589422cf6382cc928ffddbae0d2cee111b8a426b
C18 | sha | T5\cl829_auto_resume_prelaunch\code\sync_pc_pointer.py | 4c6b7644cd7981cf6692f06d61a19dc1c1d53b6cf8e59901fdf9a9600de6a90c
C19 | sha | T5\cl829_auto_resume_prelaunch\out\INIT_production_a0012.json | 8da4056d992f860e49f9658b9d8fd5d8cfa80e0c2dbed6c84dae0d0450789096
C20 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\standin_r1.py | bb9bb5f43ec0bca18fc9d88c11c2ba31002c6f66efaaecce563833d9f585e6aa
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\prepare_resume12.py | 400fc46c2bee684f133b306176fe99edece8c9e86d5104cbd8cf333312a21a5a
N01 | nocode | 访问块记录的是本任务现有范围，与手工续跑走查的范围相同，不是对他人进程或共享驱动设置的授权。
N02 | nocode | 部署脚本未发送：本会话从未以 ssh_log.py 发送它，ssh_log 索引中没有请求摘要为 ff10d9ed 的记录。
```
