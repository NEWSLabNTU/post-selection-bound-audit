# CL817 发行程序修订 09 r1 的补充（r5，取代 r4）：B3 改为跨线规则、CL286 的“运行中”信号、P6 的披露写法
Tier 1 - 如果这份条文写错，代价是 CL286 正式运行期间与其他线争用同一份开发集访问日志，CL286 的某一次应答报错，远端最长空等 24 小时，或者一次访问的记录不完整；恢复途径是条文随发行程序一起做跨家族终审、冻结前改正，其他线的工具改动由各自的审查会话核。
Action: none
写于 2026-12-01 13:05，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。本文件补充发行程序草稿 [C02]，不改它的字节；发行程序定稿时把本文件第 1–3 节并入。依据：负责人 12-01 00:28 的安排第 3、4 项（B3 改为跨线规则；P6 作为证据限制披露并标明让步）[N01]。r3 照把关记录 CL821（负责人 12-01 01:04 同意）改第 1–5 节：开访前条目的规则按保护对象改写（M5）、结束文件原子发布与 terminated 条件（M6）、completed 须有发布记录（M4）、构建与核对不用 -O（S4）、停留信号的责任（S5）[C22]。r5 照把关记录 CL837 改第 2、3 节：terminated 前须先用控制端重连对账，凡有开访证据的角色都要在正式日志里有编号（终审确认 CL835 的 MUST B）；`cl286_entries` 的角色与编号互不相同；信号停留时任何一方都可提请裁定 [C26]。r4 照把关记录 CL826 改第 2、3、4 节：结束文件的有效性统一、所有读方用同一判定（终审确认 MUST 4），terminated 的条件改为按事务记录核对而不是“目录为空”（MUST 3，审查方原写错），停留信号由执行方停下时当即报告 [C24]。r2 曾改第 1、4、5 节：照旧主审查会话 00:39 的核对意见，把访问条目分成两类——开访前必须先写的条目不能排队，这类访问本身要等；只有读后登记可以排队 [N07]。

## 1 B3 新条文（取代草稿第 29 行的 B3 [C03]）

> **B3（跨线排队与等待）。** 从 CL286 正式运行的“运行中”文件建立起，到同一次尝试的“结束”文件建立为止（第 2 节），这份开发集访问日志只由 CL286 的桌面控制端写。其他线（CL739、Wayformer CL812、CL417 以及其后任何会写这份日志的线）按条目的种类分两种做法：
>
> 1. **开访前必须先写的条目**（例如 CL812 的规定：访问日志条目在打开 H5 之前写 [C21]）不能排队。信号存在期间不写这类条目；条目没写成的访问不开始，等“结束”文件出现后照原程序先写条目、再开访。信号出现之前已经写好开访前条目的访问可以照常开访，因为 B3 保护的是这份日志，两个进程只读同一个开发集文件互不影响 [N09]；它此后要写的条目属于第 2 种。
> 2. **访问结束后才写的条目**（读后登记、读后补记，例如 CL739 的“读后登记” [C08]）可以排队：连同原始事件时间存进各自任务目录里的队列，“结束”文件出现后按原次序追加，每条写明原始事件时间与实际追加时间。
>
> 信号出现时已经打开开发集文件、正在进行中的访问照常做完；它此后要写的条目属于第 2 种，排队。B2（首条编号的核对）在启动前现读末号，不沿用 47、46 这两个旧值 [C04]。

理由：CL286 控制端以只共享读的方式独占打开日志 [C05]，遇占用只重试 20 次 [C06]，每次间隔 0.1 秒，之后报错，这次应答就失败，远端最长等 24 小时 [C07]。CL739 现在每结束一次尝试就用普通追加方式写一次 [C08][C09]。编号本身不冲突：CL286 追加时现读末号再加一 [C10]，CL739 的条目不编号 [C08]，规格也允许他人追加后重读 [C11]。所以要防的只有文件句柄相撞，用排队比用口头约定可靠：N 演练靠的是各会话事先确认不写 [C12]。

## 2 “运行中”信号：路径与格式

**目录：** `D:\Codex\2026-10-23\task-5\cl286_run_signal\`。每一次正式启动用一个子目录，第一次是 `attempt_01\`，依次编号，旧子目录保留，不改不删 [N02]。

**判定（其他线的工具照此读）：** 只要有任何一个 `attempt_*\` 子目录里有 `RUNNING.json` 而没有有效的 `ENDED.json`，就算“运行中”。`RUNNING.json` 存在但读不出或不是完整 JSON，同样算运行中。有效的 `ENDED.json` 指同时满足：完整 JSON；`line` 等于本线名；`attempt` 等于所在子目录名；`state` 为 ended；有 `ended_at`；`log_after` 有字节数与 SHA-256；`reason` 为 completed 时，`cl286_entries` 恰有 15 条，每条有角色、正整数编号与追加后摘要，且角色互不相同、编号互不相同；`reason` 为 terminated 时，`ruling` 有路径与摘要，`cl286_entries` 按实际已追加的条目填。任一不满足，按运行中处理。只有两种情况算不在运行：目录不存在；或每个含 `RUNNING.json` 的子目录都有有效的 `ENDED.json`。所有读这个信号的程序都用这一条判定，不另写简化判定 [N02]。

**`RUNNING.json`**（独占创建，写完立即 fsync，以后不改）：

```json
{
  "line": "CL286",
  "attempt": "attempt_01",
  "state": "running",
  "created_at": "<桌面时钟，带 +08:00>",
  "release_freeze_sha256": "<本次发行签署冻结记录的 SHA-256>",
  "bindings_sha256": "<正式绑定文件的 SHA-256>",
  "launch_ruling": {"path": "<启动裁定的完整路径>", "sha256": "<其 SHA-256>"},
  "writer": "CL286 executor launch step"
}
```

**`ENDED.json`**（先写同目录的临时文件并 fsync，再原子改名为 `ENDED.json`，所以文件一出现就是完整的；以后不改）：

```json
{
  "line": "CL286",
  "attempt": "attempt_01",
  "state": "ended",
  "ended_at": "<桌面时钟，带 +08:00>",
  "reason": "completed | terminated",
  "ruling": {"path": "<reason 为 terminated 时的裁定路径，否则为 null>", "sha256": "<或 null>"},
  "cl286_entries": [{"role": "A1", "number": 0, "after_sha256": "<...>"}],
  "log_after": {"bytes": 0, "sha256": "<...>"}
}
```

`cl286_entries` 照控制端每次追加的回执填（角色、编号、追加后摘要），来源是控制端自己的返回值 [C13]，不另读另算。

## 3 CL286 一侧的次序

1. 启动前的只读条件（执行方读数，与其他启动条件一起报）：各线审查会话的书面确认文件都在，确认其工具已按第 4 节排队，文件里写明工具路径与 SHA-256；缺一份就不启动 [N03]。
2. 独占创建 `attempt_NN\RUNNING.json`（字段见第 2 节），写完 fsync。
3. 等 120 秒；然后读日志两次，相隔 60 秒，字节数与摘要须相同，把这两次读数独占写入同目录的 `LOG_BEFORE.json`（字段：两次读数的时刻、字节数、SHA-256）。两次不同，说明有工具没有照第 4 节排队：停下报告，不启动，`RUNNING.json` 保留，由审查方裁定 [N04]。
4. 发行程序第 7 行的 P8 启动留存 [C14]，然后照启动裁定运行控制端。
5. **结束：** 三件都成立后，执行方按第 2 节原子发布 `ENDED.json`，`reason` 为 `completed`：控制端返回 0；本次控制端证据目录里有 `publication.json`，其中记的报告摘要等于取回的 `REPORT_CL286.md` 的摘要；15 次访问的日志条目都已追加并有编号。控制端返回 0 而缺 `publication.json`，按第 6 步的停下处理 [N10]。
6. **停下的情形**（控制端报错、应答超时、写出停止报告）：`RUNNING.json` 照旧保留，其他线继续排队，因为接续时还要追加本线的条目。`ENDED.json` 只在两种情况下写：同一次尝试接续完成（`completed`），或负责人裁定这次尝试终止（`terminated`，写明裁定文件）。terminated 的裁定须写明四项执行方读数：(1) 远端这次运行的进程已不在；(2) 裁定前，执行方已用控制端的 `--attach` 对这次运行做过一次重连对账，并给出这次对账的控制端证据目录 [C27]；(3) 对账之后，远端运行目录里凡留下开访证据（opened、draft、actual、interrupted 任一文件）的角色，在正式日志里都有编号的条目 [N13]；(4) 控制端待追加事务目录（`access_log_pending` 下本日志对应的子目录）里的每一条记录，其条目字节已完整出现在正式日志中该记录的偏移处，即控制端的恢复检查无需补写任何字节 [C23][C25]。远端连不上、做不了这次对账时，不能裁定 terminated：信号保留，由负责人另行决定 [N13]。终止之后若再启动，用新的 `attempt_NN`。其他线排队的时间因此可能有几天，条目带原始事件时间，不丢信息 [N05]。`RUNNING.json` 在场而本线并未在运行（未启动即停、失联、待接续）时，执行方停下时当即报告，本线审查会话收到报告即提请负责人裁定接续或终止，此外每次把关时也核对一次；执行方掉线无法报告时，任何会话或负责人发现信号停留，都可以提请裁定；不按文件年龄自动释放 [N11]。

**数字的来由：** 第 4 节要求其他线从读信号到关闭日志不超过 60 秒；CL286 在创建后等 120 秒，是这个上限的两倍，所以“检查时还没有信号、写到一半时信号出现”的写入，只要该要求成立，就在 CL286 第一次碰日志之前已经结束。第 3 步相隔 60 秒的两次读数用来抓不守这个上限的工具 [N04]。

## 4 对其他线工具的要求（性质，不规定写法；由各线审查会话改并核）

1. 每一次打开日志之前读一次第 2 节的判定；运行中或读不出就不打开日志。
2. 判定为不在运行时，从读判定到写完关闭不超过 60 秒；超过就放弃这次写入，下次重新判定。
3. **开访前条目：** 访问入口在写开访前条目之前读判定；运行中就不写条目，也不开始这次访问，等待或退出由各线自己的程序决定。
4. **读后条目：** 运行中就进队列。队列存在各自任务目录的文件里，进程重启不丢；每条带原始事件时间。按第 2 节判定为不在运行之后，按原次序追加，每条写明原始事件时间与实际追加时间；已经追加过的不重复。
5. 必须失败的情形：信号文件在场时，这个工具对日志的打开次数必须为 0；有开访前条目的入口，在信号文件在场时写出的开访前条目数必须为 0。

## 5 适用范围

本条从 CL286 修订 09 的正式运行开始适用，不追溯。它限制两件事：写这份日志；开始一个开访前条目尚未写成的访问。其他线的训练、前向，以及不需要开访前条目的运行不受限制 [N06]。各线哪些访问属于第 1 种，由各线审查会话按其派发原文认定 [N08]。

## 5a 构建与核对（S4）

发行构建与独立核对用 `python -B`，不加 `-O`，且环境变量 `PYTHONOPTIMIZE` 未设置；执行方把实际命令行与该变量的读数记进构建记录 [N12]。

## 6 P6 的披露写法（照讨论材料第 2 节理由 1；这是让步）

**让步说明：** 本来要的是“演练中真实 H5 打开次数实测为零”。现有证据做不到：守卫在已取回的完整日志里拒绝候选为 0 [C15]，比较输出自报零次打开 [C16]，但日志不能把每个子进程的受守卫时段对上 [C17]，补充 02 已决定不再取证 [C18]。所以论文与报告只写“在守卫范围内没有观察到”，不写“实测为零”。

报告与论文方法节的英文写法：

> In the full-scale synthetic rehearsal, the Python audit guard installed for the rehearsal recorded no denial in the retrieved logs, and the comparison step reported zero openings of the development file. Because the retrieved logs do not attribute the guarded interval of every child process, we report this as the absence of observed openings within the guard's scope, not as a measured count of zero. Formal accesses were counted by the production access path, which allows one opening per role and checks the digest of the whole development file at the first opening.

最后一句的依据：每个角色第二次打开即报错 [C19]，A1 首次打开时核整文件摘要 [C20]。

```claims
N01 | nocode | 负责人在本会话 12-01 00:28 的安排，原话在对话里
N02 | nocode | 本文件规定的信号格式，尚无代码实现
N03 | nocode | 审查方写的启动前条件
N04 | nocode | 审查方的时序推导与停止条件
N05 | nocode | 审查方对排队时长的说明
N06 | nocode | 适用范围说明
N07 | nocode | 旧主审查会话 12-01 00:39 的核对意见，经负责人转来
N08 | nocode | 分工说明
N09 | nocode | 审查方的判断：B3 的保护对象是日志文件（CL821 对 M5 的处置）
N10 | nocode | 本条文规定的结束条件，不是对现有代码的断言
N11 | nocode | 责任条文
N12 | nocode | 构建记录的要求
N13 | nocode | terminated 的第二、三项读数与对账要求是本条文的要求，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C03 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 29 | contains "其他任务不得向同一正式日志追加"
C04 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 28 | contains "首条预计编号 47"
C05 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 32 | contains "open_file(str(path), 0xC0000000, 1, None, 3, 0x80, None)"
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 31 | contains "for retry in range(20)"
C07 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 56 | contains "24 小时"
C08 | line | T5\cl800_cl739_real_run_dispatch\STATUS_CL800_STEPS_1_2.md | 63 | contains "访问日志新条目不编号"
C09 | line | T5\cl800_cl739_real_run_dispatch\exec\tools\append_access_log_cl800.py | 57 | contains "with open(LOG, 'ab') as f:"
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 100 | contains "number = last_number(previous) + 1"
C11 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 145 | contains "若读末号与提交之间已有他人追加"
C12 | line | T5\cl579c_cl286_n_launch_ruling\LAUNCH_CL286_N_R2C.md | 12 | contains "不向正式访问日志追加"
C13 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 121 | contains "'number': number, 'before_sha256': before"
C14 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 7 | contains "P8 新增启动留存"
C15 | line | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md | 25 | contains "0 denial candidates"
C16 | line | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\REPORT_CL286_N_FINAL_r1.md | 24 | contains "real_HDF5_opens=0"
C17 | line | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md | 29 | contains "does not positively identify every guarded child's coverage interval"
C18 | line | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_02.md | 12 | contains "No further SSH retrieval, tracing or rerun of N is needed"
C19 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 137 | contains "second open in one role"
C21 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | 35 | contains "访问日志条目在打开前写"
C22 | sha | T5\cl821_cl286_gate_cl819_review\GATE_CL821_CL819_REVIEW.md | 28711e9355b7d9a1b9b6062ef0d6cff0e8713b6ee909517982834fba604884bc
C23 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 128 | contains "access_log_pending"
C24 | sha | T5\cl826_cl286_gate_cl825_review\GATE_CL826_CL825_REVIEW.md | aaceeb3a3f420750503fe52a02fea29f2d7d0fcc02fc186947b90f8240e9ef6a
C25 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 178 | contains "if not entry.startswith(tail):"
C26 | sha | T5\cl837_cl286_gate_cl835_review\GATE_CL837_CL835_REVIEW.md | e24c1a4265bfd12e51e5cc669a8bf3f3b875964ce958861531bdb8e01dea3de0
C27 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 589 | contains "previous = connection.rpc('reconcile', identity)"
C20 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 158 | contains "first-open H5 identity mismatch"
```
