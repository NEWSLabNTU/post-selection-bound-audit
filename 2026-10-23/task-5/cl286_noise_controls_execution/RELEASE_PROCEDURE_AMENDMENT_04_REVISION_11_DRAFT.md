# CL842：修订 11 发行程序草稿，未执行

本草稿取代修订 09 r1 发行程序草稿；旧文件保留。本次只写草稿和源码候选清单，不批准、不执行发行构建、冻结、v3、安装、部署、正式预检或真值阶段。

路径修正：构建输出、初次核对、安装供应根及安装后核对全部统一到本任务的 `amendment04_revision11_candidate/amendment04_release_reviewed_rev11`；核对提取根统一到同一候选目录下的 `amendment04_release_verify_rev11`。安装程序的规范生产任务根仍是原任务根。构建器要求输出在候选 TASK 之内，故不能改为生产任务根下的旧 `_01` 目录。程序中的两个安装供应根断言同时更新。执行前新输出目录必须不存在。

P8 新增启动留存：本轮不改生产代码。未来每次获准真值启动/接续之前，以绑定的 241 生产解释器只读取得 Python、numpy、h5py 三个版本及解释器绝对路径、UTC+08 时间；原始 stdout、stderr、退出码、脚本前后摘要保存在新的本机 `startup_records/<派发指定ID>/`。先 nvidia-smi；查询无真值读取、无服务器写入。版本不符后续派发要求或查询失败即停止，不借用历史查询替代当次记录。

下列两个文件只供后续复审，尚未执行：

- 启动记录驱动：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_driver.py`；SHA-256 `235b396e2d62ad6e8676fc79205e1d656cac52ef7c48bbcb4af863e96353e854`。
- 只读远端查询：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_query.py`；SHA-256 `33e29ac7d28c22c251c0819f3d9653462831ca80633c937cd42a924fc74de49f`。

未来获准后先运行驱动，参数 `--record-id` 取该次启动派发的唯一 ID，`--config-sha` 取已冻结配置摘要，`--query-sha` 固定上列查询摘要。完成记录后再运行对应控制端命令。正文保留的安装/恢复代码块须先原样落成独立脚本，记录 SHA，获审后方可执行；本草稿不构成对这些一次性操作的批准。

限制：历史打分 numpy 版本查不到（P1 关闭）；小夹具 L<=1、P32 空不能证明全规模收益文件。P14 全规模设计须另行批准才能运行。发行方还须审查本轮补证的全部停止项、P13 启动时限证据、全规模演练结果，再提供独立审批。

# Amendment 04 修订 11：可复现发行程序（仅候选，未执行）

本文件依据 CL838 / CL842 修订 11，取代 RELEASE_PROCEDURE_AMENDMENT_04.md 的源码身份和后续发行命令；旧文件、旧源码快照及三份停止报告均保留。新候选位于 amendment04_revision11_candidate，独立最终差异复审及另行发行批准之前不得构建正式发行、冻结或部署。本轮只生成源码清单和这份程序，不生成审批记录、正式 tar、冻结或 v3。

历史与来由：修订 09 r1 候选相对修订 08 只改 cl286_roles.py、cl286_truth.py、cl286_controller.py；其中 r1 相对原修订 09 仅改控制端第 208 行。修订 11 相对修订 09 r1 的发行源码成员仅 cl286_truth.py 的摘要不同。正式 config.json 与其他受保护文件逐字节不变。发行构建器与独立核对器是原字节副本，放在新候选任务根的 amendment04/tests 下，确保其 TASK 指向本次候选；不会从旧候选目录意外构建旧代码。快照和程序的精确 SHA 见本轮报告及记录。

新增操作条件：

- A2：1 TB 容量线不变。放行时记录 paths.run、paths.data 对应文件系统的 df 和可用字节，由审查方按其他任务的写入速率决定余量；运行中只读观察。本轮即时查询记录在 amendment04_revision08_checks/records/probe_before.stdout.txt，不能当作未来放行时的可用空间。
- A3：放行前只读比对 H5 大小与 mtime；不提前读 H5 内容或计算整文件摘要。
- B2：当前审查裁定首条预计编号 47、“上条 46”；放行前由脚本读取 access_start.json 的 last，与正式日志当时最后一个编号比较。该未来核对尚未执行，不改写正式日志。
B3 执行条文原文（出处：cl817_cl286_release_b3_p6/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md，第 1–3 节；以下原文中的编号引用与章节号均指该补充）。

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

- 控制端监测：包外只读检查每 60 秒读取远端心跳及回执、应答元数据，同一待应答回执超过 3 分钟未应答即报警。脚本及渠道在放行前另定，本轮未实现。
- CL308 第二波、CL417 训练优先；先 nvidia-smi，执行使用 nice 19、best-effort 7，不动其他用户进程、MPS 或系统设置。

未来另行获准后，下列条文适用于对应步骤：

- 构建与独立核对均用 `python -B`，不加 `-O`，环境变量 `PYTHONOPTIMIZE` 未设置。将实际命令行和该变量的实测读数记入构建记录。（出处：B3 r5 第 5a 节。）
- 构建中途失败时保留半截输出目录及原始输出。先写明处置，再用新的输出目录重建；不覆盖或复用半截输出目录，不读取任何标签。（出处：cl821_cl286_gate_cl819_review/GATE_CL821_CL819_REVIEW.md，S3。）
- 每次真值启动和接续前，只读记录本机 D 盘的实际剩余字节数，须达到已绑定配置的 `desktop.free_bytes`（80,000,000,000 字节）；正式预检按同一下限检查。（出处：修订 11 的 amendment04/config.json 的 desktop.free_bytes 和 amendment04/cl286_preflight.py 的 desktop_checks。）
- 每次真值启动后，在 241 只读记录本次真值进程实际的 I/O 调度类别与级别，绑定进程身份和观测时间；与 best-effort 7 不符时交审查方处理。（出处：cl821_cl286_gate_cl819_review/GATE_CL821_CL819_REVIEW.md，S1。）
- 真值启动前，在 241 只读复跑 CL822 第 B 部分同一表格检查。核对 amendment04_revision10_cl822_tables/check_tables.py（SHA-256 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64），三颗种子的各项观察与判据均须与该目录 stdout.txt（SHA-256 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57）逐项相同；差异停报。（出处：CL822 第 B 部分的脚本与原始输出、CL821 的 M3。）

以下沿用发行、校验和安装纪律，并更新到本轮候选及精确源码摘要；命令均为未来另行获准之后使用。


Source snapshot: D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json; SHA-256 e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3

Builder: D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py; SHA-256 133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4

Independent verifier: D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py; SHA-256 a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4

Candidate task root: D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate

No RELEASE_APPROVAL_REV11.json has been generated. A later independent approval must pin source_snapshot_sha256, builder_script_sha256, verifier_script_sha256, approved_by, builder, reviewer, review_reference and signed_at; the release scripts enforce these fields.


## 精确成员与排除项

下表是待复审的完整源码成员集合；tar 另增加唯一生成成员 `amendment04/manifest.json`。manifest 只列 `amendment04/` 内的源文件相对路径，覆盖全部生产导入模块、vendor、配置与内部依据。外部两份 T8 依据列于完整成员表，独立校验。所有测试、构建/核对脚本、历史 manifest、pycache、日志、接续载荷、冻结记录、绑定文件和本回报均排除，避免自引用。tar 不允许目录项、软/硬链接、重复名、绝对路径或 `..`。

| tar 源码成员 | 审查候选 SHA-256 |
|---|---|
| `amendment04/authority/CODE_FREEZE_CL286.md` | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` |
| `amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| `amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` |
| `amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` |
| `amendment04/cl286_analysis.py` | `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e` |
| `amendment04/cl286_constructed.py` | `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba` |
| `amendment04/cl286_controller.py` | `c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af` |
| `amendment04/cl286_preflight.py` | `86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85` |
| `amendment04/cl286_roles.py` | `84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed` |
| `amendment04/cl286_runtime.py` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` |
| `amendment04/cl286_truth.py` | `eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed` |
| `amendment04/config.json` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` |
| `amendment04/vendor/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `amendment04/vendor/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `amendment04_authority/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md` | `417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a` |
| `amendment04_authority/PROMPT_CL286_AMENDMENT_04_DISPATCH.md` | `25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798` |

## 后续获准后的命令与顺序

1. 审查方确认 CL838 / CL842 修订 11 独立最终差异复审通过并发布审批记录 SHA；执行方先验证所有上列 SHA。保留旧包、旧记录和当前候选；新输出目录必须不存在。
2. 已批准源码 → manifest → 确定性 tar（mtime=0、uid/gid=0、mode=0644、排序成员）→ 含 manifest/tar 摘要、构建/审查身份、审批引用及时间的签署冻结记录 → 引用该冻结的 v3。
3. 在本机 PowerShell 执行下面命令。`APPROVAL_SHA_FROM_DISPATCH` 必须替换为后续派发的摘要；未给定就不得执行。输出仅到新目录，绝不覆盖旧发行。

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\RELEASE_APPROVAL_REV11.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json' --snapshot-sha e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3 --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --output 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_release_reviewed_rev11'
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py' --release 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_release_reviewed_rev11' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\RELEASE_APPROVAL_REV11.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json' --snapshot-sha e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3 --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --extract-new 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_release_verify_rev11' --tree 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_release_verify_rev11'
```

4. 原复审会话独立运行第二条核对命令：核对 manifest 的完整成员集合、tar 每项类型/路径/字节/SHA，限定新任务目录才提取，再核对已安装的本机树。审查方另将源码候选每一项直接与本机源码文件比较，防止候选或脚本被替换。构建器自身也在写出前比较整个源集合和每个摘要；任何新增/缺失/变动都失败。
5. v3 与 v2 逐字段比较：只改顶层 `freeze_sha256`；在 `files` 新加 `authority_amendment04_dispatch` 与 `authority_amendment04_transport` 两条，其 path/SHA 必须等于配置最后两份 T8 依据。其余值（包括 CL168 许可、种子、数据路径、历史摘要、容量与训练规则）全部相等。构建器不读取任何真值、结果或远端输入。
6. 输出是 `manifest.json`、`amendment04_deploy.tar`、`CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`RELEASE_INPUTS.json`；执行方把全部摘要、确切命令、环境、身份及逐成员核对结果写入后续发行回报。冻结 JSON 身份块的 signed_at 必须由构建器在实际生成冻结记录时取当前带时区时间；source_approved_at 单独保留审批记录 signed_at。批准人、构建者、核对者、审批引用及四份 SHA（审批、源码快照、构建器、核对器）必须与独立钉住的审批逐项一致。核对器拒绝未来或早于源码批准的冻结时间。生产 freeze_time 与回执格式保持原样。

## 运行位置与安装

**修订 05 操作员规则（本节后文的重装条件受这两条进一步限制）。**

1. 安装只做一次，在正式预检之前，且服务器上不存在本任务的远端运行。已有分离运行正在等待时，没有新派发不得重新安装；即使冻结与绑定完全相同也不例外。
2. 安装前操作员列出六个目标（amendment04、amendment04_authority、CODE_FREEZE_CL286_AMENDMENT_04.md、BINDINGS_CL286_TRUTH_v3.json、amendment04_deploy.tar、RELEASE_INPUTS.json），逐项记录存在性与属性，确认没有链接或 junction；在任务根执行 `dir /AL` 须显示没有此类项目，并保存完整列举结果。路径防护仍保留，链接案例因本机需要提升权限而不运行；不以 junction 替代测试。

以下是后续获准发行后的运行合同，本次修订 03 不执行正式构建、冻结、安装或部署。

**唯一桌面运行位置。** 控制器固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py`，其解析后的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`。预检、真值阶段、`--attach`、`--continue` 以及每次桌面重启后的接续均使用这个绝对路径。代码的 `Path(__file__).resolve().parent.parent` 得到该任务根，`task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'` 因而恰好指向正式日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`；与当前工作目录或控制器会话时间戳无关。不得迁移任务根、日志或其解析目标，不得通过另一副本或新建链接替代这个位置。

**安装前提与工具位置。** 原第 40–41 行的构建和核对命令都是安装前命令；第 41 行的 `--extract-new` 只用于首次创建核对树。先完成原文要求的独立审批、发行核对和全成员提取核对，确认没有其他本地安装、恢复或控制器进程并发使用这些路径。失败后必须运行下方恢复程序且成功，才能再运行任何控制器命令；不得用安装历史中的控制器充当启动器。远端分离进程正在等待时，只准使用该运行原来的同一冻结、同一绑定重新安装，且下方恢复程序须先在本次隔离测试中证明有效。安装和恢复均不停止、不重启、不发信号、不联系远端运行。

首次安装前的原包含 reviewed builder/verifier。安装程序将精确核对过的 verifier 保存在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py`，固定 SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`；以后安装直接复用该副本。已有该文件但摘要不同即在任何写入前停止，不覆盖。后续构建的保留源码/工具根明确为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\installation_history\FIRST_INSTALL_ID_FROM_DISPATCH\originals`：builder 和 verifier 分别在其 `amendment04\tests\release_revision01.py`、`amendment04\tests\verify_release_revision01.py`。FIRST_INSTALL_ID 是首次归档含 tests 原包的安装 ID，不能猜最新 ID；先核对 builder SHA `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` 和上述 verifier SHA。后续构建须有新派发，重新确认该归档根的完整源码、依据、审批和输出位置；不能从不含 tests 的当前运行包推断工具路径，也不能直接照搬第 40 行的旧工具路径。

**暂存、记录、替换。** 六个安装目标是 `amendment04/`、`amendment04_authority/` 及根目录的 `CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`amendment04_deploy.tar`、`RELEASE_INPUTS.json`。第一步完成全部发行、核对树、摘要、原目标和 verifier 检查。程序逐个对词法路径组件使用不跟随链接的 lstat；仅 FileNotFoundError 代表缺失，任何重解析点（包括悬空项）都拒绝。供应根及全部祖先在 resolve 前检查，随后要求固定规范任务根、固定发行/核对目录和包含关系，明确拒绝 access_log_pending 内的目标。普通缺失根文件仍可安装。操作期间需保持这些路径无并发改动；程序不是对恶意并发替换路径的锁定协议。

第二步在 `installation_history/<ID>/staging/` 复制全部新内容，逐一检查完整文件/目录集合与 SHA 并 fsync 文件，未成功前不移动生产目标。开始暂存前先持久保存只读用途的 `ORIGINAL_STATE.json`，记录六目标的原存在性、类型、全部文件摘要和目录集合；这不是开始移动的许可。暂存成功后才发布并 fsync `JOURNAL.json`，记录原状态、预期新状态、每项目标 moved_out/moved_in 和下一步 intent；首次 rename 前它必须存在。原目标逐一移到 `originals/`，对应暂存目标逐一移回规范位置；每次 rename 前写 intent、之后更新结果，更新以临时文件 flush/fsync 后原子替换。最终写 `INSTALLED_FILES.json` 并将日志标记 installed。已核对 verifier 也先复制到本安装历史并核对/同步，日志发布后、六目标首次 rename 前放到 release_tools。

安装 ID 必须新建；四个摘要占位符必须来自后续独立派发。旧发行/核对树、v1/v2、运行记录和报告保留原位；旧六目标保存在本次 originals 中。`access_log_pending/` 与正式日志完全不属于安装/恢复清单，不创建、替换、移动、删除或读取其中内容。v3 本机副本不代表远端部署。

```powershell
$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
$ReviewedRelease = Join-Path $TaskRoot 'amendment04_revision11_candidate/amendment04_release_reviewed_rev11'
$VerifiedTree = Join-Path $TaskRoot 'amendment04_revision11_candidate/amendment04_release_verify_rev11'
$InstallId = 'INSTALL_ID_FROM_DISPATCH'
$ReleaseInputsSha = 'RELEASE_INPUTS_SHA_FROM_DISPATCH'
$ManifestSha = 'MANIFEST_SHA_FROM_DISPATCH'
$FreezeSha = 'FREEZE_SHA_FROM_DISPATCH'
$BindingsV3Sha = 'BINDINGS_V3_SHA_FROM_DISPATCH'
@'
# CL286_INSTALL_SEQUENCE_BEGIN
import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lexical(value):
    path = Path(value)
    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
    for part in list(reversed(path.parents)) + [path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
                'reparse entry: ' + str(part))
    return path

raw_task = lexical(sys.argv[1])
canonical = lexical(CANONICAL_TASK).resolve(strict=True)
task = raw_task.resolve(strict=True)
require(task == canonical and task.is_dir(), 'noncanonical task root')
pending = task / 'access_log_pending'

def safe(value):
    path = lexical(value)
    resolved = path.resolve(strict=False)
    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
    return path

def present(path):
    safe(path)
    try:
        return path.lstat()
    except FileNotFoundError:
        return None

def sha(path):
    safe(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot(path):
    info = present(path)
    if info is None:
        return dict(exists=False)
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            item = present(child)
            require(item is not None, 'entry disappeared')
            relative = child.relative_to(path).as_posix()
            if stat.S_ISDIR(item.st_mode):
                directories.append(relative)
                walk(child)
            else:
                require(stat.S_ISREG(item.st_mode), 'not a regular file')
                files[relative] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def durable(path, value):
    safe(path)
    temporary = safe(path.with_name(path.name + '.writing'))
    with temporary.open('wb') as stream:
        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)

def sync_files(path):
    state = snapshot(path)
    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
    for member in paths:
        with safe(member).open('r+b') as stream:
            os.fsync(stream.fileno())

def tag_path(tag):
    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
    return safe(task / 'installation_history' / tag)

require(len(sys.argv) == 9, 'task release tree ID inputs manifest freeze bindings required')
release = lexical(sys.argv[2]).resolve(strict=True)
tree = lexical(sys.argv[3]).resolve(strict=True)
safe(release); safe(tree)
require(release == task / 'amendment04_revision11_candidate/amendment04_release_reviewed_rev11', 'unexpected reviewed release root')
require(tree == task / 'amendment04_revision11_candidate/amendment04_release_verify_rev11', 'unexpected verified tree root')
tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
require(all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required')
history = tag_path(tag)
require(present(history) is None, 'installation ID already exists; restore it before using a new ID')
history_root = safe(task / 'installation_history')
if present(history_root) is not None:
    for old in history_root.iterdir():
        safe(old)
        plan_path = safe(old / 'ORIGINAL_STATE.json')
        if present(plan_path) is not None:
            journal_path = safe(old / 'JOURNAL.json')
            require(present(journal_path) is not None, 'unfinished installation: ' + old.name)
            prior = json.loads(journal_path.read_bytes())
            require(prior.get('phase') in ('installed', 'restored'), 'restore unfinished installation: ' + old.name)

# All source, digest, target and tool guards finish before any mutation.
require(sha(release / 'RELEASE_INPUTS.json') == inputs_sha, 'release inputs SHA')
inputs = json.loads((release / 'RELEASE_INPUTS.json').read_bytes())
members = inputs['members']
require(isinstance(members, dict) and members, 'empty members')
for name, digest in members.items():
    parts = PurePosixPath(name).parts
    require(parts and parts[0] in NAMES[:2] and len(parts) > 1 and '..' not in parts
            and '\\' not in name and ':' not in name and not name.startswith('/')
            and PurePosixPath(name).as_posix() == name, 'invalid member')
    require(re.fullmatch(r'[0-9a-f]{64}', digest), 'invalid member SHA')
require(members.get('amendment04/manifest.json') == manifest_sha, 'manifest member SHA')
require(inputs['freeze_identity']['manifest_sha256'] == manifest_sha, 'manifest identity SHA')
new = {}
observed = {}
for name in NAMES[:2]:
    new[name] = snapshot(tree / name)
    require(new[name].get('kind') == 'directory', 'missing package tree')
    observed.update({name + '/' + k: v for k, v in new[name]['files'].items()})
require(observed == members, 'verified member set/bytes differ')
require(sha(release / 'manifest.json') == manifest_sha, 'release manifest SHA')
roots = dict(zip(NAMES[2:], (freeze_sha, bindings_sha, inputs['freeze_identity']['package_sha256'], inputs_sha)))
for name, digest in roots.items():
    new[name] = snapshot(release / name)
    require(new[name] == dict(exists=True, kind='file', sha256=digest), 'root file SHA: ' + name)
before = {name: snapshot(task / name) for name in NAMES}
stable = safe(task / 'release_tools' / 'verify_release_revision01.py')
source_tool = stable if present(stable) is not None else safe(task / 'amendment04/tests/verify_release_revision01.py')
require(snapshot(source_tool) == dict(exists=True, kind='file', sha256=VERIFIER_SHA), 'reviewed verifier SHA differs')
for name in NAMES:
    for folder in ('staging', 'originals', 'interrupted_new'):
        safe(history / folder / name)

history.mkdir(parents=True)
plan = dict(version=1, task_root=str(task), installation_id=tag, before=before, new=new)
# This immutable pre-staging inventory permits recovery if staging dies before JOURNAL exists.
durable(history / 'ORIGINAL_STATE.json', plan)
stage = safe(history / 'staging'); stage.mkdir()
for name in NAMES:
    destination = safe(stage / name)
    if name in NAMES[:2]:
        shutil.copytree(tree / name, destination)
    else:
        shutil.copyfile(release / name, destination)
    require(snapshot(destination) == new[name], 'staged bytes differ: ' + name)
    sync_files(destination)
require({name: snapshot(task / name) for name in NAMES} == before, 'production changed while staging')
if present(stable) is None:
    temporary_tool = safe(history / 'reviewed_verifier.py')
    shutil.copyfile(source_tool, temporary_tool)
    require(sha(temporary_tool) == VERIFIER_SHA, 'copied verifier SHA')
    sync_files(temporary_tool)
(history / 'originals').mkdir()
(history / 'interrupted_new').mkdir()
journal = dict(plan, phase='staged', intent=None,
               targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
durable(history / 'JOURNAL.json', journal)
if present(stable) is None:
    stable.parent.mkdir(parents=True, exist_ok=True)
    # Windows rename refuses to overwrite an existing destination.
    os.rename(temporary_tool, stable)
require(sha(stable) == VERIFIER_SHA, 'stable verifier SHA')
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    require(snapshot(target) == before[name], 'target changed before rename: ' + name)
    if before[name]['exists']:
        journal.update(phase='installing', intent=dict(action='move_out', target=name))
        durable(history / 'JOURNAL.json', journal)
        target.rename(archived)
        journal['targets'][name]['moved_out'] = True
        journal['intent'] = None
        durable(history / 'JOURNAL.json', journal)
        require(snapshot(archived) == before[name], 'archived bytes differ')
    journal.update(phase='installing', intent=dict(action='move_in', target=name))
    durable(history / 'JOURNAL.json', journal)
    safe(stage / name).rename(target)
    journal['targets'][name]['moved_in'] = True
    journal['intent'] = None
    durable(history / 'JOURNAL.json', journal)
    require(snapshot(target) == new[name], 'installed bytes differ')
require({name: snapshot(task / name) for name in NAMES} == new, 'installed set/bytes differ')
durable(history / 'INSTALLED_FILES.json', dict(task_root=str(task), verified_members=members,
        root_files=roots, preserved_before=before, installed=new, verifier_sha256=sha(stable)))
journal.update(phase='installed', intent=None)
durable(history / 'JOURNAL.json', journal)
print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
# CL286_INSTALL_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
if ($LASTEXITCODE -ne 0) { throw 'Installation failed; run restore successfully before any controller command' }
```

**失败后的恢复。** 使用失败那次的安装 ID。恢复先检查原始清单及日志的一致性，并检查所有实际目标/归档。若暂存中断而 JOURNAL 尚未发布，程序先确认六个生产目标仍与 ORIGINAL_STATE 完全一致，再据它建立恢复日志；此时没有开始过生产 rename。若已移动，按归档和实际目标核对 rename 是否已生效，不能仅信最后一次已提交的布尔值。把任何已放入的完整或部分新目标保留在同次历史的 `interrupted_new/`，将已归档原件移回，未移动过的原件保持原位，并逐一验证六目标的原存在性、原文件字节摘要及目录集合。保留暂存残片、原始清单及日志供审查，不清理 pending 或日志。恢复自己的每一步也先持久记 intent、再 rename、再更新；中断后可重新执行相同恢复命令，已完成的再次执行只核对、不改文件。没有开始暂存的极早中断也不触碰生产目标。恢复完成前禁止换 ID 绕过未完成安装；恢复成功后才可用新 ID 重试。

```powershell
$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
$InstallId = 'FAILED_INSTALL_ID_FROM_DISPATCH'
@'
# CL286_RESTORE_SEQUENCE_BEGIN
import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lexical(value):
    path = Path(value)
    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
    for part in list(reversed(path.parents)) + [path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
                'reparse entry: ' + str(part))
    return path

raw_task = lexical(sys.argv[1])
canonical = lexical(CANONICAL_TASK).resolve(strict=True)
task = raw_task.resolve(strict=True)
require(task == canonical and task.is_dir(), 'noncanonical task root')
pending = task / 'access_log_pending'

def safe(value):
    path = lexical(value)
    resolved = path.resolve(strict=False)
    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
    return path

def present(path):
    safe(path)
    try:
        return path.lstat()
    except FileNotFoundError:
        return None

def sha(path):
    safe(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot(path):
    info = present(path)
    if info is None:
        return dict(exists=False)
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            item = present(child)
            require(item is not None, 'entry disappeared')
            relative = child.relative_to(path).as_posix()
            if stat.S_ISDIR(item.st_mode):
                directories.append(relative)
                walk(child)
            else:
                require(stat.S_ISREG(item.st_mode), 'not a regular file')
                files[relative] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def durable(path, value):
    safe(path)
    temporary = safe(path.with_name(path.name + '.writing'))
    with temporary.open('wb') as stream:
        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)

def sync_files(path):
    state = snapshot(path)
    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
    for member in paths:
        with safe(member).open('r+b') as stream:
            os.fsync(stream.fileno())

def tag_path(tag):
    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
    return safe(task / 'installation_history' / tag)

require(len(sys.argv) == 3, 'task installation-ID required')
tag = sys.argv[2]
history = tag_path(tag)
require(present(history) is not None, 'installation history missing')
plan_path = safe(history / 'ORIGINAL_STATE.json')
if present(plan_path) is None:
    # No stage/rename can precede publication of ORIGINAL_STATE.
    require(all(p.name == 'ORIGINAL_STATE.json.writing' for p in history.iterdir()), 'missing original inventory')
    print(json.dumps(dict(restored=True, no_installation_started=True)))
    sys.exit(0)
plan = json.loads(plan_path.read_bytes())
require(plan['version'] == 1 and plan['task_root'] == str(task) and plan['installation_id'] == tag, 'wrong original inventory')
require(set(plan['before']) == set(NAMES) == set(plan['new']), 'wrong target set')
before = plan['before']
journal_path = safe(history / 'JOURNAL.json')
if present(journal_path) is None:
    # Staging was interrupted. No production rename is possible before durable JOURNAL.
    require({n: snapshot(task / n) for n in NAMES} == before, 'unjournaled production change')
    journal = dict(plan, phase='staging_interrupted', intent=None,
                   targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
else:
    journal = json.loads(journal_path.read_bytes())
    require(all(journal[k] == plan[k] for k in plan), 'journal/inventory mismatch')
    require(set(journal['targets']) == set(NAMES), 'journal target set')

# Validate every path/tree before restore mutations; reconcile an interrupted rename
# from the actual archive/target locations, not just the last committed boolean.
for name in NAMES:
    archived = safe(history / 'originals' / name)
    actual = snapshot(archived)
    target_state = snapshot(task / name)
    snapshot(history / 'interrupted_new' / name)
    if actual['exists']:
        require(before[name]['exists'] and actual == before[name], 'original archive differs: ' + name)
    elif before[name]['exists']:
        require(target_state == before[name], 'original absent from both places: ' + name)
    if actual['exists'] or not before[name]['exists']:
        require(not (target_state['exists'] and present(history / 'interrupted_new' / name) is not None), 'preserved-new destination occupied')
if journal['phase'] == 'restored':
    require({n: snapshot(task / n) for n in NAMES} == before, 'restored state changed')
    print(json.dumps(dict(restored=True, already_restored=True)))
    sys.exit(0)
safe(history / 'interrupted_new').mkdir(exist_ok=True)
journal.update(phase='restoring', intent=None)
durable(journal_path, journal)
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    preserved = safe(history / 'interrupted_new' / name)
    has_original = present(archived) is not None
    if has_original or not before[name]['exists']:
        if present(target) is not None:
            journal['intent'] = dict(action='preserve_new', target=name)
            durable(journal_path, journal)
            target.rename(preserved)
            journal['targets'][name]['moved_in'] = False
            journal['intent'] = None
            durable(journal_path, journal)
        if has_original:
            journal['intent'] = dict(action='restore_original', target=name)
            durable(journal_path, journal)
            archived.rename(target)
            journal['targets'][name]['moved_out'] = False
            journal['intent'] = None
            durable(journal_path, journal)
    require(snapshot(target) == before[name], 'restored bytes differ: ' + name)
    journal['targets'][name].update(moved_out=False, moved_in=False, restored=True)
    durable(journal_path, journal)
require({n: snapshot(task / n) for n in NAMES} == before, 'final restored state differs')
durable(history / 'RESTORED_FILES.json', dict(restored=before, original_inventory_sha256=sha(plan_path)))
journal.update(phase='restored', intent=None)
durable(journal_path, journal)
print(json.dumps(dict(restored=True, record=str(history / 'RESTORED_FILES.json'))))
# CL286_RESTORE_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $InstallId
if ($LASTEXITCODE -ne 0) { throw 'Restore failed; do not run any controller command' }
```

**安装后独立核对。** 安装成功且下列核对成功后，才可运行后面的任何控制器命令。若是失败恢复到原版，则须用原版自己的已批准发行/审批/快照/v2 与此相同命令形式核对原任务根，不得拿失败新发行去核对旧版。此处与第 41 行使用相同的固定 release、approval、snapshot、v2 及摘要；只改为保留 verifier，删除 `--extract-new`，把 `--tree` 设为规范任务根。本次测试只验证参数，不运行核对器。

```powershell
# CL286_POST_INSTALL_VERIFY
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py' --release 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_release_reviewed_rev11' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\RELEASE_APPROVAL_REV11.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json' --snapshot-sha e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3 --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
if ($LASTEXITCODE -ne 0) { throw 'Installed verification failed; do not run any controller command' }
```

**四种模式的精确命令。** 后续派发给出 `FREEZE_SHA_FROM_DISPATCH`、`BINDINGS_V3_SHA_FROM_DISPATCH` 和接续用的 `RUN_ID_FROM_DISPATCH`。下列路径与已核对 config 的 desktop.python、launch.work 一致；真值运行 ID 为 `truth_run_01`，预检接续使用原预检 ID，`--attach`/`--continue` 会按 ID 自动区分。每次重启后仍使用同一控制器绝对路径和原身份；不得把接续改成一个新的默认启动。

```powershell
# CL286_MODE_PREFLIGHT
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --preflight
# CL286_MODE_TRUTH
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json'
# CL286_MODE_ATTACH
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --attach RUN_ID_FROM_DISPATCH
# CL286_MODE_CONTINUE
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --continue RUN_ID_FROM_DISPATCH
```

**禁止其他运行副本。** 发行输出目录、验证提取目录、tests、安装历史及任何其他位置的控制器，一律不得对正式日志运行。代码并没有硬编码本生产目录的普遍拒绝开关；错根副本可能读错日志，也可能对同一日志使用另一待补目录，不能依赖其偶然报错来代替这个禁止条款。操作员在运行前核对解析后的控制器路径、任务根、冻结/绑定身份和下项键值，不符即停止。

**运行核对清单。** 不导入控制器，按其第 88–89 行表达式计算：`hashlib.sha256(os.path.normcase(str(Path(r'D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md').resolve())).encode('utf-8')).hexdigest()[:16]`。本机重算结果为 `bab5f9d644f49b8a`；规范路径为 `d:\codex\2026-10-23\task-5\cl149_seed2_usability_gate\dev_truth_access_log.md`。每次安装、重启与接续记录该键，以及持久待补目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\bab5f9d644f49b8a`。安装不清空它；存在正式待补事务时保留原字节，让同根真值阶段的对账恢复，预检只读并按现有规则停下。

**停止后的操作员回报。** 按 2026-11-20 12:42 裁定，每条“不确定访问”消耗 15 次授权预算中的一个名额。物理打开次数仍为未知，不能为了记预算把 opens 改为 1，也不能把 null 当成 0；该名额不回收，该角色不替换、不补开、不重开。N 为此前消耗预算的访问加上每条不确定访问的一次，停止回报由操作员明确列出相关角色，并使用汇总行 `budget used: N of 15; physical opens: unknown for <roles>`。例如仅 A1 不确定时写 `budget used: 1 of 15; physical opens: unknown for A1`。此为人工回报约定，不改变生产代码、计数器或 15 次预算。


## 后续部署核对

未来启动时须重新只读确认训练状态；后续派发如获准部署，第一条远端命令仍是 `nvidia-smi`。本次没有执行。届时先上传到新的本任务自建校验目录；先核对 tar 与审批 SHA，再用同一独立核对器的 `--tree` 对本机及远端安装树逐成员核对，不能直接覆盖旧包。远端执行标准形式：

```text
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl286_noise_controls_execution/release_tools/verify_release_revision01.py --release NEW_REVIEWED_RELEASE_DIRECTORY --approval INDEPENDENTLY_PINNED_RELEASE_APPROVAL.json --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot APPROVED_SOURCE_REVIEW_CANDIDATE.json --snapshot-sha e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3 --v2 PRESERVED_BINDINGS_CL286_TRUTH_v2.json --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree NEW_TASK_OWNED_INSTALLED_TREE
```

上述远端解释器必须以已批准 `config.launch.python` 为准（本地核对后填入命令）；目录参数须在后续发行派发中给出绝对路径并核实属于本任务。独立核对者须记录两份 T8 依据在两端的摘要一致；按后续派发逐条重核允许读取的非真值绑定 SHA，不能用本次源码字符串检查冒充远端实测。未获得所需非真值输入读取权限或资料就停止，不能跳过。实际文件系统、SSH、训练身份、容量和 a–j 预检仍需后续真实环境验证；truth 必须另行派发。
