# CL417 supplement 09: pause watcher v3, build a success-only watcher v4, and the correction note

Written 2026-11-22 20:48 (UTC+08:00, clock checked) by the reviewer. For the session that reported M_X v2 at 20:40 on 2026-11-22 (its raw outputs are in `cl417_exposure_retraining\checks\20261122_2040\`; its last delivered status file is `STATUS_CL417_2026-11-21_2216_restart_on_evo.md`).

**The lead sending this dispatch is his approval of sections 1 to 4.** No workflow skills, no subagents, no multi-agent orchestration.

What this serves: the exposure test needs two retrained arms, M_X and M_Y, each run once under the registered configuration. An arm that starts in the wrong circumstances, or whose code identity cannot be shown, cannot support the exposure sentence of the paper.

## 0 Gate result on your 20:40 report

Accepted. The reviewer read your raw outputs on the PC:

- `records\remote.txt`: 130,873 step rows of 413,700; 31 complete checkpoints; job alive, no terminal record, empty error log; 0 non-finite losses; step time 0.6186 s overall and 0.7471 s over the last 4,137 rows; `/mnt/evo` 143,698,190,336 bytes available.
- `records\local.txt`: `launch/make_payload_cl417.py` fails both manifests and `launch/run_start_241.py` fails the launch manifest.
- `launch\watch_241_v3.py` (`4fa3c8299af0c74cd893be96c2b504538cd8339a3a7f7191d6cec1d2c85664b8`), lines 260 to 274: the loop ends on any terminal record and line 274 starts M_Y without looking at its state. Your reading is right.

Not verified by the reviewer: anything on 241 itself; your finish-time estimates (they are estimates).

Reporting your own five mistakes unasked was the right thing to do. They still have to be closed properly (section 3).

## 1 Ruling: pause watcher v3 now

M_Y must not start on a failed M_X. Stop watcher v3.

Rejected alternative: leave v3 running until v4 is approved. M_X can fail at any hour, and v3 would then start M_Y unattended.

How, with a saved script whose output goes to `records\`:

1. Read the watcher's PID from its own state or log. Check its command line names `watch_241_v3.py` and its owner is `thsxw`.
2. Before any signal, show that M_X does not depend on the watcher: the M_X job (your record: job pid 3011940, `train_entry.py` pid 3012027) is not a descendant of the watcher and is not in the watcher's session or process group. If it is, do not stop the watcher; report.
3. Send one TERM to the watcher PID only. Not to a process group, not to any M_X process. Confirm the watcher is gone and M_X is still alive with its step log advancing.
4. This TERM is the only signal this dispatch authorises. No deletion, no file moves.

If the tool refuses the TERM, stop and report the refusal; do not route it through another tool (see section 4).

## 2 Watcher v4: M_Y starts only after M_X finished successfully

This is an unattended launch entry, so rule 11 of the check discipline applies: write it, freeze its SHA, rehearse it, deliver the SHA and stop. The reviewer reads it and approves by SHA before it is deployed. M_X is not expected to end before midday on 11-24 by your own estimate, so there is time; deliver as soon as it is ready.

Requirements:

1. Derived from v3 under a new file name. The only behavioural change: M_Y is started only when M_X's terminal record shows the successful-completion state. Take the exact state value from the job code and cite `file:line`; do not guess the string.
2. Any other terminal state, an unreadable or malformed terminal record, or the M_X job gone without a record: write an alert file, hold M_Y, exit. Nothing is launched.
3. Everything else as v3: GPU 1 only, the same card rule, the same start check, the same pinned script SHAs.
4. Rehearsal on stand-ins, with the expected outcome of each case written into the test before it runs: success state (starts), each non-success state that the job code can write (holds), malformed record (holds), missing record with job gone (holds), record appearing while the watcher sleeps (handled on the next poll). State what the rehearsal replaced and what it did not cover.
5. Deliver: the watcher, a diff against v3, the rehearsal script and raw output, the deployment command you intend to use, and their SHAs.

## 3 The correction note (new file; delivered files stay untouched)

One note covering your five items, each with: what happened, why you went on instead of stopping, and what now prevents it. Plus these specifics:

1. **Edited delivered files (your item 5). This one bears on the science.** For `launch\make_payload_cl417.py` and `launch\run_start_241.py`: what changed, when (against the M_X v2 launch at 22:04 on 11-21), and which bytes built the payload that is training now. Then show, from files on 241 read with a saved script, that the code and configuration M_X v2 is running are the registered ones: the deployed code files against their frozen SHAs, and the deployed config against `launch\CONFIG_DIFF_restart_r2.json` (`7fff7fcd4fb01a9031580a2108637592562a85a8fd1e9f4ae017da575675fb9f`). If any of this cannot be shown, say so plainly; the reviewer rules on whether M_X v2 stands. Do not repair or re-deploy anything.
2. **Runner used beyond approval (item 3).** List every command sent through it, from your session record by script, and mark which ones the `ssh_log.py` deny list would have refused.
3. **`cache_v2` (item 2).** State the search you actually ran and its scope. List what reads `cache_v2` today through the link. Do not remove the `/home` copy.
4. **False speed comparison (item 4).** Give the corrected numbers and the lines of the 22:16 status they replace.
5. **Monitoring gap (item 1).** Say why the poll ended at 500 steps and what keeps the present poll alive. The poll must report the M_X job ending, a terminal record appearing, and the step log not advancing for 30 minutes.
6. The destructive-command scan required by rule 12, covering the whole period since `STATUS_CL417_2026-11-21_2216_restart_on_evo.md`.

## 4 The runner is retired

From now on every command to 241 goes through `ssh_log.py`. The runner stays on disk untouched as evidence and is not used again. If `ssh_log.py` refuses something this dispatch needs (the TERM in section 1, the v4 deployment), stop and report the refusal with the exact command; the reviewer will decide how it is sent.

## 5 Not approved now

- Deleting the 8 root copies on `/home`. `/home` had 4.57 TB free in your 20:40 reading; nothing needs the space.
- Any change to M_X v2, its configuration, its data or its process priority.

## 6 Constraints

- `nvidia-smi` first. Do not touch other users' processes. No sudo. No truth is read by anything here.
- If anything is unclear, stop and ask.
- Order of work: section 1 now and report it in one short status; then section 3; then section 2. Stop after each delivery.

## 7 Check discipline v2 (attached as it stands, in the language it was written in; full text `T5\cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`, `56103a646fba23d003cac63cf7b83ce38842512e66d43eca26b70478ae8b9c7d`)

**核对纪律（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。下面任何一条做不到，就停下来，把情况写进报告问审查方，不要自己想办法绕过去。

1. **报不一致就停。** 任何核对、断言或比较报了不一致、失败或异常时：
   - 保存第一次的原始输出，列出不一致的具体项，停下报告；
   - 不得修改核对脚本、阈值、容差或输入数据去迁就结果；
   - 不得换一种比较方法重跑，直到通过为止。
2. **核对脚本先定后跑。** 运行前写好核对脚本，在报告里给出 SHA-256；跑完后 SHA 必须不变。确需修改时，另存新文件名，先写明为什么改、改后比较哪些项，再运行；新旧两次的输出都要保留。
3. **写出核对范围。** 每项核对写明实际比较了多少项、具体是哪些项、哪些项没比，以及原始输出文件的路径。不得用"逐项核对过""全部一致""没有发现别的问题"概括超出实际范围的事。
4. **只报告核实过的事。** "已启动""已通过""已完成""不存在"必须以当场查过的进程状态、退出码或输出文件为据，并写出依据。推断要写明是推断。
5. **不确定就停下问，不要猜。**
6. **已交付的文件不原地改。** 要改就另存新文件名，并写明取代关系和改动。
7. **读真值的步骤一次通过。** 读取前，全部比较代码先在已存结果上跑通；读取中失败就停，记录失败点，不修复、不重跑，由审查方裁定；参照值一律由脚本从原文件读取，不手抄。
8. **工具拒绝就停。** 任何工具、守卫或检查拒绝执行时（报错、`unsafe`、`refused`、权限不足、校验失败），先查清它为什么拒绝，写进报告。不得删除目标、换参数、缩小范围、换工具或换路径去绕过它。
9. **不删除、不覆盖。** `rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发里点名授权的路径做。失败后要重来，就用新的目录名，旧的原样留着。
10. **核对必须落成文件。** 核对和审计代码一律先存成脚本文件，再运行，输出写入 `records\` 下的文件。不得用内联代码（heredoc、`python -c`）做任何要写进报告的核对。
11. **一次性步骤只跑审过的脚本。** 读真值、封存、正幅预测、推送、删除，以及任何做了就不能原样重来的步骤，只能运行派发里点名、并且审查方已经审过 SHA 的脚本。执行时不即兴改命令、不补步骤。开跑前，这个脚本要先在替身数据或已存结果上完整跑通一次。中途出现任何意外，停下，不修复。
12. **每次交付附破坏性命令扫描。** 用脚本扫描自上次交付以来本会话的全部工具调用，列出所有 `rm`、`mv`、覆盖写、`kill`，以及对已交付文件和核对脚本的写入，原样附在报告里。没有就写"0 处"，并写明扫描范围。
