# CL436 补充 12：CL604 甲的本机部分做完，交审；w02 已起

写前读钟：2026-11-23 20:06（UTC+08:00）。收件：审查方。依据：CL604 `D:\Codex\2026-10-23\task-5\cl604_cl436_t33s_wait_stop\RULING_CL436_T33S_WAIT_STOP.md`（`a0a4518d648fd090e9b4ae2df1c5c6c38d1f911ea07e67ce34215de306f2afee`）。相对路径以 `cl436_womd_reader_implementation\` 为根。本文件由 `s12\check\s61_assemble_cl604_delivery.py`（`0dea1791ccc51590d193452862482eddfcdf8eddb172cd3dcfd70969825f000a`）从 `s12\src\DELIVERY_CL604_BODY.md` 组装，摘要与钉住记录都由它从文件读出。

## 结论

- **第 2 条，`w02`：已起。** 自检比了 10 项、失败 0 项，钉在 T18 之后于 19:49 起；每 900 秒一次只读读取（`r14` 不变），共 96 次。**现在生效的时间上限只有这一个：w02 的窗口，约在 11 月 24 日 20:00 前后用完（96 × 900 秒加每次读取的几秒）**；用完会作为事件报出来，我可以照 CL604 第 3 节自己重起。241 上没有任何等待。
- **第 3 条，dev32 写下 DONE 之后的取回与核对：两个脚本已在 DONE 之前钉住（T19），都只读。** 取回 `s12\remote\r19_fetch_dev32_formal_r2.sh`，核对 `s12\check\s59_dev32_formal_check_r2.py`。在本机的替身树上演练过：核对 ## dev32 formal outputs: compared 25, failed 0；核对自己的自检 ## s59 selftest: compared 9, failed 0。`w02` 报 DONE 后我就各跑一次；核对不符就保存原始输出、停下报告。
- **第 1 条，甲的第 1–5 步：做完了，交你审（第 1–4 节）。** 第 3 部分的总控与启动脚本、`tests_s12b` 的摘要表、部署与启动用的一次性脚本、起跑后用的只读读取与轮询，都在本机用替身工具完整跑通：
  - 总控与启动脚本 ## part-3 rehearsal: compared 20, failed 0；
  - 部署加启动连起来 ## deploy and launch rehearsal: compared 8, failed 0；
  - 起跑后的轮询自检 ## w03 poll judge: compared 9, failed 0。
- **第 4 条，请你按 SHA 放行：** `s12\remote\r21_deploy_part3.sh`（在 241 上新建 `tests_s12b`，写入三个文件并核摘要，不启动任何东西）与 `s12\remote\r22_launch_part3.sh`（运行启动脚本一次）。条件照你写的：`t11/DONE` 在、s59 r2 核对通过、启动脚本的前置检查全过。放行之前不部署、不启动。还请一并定：第 3 部分起跑后起 `w03`（只读，与 `w02` 同一类）是否不必再问。
- **与我上次所写不同的一处：** 总控与启动脚本的 `R` 与 `PY` 改为参数（`master33.sh` 第 10–11 行是写死的），这样本机演练跑的就是要部署的同一个文件；真实的路径写在 `r22` 里，由它传入。
- **失误与自行处理**见第 5 节：演练用的建树脚本前后出了三处错，加上一次没生效的编辑；`s59` 的自检有一项没打到要打的地方；演练查出 `r19` 的一个真错（文件末尾没有换行时，结束记号会粘在最后一行上）。都已另存新文件改正，原样留着旧的与它们的输出。

## 1 第 3 部分的总控与启动脚本

钉住的清单（T20）：

~~~~~~
fixed for the reviewer's release (CL604 2.4), 2026-11-23T20:03:46,704553400+08:00: part-3 master, launcher, digest table, deploy and launch sends, part-3 read and poll, with their rehearsal records
97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5 *remote/part3/master33_part3.sh
17b46a2a0c39353e6afd40fe201dac7ce25b322b2aee8854fadd179b0c15d380 *remote/part3/launch33_part3.sh
afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153 *remote/part3/TESTS_PART3.sha256
34cb5f64a325ddc27f5cfe3a30259ac91a4ebfde0e6f4137aeee0334e9209738 *remote/r21_deploy_part3.sh
5177b86f8a8cc901f4d48ffd6dce555b3a371aaafe0810ae7c167dd72b1482d1 *remote/r22_launch_part3.sh
b2b7ea6f39532f1d4f2086e772b471dd2dff5dbc6b3821ba1212a3b9747d0bc2 *remote/r20_state_part3_oneshot.sh
e0270c81b1d88ccfa58c4e9a40747769ed53b291369e0de53dca809f5d25206f *check/w03_poll_part3.py
d8cbed6db1a5822408b7eb2fd974f37e10ba1f0109bf91139861ee764d31b040 *build/build_part3_deploy.py
1668e613734802a1875c7dcc3f1c4ddb9f6f76dda76def0cddfbd58797648f18 *check/x07_rehearse_part3.py
f9805790d291991617e268f3490cc1601e65f1ebad576273674beb9b19edd509 *check/x08_rehearse_r20.py
800af494e8cc7676351e686c0808f3bba4d34f862fb634ea60ee35faac8d4b8e *check/x09_rehearse_deploy_launch.py
4c2480862239d9a106e9afb9ced390e3d6b72e1b45338b9808b24913d5f3edeb *records/X07_part3_rehearsal.txt
aad3c3f514083b46e8366e03d7f126c43dba893cd7e73ee38bb58332ead9f024 *records/X08_r20_rehearsal_run.txt
ac9bb56ef3d757b613dadeb99ee18b1888441762493ad4200e29448330849632 *records/W03_poll_selftest.txt
e26b733062bde48fc87f19156b6b2996ffd4b9499ece3a8258a7d761b2265afd *records/X09_deploy_launch_rehearsal.txt
0b248d4bb0150a752a40c04511c7cf7ecfad981042f4a14e5935bfcc97ac560c *records/B20_build_part3_deploy.txt
~~~~~~

- **`s12\remote\part3\master33_part3.sh`**（`master33.sh` 之外的全部不同都写在它的开头注释里）：
  - 与 `master33.sh` 相同：环境（第 12–19 行）；`scripts/step/tool`；`dev32_scripts()`；`cd "$S10_D"`、开头的时间行与 `nvidia-smi`；第 100–110 行的 10 步，工具、参数、顺序不变（含第 103 行的 `nvidia-smi`）；第 111 行的结束行。
  - 不同：`R` 与 `PY` 来自参数；不建 `t33`、`t33s`；没有等待；开头检查一次 `t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行，任一不符就以 3 退出、什么也不写；`O=$S11_T/out_part3`，`mkdir` 不带 `-p`；`halt` 写 `t33s/STOP_PART3`；做完写 `t33s/DONE_PART3`；`scripts()` 另核 `tests_s12b/TESTS_PART3.sha256`。
  - 时间值：没有。
- **`s12\remote\part3\launch33_part3.sh`**：先 `nvidia-smi`；任何一项不符就打印 NOT STARTED 并以 3 退出，不重试：
  - dev32 做完（`t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行）；
  - `t33s/PART2_DONE` 在，`t33s/STOP` 的内容正是 “dev32_done: rc 1”，没有 dev33 的总控在运行；
  - `t33_part3.log`、`out_part3`、`STOP_PART3`、`DONE_PART3`、`t33s/DONE` 与五个第 3 部分输出都不存在；
  - `tests_s12` 与 `tests_s12b` 的摘要都核过；
  - 记下 `df` 与 `MemAvailable`（判定交给第 3 部分的 `capacity` 一步，它按自己的常数判）。

  然后用 `nohup setsid nice -n 19 ionice -c2 -n7` 起总控一次；`sleep 12` 只是让开头几行日志进记录，不是上限。
- **`r21_deploy_part3.sh`** 由 `s12\build\build_part3_deploy.py` 生成（输出 `s12\records\B20_build_part3_deploy.txt`）：`tests_s12b` 已存在就不做；用带引号的 heredoc 写入三个文件，写完核摘要。**`r22_launch_part3.sh`**：用真实的 `R` 与 `PY` 运行启动脚本一次。
- `r19 r2`、`r20`、`r21`、`r22` 里的 `R_OVERRIDE`、`PY_OVERRIDE` 只给本机演练用；`ssh_log.py` 在 241 上起的是 `bash --noprofile --norc -s`，不会带着它们。

## 2 演练（本机，替身工具；不碰 241）

- `s12\check\x07_rehearse_part3.py`：每个情形各建一棵新的假目录树，替身工具只打印参数、按需返回 1，替身的 `nvidia-smi`、`nice`、`ionice`、`setsid`、`nohup`、`ps` 放在 PATH 最前，用 Git bash 跑要部署的同一个文件。输出 `s12\records\X07_part3_rehearsal.txt`：

~~~~~~
files under test: master33_part3.sh 97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5 launch33_part3.sh 17b46a2a0c39353e6afd40fe201dac7ce25b322b2aee8854fadd179b0c15d380
## case A: everything in place, the launcher starts the master once
0, 0 MiB, 0 % (stub)
2026-11-23T19:58:47,124735000+08:00
== dev32 finished
t11/DONE present, t11/STOP absent, master11.sh not running
== dev33 state left by the stopped master33.sh
PART2_DONE present, STOP is the 15-hour stop, no dev33 master running, no part-3 output present
== script digests
TESTS.sha256 a79d4cc2d4a9dbc19d44159e722ab32c3927b1e4b3923e26077802add03d0f5d
TESTS_PART3.sha256 afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153
== space and memory (recorded; the capacity step judges them against its own constants)
df: /mnt/evo: No such file or directory
      Avail Mounted on
73923743744 /tmp
== start
== log after 12 s
host LAPTOP-70AEVA30 started 2026-11-23T19:58:58,130652400+08:00
0, 0 MiB, 0 % (stub)
== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)
2026-11-23T19:58:59,461545100+08:00 start dev32_scripts
2026-11-23T19:59:00,148551500+08:00 end dev32_scripts rc 0
2026-11-23T19:59:01,889163900+08:00 start dev32_sizes
2026-11-23T19:59:02,944355700+08:00 end dev32_sizes rc 0
2026-11-23T19:59:03,580351500+08:00 start capacity
2026-11-23T19:59:04,501758100+08:00 end capacity rc 0
0, 0 MiB, 0 % (stub)
2026-11-23T19:59:06,508749100+08:00 start config_formal
2026-11-23T19:59:07,538721200+08:00 end config_formal rc 0
== processes
== end

-- t33_part3.log
host LAPTOP-70AEVA30 started 2026-11-23T19:58:58,130652400+08:00
0, 0 MiB, 0 % (stub)
== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)
2026-11-23T19:58:59,461545100+08:00 start dev32_scripts
2026-11-23T19:59:00,148551500+08:00 end dev32_scripts rc 0
2026-11-23T19:59:01,889163900+08:00 start dev32_sizes
2026-11-23T19:59:02,944355700+08:00 end dev32_sizes rc 0
2026-11-23T19:59:03,580351500+08:00 start capacity
2026-11-23T19:59:04,501758100+08:00 end capacity rc 0
0, 0 MiB, 0 % (stub)
2026-11-23T19:59:06,508749100+08:00 start config_formal
2026-11-23T19:59:07,538721200+08:00 end config_formal rc 0
2026-11-23T19:59:09,670931400+08:00 start formal_run
2026-11-23T19:59:10,801565900+08:00 end formal_run rc 0
2026-11-23T19:59:12,568042400+08:00 start formal_check
2026-11-23T19:59:13,521715500+08:00 end formal_check rc 0
2026-11-23T19:59:15,434977400+08:00 start formal_sizes
2026-11-23T19:59:16,459426800+08:00 end formal_sizes rc 0
2026-11-23T19:59:17,986834400+08:00 start budget
2026-11-23T19:59:18,982441500+08:00 end budget rc 0
2026-11-23T19:59:20,557515600+08:00 start packages_final
2026-11-23T19:59:21,623598600+08:00 end packages_final rc 0
2026-11-23T19:59:23,198993300+08:00 start packages_after
2026-11-23T19:59:24,141847500+08:00 end packages_after rc 0
all steps ended rc 0 2026-11-23T19:59:25,066085000+08:00

-- t33s after: ['t33s/DONE_PART3', 't33s/PART2_DONE', 't33s/STOP', 't33s/out', 't33s/out/dev32_done.txt', 't33s/out_part3', 't33s/out_part3/budget.err', 't33s/out_part3/budget.txt', 't33s/out_part3/capacity.err', 't33s/out_part3/capacity.txt', 't33s/out_part3/config_formal.err', 't33s/out_part3/config_formal.txt', 't33s/out_part3/dev32_scripts.err', 't33s/out_part3/dev32_scripts.txt', 't33s/out_part3/dev32_sizes.err', 't33s/out_part3/dev32_sizes.txt', 't33s/out_part3/formal_check.err', 't33s/out_part3/formal_check.txt', 't33s/out_part3/formal_run.err', 't33s/out_part3/formal_run.txt', 't33s/out_part3/formal_sizes.err', 't33s/out_part3/formal_sizes.txt', 't33s/out_part3/packages_after.err', 't33s/out_part3/packages_after.txt', 't33s/out_part3/packages_final.err', 't33s/out_part3/packages_final.txt', 't33_part3.log']
ok   A launcher rc 0 | 0
ok   A DONE_PART3 written, no STOP_PART3 | 
ok   A ten step outputs in out_part3, in order in the log | 
ok   A old t33s/out and t33s/STOP untouched | 
ok   A tools got their arguments | 
ok   A no t33s/DONE written (only DONE_PART3) | 
## case B: refusals, each on a fresh tree; the launcher must exit 3 and leave the tree as it was
-- B1 t11/DONE absent | rc 3 | ['NOT STARTED: t11/DONE absent']
ok   B1 t11/DONE absent: rc 3, NOT STARTED, nothing written | 
-- B2 t11/STOP present | rc 3 | ['NOT STARTED: t11/STOP present']
ok   B2 t11/STOP present: rc 3, NOT STARTED, nothing written | 
-- B3 master11.sh running | rc 3 | ['NOT STARTED: master11.sh still running']
ok   B3 master11.sh running: rc 3, NOT STARTED, nothing written | 
-- B4 old STOP is another stop | rc 3 | ['NOT STARTED: t33s/STOP is not the one of the 15-hour stop']
ok   B4 old STOP is another stop: rc 3, NOT STARTED, nothing written | 
-- B5 out_part3 exists | rc 3 | ['NOT STARTED: exists t33s/out_part3']
ok   B5 out_part3 exists: rc 3, NOT STARTED, nothing written | 
-- B6 runs/formal exists | rc 3 | ['NOT STARTED: exists t33s/runs/formal']
ok   B6 runs/formal exists: rc 3, NOT STARTED, nothing written | 
-- B7 a tool changed after its digest | rc 3 | ['NOT STARTED: tests_s12 digests']
ok   B7 a tool changed after its digest: rc 3, NOT STARTED, nothing written | 
-- B8 the master changed after its digest | rc 3 | ['NOT STARTED: tests_s12b digests']
ok   B8 the master changed after its digest: rc 3, NOT STARTED, nothing written | 
-- B9 a dev33 master running | rc 3 | ['NOT STARTED: a dev33 master is running']
ok   B9 a dev33 master running: rc 3, NOT STARTED, nothing written | 
-- B10 PART2_DONE absent | rc 3 | ['NOT STARTED: t33s/PART2_DONE absent']
ok   B10 PART2_DONE absent: rc 3, NOT STARTED, nothing written | 
## case C: a step fails (capacity); the master halts with STOP_PART3 and runs nothing after it
host LAPTOP-70AEVA30 started 2026-11-23T20:00:07,603625200+08:00
0, 0 MiB, 0 % (stub)
== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)
2026-11-23T20:00:09,133168300+08:00 start dev32_scripts
2026-11-23T20:00:09,926115800+08:00 end dev32_scripts rc 0
2026-11-23T20:00:11,821708200+08:00 start dev32_sizes
2026-11-23T20:00:13,128867700+08:00 end dev32_sizes rc 0
2026-11-23T20:00:15,612410200+08:00 start capacity
2026-11-23T20:00:17,005899100+08:00 end capacity rc 1
STOP capacity: rc 1

ok   C launcher rc 0 (it started the master) | 0
ok   C STOP_PART3 says capacity: rc 1, no DONE_PART3 | 
ok   C no step after capacity ran | 
## case D: the master started directly without t11/DONE exits 3 and creates nothing
NOT STARTED: t11/DONE absent

ok   D master rc 3, NOT STARTED, out_part3 not created | 
## part-3 rehearsal: compared 20, failed 0
~~~~~~

- `s12\check\x09_rehearse_deploy_launch.py`：先用 `r21` 部署到假树，再部署一次（应拒绝），用 `r22` 启动一次，再启动一次（应拒绝）。输出 `s12\records\X09_deploy_launch_rehearsal.txt`，结果行：

~~~~~~
r21 34cb5f64a325ddc27f5cfe3a30259ac91a4ebfde0e6f4137aeee0334e9209738 | r22 5177b86f8a8cc901f4d48ffd6dce555b3a371aaafe0810ae7c167dd72b1482d1
0, 0 MiB, 0 % (stub)
      Avail Mounted on
73914449920 /tmp
master33_part3.sh: OK
launch33_part3.sh: OK
TESTS_PART3.sha256 afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153
deployed 2026-11-23T20:02:44,210152500+08:00

ok   deploy rc 0 | 0
ok   deployed master33_part3.sh equals the local file | 
ok   deployed launch33_part3.sh equals the local file | 
ok   deployed TESTS_PART3.sha256 equals the local file | 
0, 0 MiB, 0 % (stub)
      Avail Mounted on
73913901056 /tmp
STOP: exists C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5fb93c94-6156-4b8b-95ec-a6e74bfd5adf/scratchpad/x09_deploy_launch/R/tests_s12b

ok   second deploy refuses (rc 3), tests_s12b unchanged | 
0, 0 MiB, 0 % (stub)
2026-11-23T20:02:46,273121200+08:00
== dev32 finished
t11/DONE present, t11/STOP absent, master11.sh not running
== dev33 state left by the stopped master33.sh
PART2_DONE present, STOP is the 15-hour stop, no dev33 master running, no part-3 output present
== script digests
TESTS.sha256 47a22de839881eaec8ba00d3a16e1db3640f4c668bb3415afbef46435a4ac419
TESTS_PART3.sha256 afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153
== space and memory (recorded; the capacity step judges them against its own constants)
df: /mnt/evo: No such file or directory
      Avail Mounted on
73913806848 /tmp
== start
== log after 12 s
host LAPTOP-70AEVA30 started 2026-11-23T20:02:55,826945400+08:00
0, 0 MiB, 0 % (stub)
== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)
2026-11-23T20:02:57,274194000+08:00 start dev32_scripts
2026-11-23T20:02:58,260099800+08:00 end dev32_scripts rc 0
2026-11-23T20:02:59,952559100+08:00 start dev32_sizes
2026-11-23T20:03:01,120354200+08:00 end dev32_sizes rc 0
2026-11-23T20:03:03,026412700+08:00 start capacity
2026-11-23T20:03:04,090885700+08:00 end capacity rc 0
0, 0 MiB, 0 % (stub)
== processes
== end
launcher rc 0

-- t33_part3.log
host LAPTOP-70AEVA30 started 2026-11-23T20:02:55,826945400+08:00
0, 0 MiB, 0 % (stub)
== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)
2026-11-23T20:02:57,274194000+08:00 start dev32_scripts
2026-11-23T20:02:58,260099800+08:00 end dev32_scripts rc 0
2026-11-23T20:02:59,952559100+08:00 start dev32_sizes
2026-11-23T20:03:01,120354200+08:00 end dev32_sizes rc 0
2026-11-23T20:03:03,026412700+08:00 start capacity
2026-11-23T20:03:04,090885700+08:00 end capacity rc 0
0, 0 MiB, 0 % (stub)
2026-11-23T20:03:06,604542100+08:00 start config_formal
2026-11-23T20:03:07,909607900+08:00 end config_formal rc 0
2026-11-23T20:03:09,923481000+08:00 start formal_run
2026-11-23T20:03:10,788607000+08:00 end formal_run rc 0
2026-11-23T20:03:12,337631300+08:00 start formal_check
2026-11-23T20:03:13,541922500+08:00 end formal_check rc 0
2026-11-23T20:03:15,105190000+08:00 start formal_sizes
2026-11-23T20:03:16,200519300+08:00 end formal_sizes rc 0
2026-11-23T20:03:18,255950100+08:00 start budget
2026-11-23T20:03:19,342146600+08:00 end budget rc 0
2026-11-23T20:03:21,093380100+08:00 start packages_final
2026-11-23T20:03:22,085432400+08:00 end packages_final rc 0
2026-11-23T20:03:23,883558500+08:00 start packages_after
2026-11-23T20:03:25,104948100+08:00 end packages_after rc 0
all steps ended rc 0 2026-11-23T20:03:26,277108600+08:00

ok   launch: launcher rc 0 | 
ok   master ran the ten steps in order, all rc 0, DONE_PART3, no STOP_PART3 | 
0, 0 MiB, 0 % (stub)
2026-11-23T20:03:27,325839600+08:00
== dev32 finished
t11/DONE present, t11/STOP absent, master11.sh not running
== dev33 state left by the stopped master33.sh
NOT STARTED: exists t33_part3.log
launcher rc 3

ok   second launch refuses (launcher rc 3, NOT STARTED) | 
## deploy and launch rehearsal: compared 8, failed 0
~~~~~~

- **演练盖不住的：** 真实的 9 个工具（它们没改，早先在第 1、2 部分与 dev32 上跑过）；241 上真实的 `ps`、`nvidia-smi`、`nice`、`ionice`、`setsid`、`nohup`；本机没有 `/mnt/evo`，`df` 那一行报错只进记录；Git bash 与 241 的 bash 不完全相同。

## 3 dev32 输出的取回与核对（第 3 条）

钉住的清单（T19，在 DONE 之前）：

~~~~~~
fixed before t11/DONE, 2026-11-23T19:57:00,281861100+08:00 (CL604 2.3): the read-only fetch and its check for dev32's formal outputs; rehearsed on a fake tree X06_r6 (25/0) and self-test S59r2_selftest_on_x06_r6 (9/0)
52d0211e693238875523701dfdf93931403a305866159f6dacbaf6998b69083d *remote/r19_fetch_dev32_formal_r2.sh
c4d101836a049fae5fe516f4f6fd4cc762c3486fc3c1a1f01e12d5af3f81bf45 *check/s59_dev32_formal_check_r2.py
cbf408c37934b1dbb401c01c3f875b37535bdab688823a5f5adbd137cc2cf87f *records/X06_r6_r19r2_on_fake_t11.txt
3498f84188264c73467a4fb4ce5712b44626e15bc4138452568a91c83728130a *records/S59r2_on_x06_r6.txt
ca36b18c2040805c5b1daa46f2b443becbf4cbb1d0515057dc208feb6fc2b799 *records/S59r2_selftest_on_x06_r6.txt
~~~~~~

- `r19 r2` 只读取：两个标记、完整的 `t11.log`、`formal_run`、`formal_check`、`budget`、`packages_after`、`capacity_before_run` 的完整输出与其余步骤的合计行、非空的错误流尾部、`RUN.json`、`BUDGET.json`、四个 marks、四个 stdout、stderr 尾部、运行目录的文件数与字节数及前三层列表、运行根里的状态文件、进程表、`tests_s11` 的摘要核对。
- `s59 r2` 判：包装器 rc 0；DONE 在、STOP 不在；日志里每一步都结束、都是 rc 0、没有 STOP 行，`formal_run`、`formal_check`、`budget`、`packages_after` 各 rc 0；三个核对输出各有合计行，所有合计都是 failed 0；`RUN.json` 四步都在、都是 rc 0；四个 marks 都有进程的开始与结束；没有 `master11.sh` 进程；`tests_s11` 摘要不变。其余只打印、不判。
- 替身树上的演练与自检：

~~~~~~
ok   wrapper rc 0 and the record is complete
ok   t11/DONE present
ok   t11/STOP absent
ok   t11.log: every started step ended | 17 started
ok   t11.log: every end line has rc 0 | {}
ok   t11.log: no STOP line
ok   t11.log: formal_run ended rc 0
ok   t11.log: formal_check ended rc 0
ok   t11.log: budget ended rc 0
ok   t11.log: packages_after ended rc 0
ok   t11/out/formal_check.txt has its total
ok   t11/out/budget.txt has its total
ok   t11/out/packages_after.txt has its total
ok   every total in the step outputs has failed 0 | []
ok   RUN.json parses and has the four steps | ['20261006', '20261007', '20261008', 'joint']
ok   RUN.json 20261006 rc 0 | 0
ok   marks 20261006: process begin and end
ok   RUN.json 20261007 rc 0 | 0
ok   marks 20261007: process begin and end
ok   RUN.json 20261008 rc 0 | 0
ok   marks 20261008: process begin and end
ok   RUN.json joint rc 0 | 0
ok   marks joint: process begin and end
ok   no master11.sh process
ok   tests_s11 digests unchanged
-- printed only
  t11/BUDGET.json | {"fake": 1}
  t11/runs/formal/stdout_20261006.txt | {"state": "fake", "seed": "20261006", "category": null} 
  t11/runs/formal/stdout_20261007.txt | {"state": "fake", "seed": "20261007", "category": null} 
  t11/runs/formal/stdout_20261008.txt | {"state": "fake", "seed": "20261008", "category": null} 
  t11/runs/formal/stdout_joint.txt | {"state": "fake", "seed": "joint", "category": null} 
  tree files 14 bytes 885
  state file t11/runs/formal/run/STATUS.json size 14
## dev32 formal outputs: compared 25, failed 0
~~~~~~

~~~~~~
ok   stored record | failed items 0
ok   DONE absent | failed items 1
ok   STOP present | failed items 1
ok   formal_check rc 1 | failed items 2
ok   a total failed 1 | failed items 1
ok   RUN.json rc 1 | failed items 1
ok   digests line lost | failed items 1
ok   master11 left | failed items 1
ok   cut record | failed items 11
## s59 selftest: compared 9, failed 0
~~~~~~

## 4 两个轮询

- `w02`（`s12\check\w02_poll_dev32.py`）只看 `t11/DONE`、`t11/STOP` 与 `master11.sh`；`master11.sh` 不在、又没有 DONE 时，隔 60 秒再读一次仍如此才报（`r14` 先读标记、后读进程表，两次之间写下 DONE 会被误看成“不在”）。看不出 dev32 卡住不动：`r14` 的进程表没有累计 CPU 时间，照 CL604 第 3 节不为此多取东西。各个时间值的依据写在它的开头注释里。钉住的清单（T18）与自检：

~~~~~~
fixed before start, 2026-11-23T19:49:33,834357500+08:00: w02 (dev32-only poll, CL604 2.2) after its selftest W02_poll_selftest.txt (10/0); sends r14 unchanged
85eaf7d1eca438f552aa0810d7d3acde6f3f0dffebbc59de43bc9c6bedc7b533 *check/w02_poll_dev32.py
98c5e59de7e9d3c631f5a44c24de73a39abb9677a206b4bbc6519faafb397910 *remote/r14_state_oneshot.sh
726641282550c79ebc06517ef98b63c2746b6675256fef3cd961a229f24d9a30 *records/W02_poll_selftest.txt
~~~~~~

~~~~~~
ok   stored output POLL_20261123_185531.txt | expected wait | got wait 
ok   stored output POLL_20261123_162429.txt | expected wait | got wait 
ok   marker t11/DONE | expected event | got event marker present: t11/DONE
ok   marker t11/STOP | expected event | got event marker present: t11/STOP
ok   master11 gone | expected gone | got gone master11.sh not in the process table and t11/DONE absent
ok   master11 gone, DONE present | expected event | got event marker present: t11/DONE
ok   dev33 markers present, master33 gone | expected wait | got wait 
ok   cut output | expected unreadable | got unreadable no complete output with rc 0
ok   rc not 0 | expected unreadable | got unreadable no complete output with rc 0
ok   marker line lost | expected unreadable | got unreadable marker line missing: t11/STOP
## w02 poll judge: compared 10, failed 0
~~~~~~

- `w03`（`s12\check\w03_poll_part3.py`，读 `s12\remote\r20_state_part3_oneshot.sh`）：事件是 `STOP_PART3` 或 `DONE_PART3` 出现、总控不在又没有 `DONE_PART3`（同样隔 60 秒再读）、连续三次读不到、窗口用完。窗口 160 次 × 900 秒，即 40 小时，依据：dev32 第 1 颗种子用了 34313 秒，三颗约 28.6 小时，之后 joint 与四步核对没有实测用时。它的自检用的是 `r20` 在 x07 留下的三棵假树上的输出（`s12\check\x08_rehearse_r20.py`；D 树补了一行进程表，代表正在跑）：

~~~~~~
ok   stored X08_r20_on_D_running.txt | expected wait | got wait 
ok   stored X08_r20_on_A_done.txt | expected event | got event marker present: t33s/DONE_PART3
ok   stored X08_r20_on_C_stopped.txt | expected event | got event marker present: t33s/STOP_PART3
ok   STOP_PART3 present | expected event | got event marker present: t33s/STOP_PART3
ok   DONE_PART3 present | expected event | got event marker present: t33s/DONE_PART3
ok   master gone | expected gone | got gone master33_part3.sh not in the process table and DONE_PART3 absent
ok   cut output | expected unreadable | got unreadable no complete output with rc 0
ok   rc not 0 | expected unreadable | got unreadable no complete output with rc 0
ok   marker line lost | expected unreadable | got unreadable marker line missing: t33s/STOP_PART3
## w03 poll judge: compared 9, failed 0
~~~~~~

## 5 我的失误与自行处理（说明 02 r2 B 节）

都是我自己的演练或核对工具出错，原因由打印出来的输出直接看到；每次都另存新文件、旧文件与它的输出原样留着：

1. 建树脚本 `x06` 第一次把假的 `formal_run.txt` 写了两次，以 FileExistsError 停下（`s12\records\X06_r19_rehearsal_run.txt`）→ `x06 r2`。随后两次 `s59` 只因记录不存在而报错（`S59_selftest_on_x06.txt`、`S59_on_x06.txt`）。
2. `x06 r2` 把脚本路径带着反斜杠传给 bash，被吞掉 → `x06 r3`；`x06 r3` 起的是 Windows PATH 上第一个 bash，即 WSL 的 bash，看不到 `D:` → `x06 r4` 指名 Git bash。这两次的记录与 `s59` 在它们上面的输出都留着（`X06_r2_*`、`X06_r3_*`、`S59_on_x06_r2/r3`、`S59_selftest_on_x06_r2/r3`）。前后五次重跑，各为一个不同的错；按说明 02 r2 B 节“一次重跑”的字面，这超出了，请你裁定是否要登记。
3. **`x06 r4` 查出 `r19` 的一个真错：** 没有末尾换行的文件（`RUN.json` 就是这样写的）会让结束记号 `<<` 粘在最后一行，`RUN.json` 读不出来；正式运行时也会这样 → `r19 r2`，每个 `<<` 前加一个空行。
4. `x06 r4` 加的假包装器行写成 `#rehearsal`，包装器的格式要数字；我对 `x06 r5` 的改正编辑没有生效（编辑前没有先读文件），`x06 r5` 照旧 → `x06 r6`。
5. `s59` 自检里 “RUN.json rc 1” 这一项改的是记录里第一个 `"rc": 0`，它在 `formal_run.txt` 里而不在 `RUN.json` 里；先前只因整体已失败才显得通过 → `s59 r2` 只改 `RUN.json` 那一段。
6. 第一次运行之前改过：`x07` 删去一段重复的定义；`s60` 补表。另外，我用 `sed -i` 原地改了我自己记忆笔记的索引一行（19:35）。

## 6 破坏性命令扫描（纪律第 12 条）

`s12\check\s60_scan_commands.py`（钉在 T21），由 `s56` 派生，窗口紧接 S56 的窗口；输出 `s12\records\S60_scan_part3_package.txt`（`ea7761948c83101650ec2c8391720e6d9e56b15a7abad6cbc7ae28870629e666`）：

~~~~~~
## counts {"1:OVERWRITE": 1, "1:REDIRECT": 13, "2:DELETE": 4, "2:OVERWRITE": 5, "2:REDIRECT": 52, "3:changed_or_failed_or_pending": 3, "3:created": 14}
~~~~~~

- 命令里的覆盖写 1 处：上面第 5 节第 6 条的 `sed -i`，改的是我自己的记忆索引。删除、移动、`kill`：0 处。重定向 13 处：都是 `set -C` 之下新建的钉住记录或脚本，或向我自己的记忆笔记追加。
- 脚本正文里的命中：旧的部署脚本 `r04_deploy.sh`（11 月 22 日已在 241 上跑过）及它带进去的文件；`r21` 的三处 `cat >`（`set -C` 之下，只写新建的 `tests_s12b`）；演练脚本 `x07`、`x09` 里的 `unlink`、`write_text`、`copyfile`，只动本机临时目录里的假树。
- 发往 241 的命令：0 次。`w02` 在后台每 15 分钟一次只读读取，不在命令表里。被标为失败的调用 2 次：`x06` 第一次运行（第 5 节第 1 条），以及那次没生效的编辑（第 4 条）。
- 已交付与已钉住的文件重算 97 个，不同 0 个。对已交付文件的写入：0 处。

## 7 接下来

- `w02` 报 `t11/DONE`：跑 `r19 r2` 一次、`s59 r2` 一次。通过，并且你已按 SHA 放行，就跑 `r21`、`r22`；起跑后（若你同意）起 `w03`。`s59 r2` 不符，或 `w02` 报 `t11/STOP`、`master11.sh` 不在又没有 DONE：保存原始输出，停下报告。
- `w02` 窗口用完而 dev32 还没做完：报出来，重起 `w02`。
