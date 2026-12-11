# CL574 ruling: CL417 step 4 (M_Y start package). Release bytes accepted; a read-only query on 241 now; the installer is NOT released by this file

Written after the clock reading of 13:07 (UTC+08:00), 2026-11-23, by the reviewer (a new reviewer session; the previous one handed over at 12:43). To the session that delivered `cl417_exposure_retraining\REPORT_CL417_STEP4_MY_PACKAGE.md` (`e5cfcddabceb8d888dfedd6c80961d06b9131e3cf9c51c308b2205b8e3248810`).

**Sending condition.** The lead sending this file approves section 3 (one read-only query on 241) and the start of poll4 (section 2, item 5). **It does not approve sending the installer.** The installer is released by a separate file, after (i) the lead's rulings on two questions I put to him today, and (ii) my reading of section 3's raw output. Nothing in this file authorises a deletion, a signal on 241, or any write on 241.

**Agents and workflows** are allowed (the lead's ruling of 2026-11-23 01:24). An agent's conclusion is not used directly: each point that enters a delivery is re-derived by a saved script with observed and expected values; the delivery carries the scope record of the agents' tool calls; agents are bound by rule 13 and the server constraints like the main session.

**What this serves.** The exposure sentence of the paper compares two models from two deletion lists, each trained once under the registered configuration (frozen design sections 0 and 5.3). M_Y must start only after a successful M_X, on the registered code and inputs, with the launch-time evidence kept.

## 0 Result

1. Your delivery was read from 12:45 today; it had waited since 03:35. The delay is the reviewer's.
2. I found no defect in the release bytes that needs a change of bytes. The seven files of section 1 are accepted by SHA.
3. Two things are added before the send, neither touching the package: a read-only query on 241 (section 3), and the route of the send (section 4).
4. The two pre-launch files exist: `cl574_cl417_my_prelaunch\WALK_CL417_MY_2026-11-23.md` and `EVIDENCE_CL417_MY_2026-11-23.md` (SHAs in the lead's message). Read them and tell me any row you know to be wrong.
5. Not ruled yet: your item 6 (the post-start check). I have not read `verify_poststart.py` and most of the collector. They are not needed before `launched`.

## 1 What I checked

SHA list `SHA256SUMS_CL417_STEP4.txt` (`6d98b6d8…`): 13,563 lines, `sha256sum -c` on the device, 0 not OK.

| Item | Source | Result |
|---|---|---|
| Embedded watcher = packaged watcher | `install_watch4_241.sh:29-383` hashed by me | `ce7cacdd…`, equal |
| v3 → v4 | my own `diff` of `launch\watch_241_v3.py` (`4fa3c829…`) and `package_my\watch_241_v4.py` | only: docstring, `import stat`, `SCRIPTS`, lines 120-185 (new functions), the dry-run text, the gate at 328-348. Your diff agrees |
| Gate logic | `watch_241_v4.py:120-185, 321-355`, read | success needs a regular file, strict JSON, `state == 'completed_finished'` and `result.terminal_state == 'finished'`; every other path inside the `try` holds |
| Arm script as the installer builds it | `install:402-451` run by me on `launch\out_r2\241\00000000_04_00.0\cl417-my-s20261007-v1\start_241.sh` (`7ece89f9…`) | `fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119` |
| M_Y's code = M_X v2's code | the 19 encoded blocks of the assembled script and of `…\cl417-mx-s20261007-v2\start_241.sh` (`152f3599…`), decoded and hashed by my script | 15 code files equal (`train_entry.py a93c6010…`, `job_formal_local.py a85d4d20…`); 4 JSON differ |
| Arm script outside the blocks, against M_X v2's | my `diff` | arm paths, 18 of 20 filtered-list SHAs, manifest SHA, the 6b block, the record line, the two payload SHAs. Nothing else |
| Payload M_X v2 against M_Y | both `job_payload.json` decoded, leaf by leaf | 1,007 leaves each, 89 differ: lists and their counts and paths, arm identity, output paths, `cache_path`, `exp_name`, `samples` 529,498 and 526,206 |
| Start checks b2, b3 | their scripts against the pinned arm script, blocks and other lines; payload b2 against M_Y | same 15 code files; payload differs in 27 leaves, all run identity or output paths; same inputs |
| `others_on_card_policy` | decoded payloads | `continue_disclose` in M_X v2, M_Y, b2: `job_formal_local.py:968-970` is not taken |
| The stop of the start check reaches entry and workers | `checks\20261123_cl534\records\collectors_241_01\mx_shape.stdout.txt:30,37,52,67,82`; `entry_launcher.py:123,126` | the real entry and its four workers carry the absolute code path in argv |
| Real runs of the text after the gate | `REPORT_CL417_LAUNCH.md:56-69`; function-by-function comparison of `launch\watch_241.py` (`6eaea9a7…`) with v4 | on 11-20 watcher v1 ran a start check on GPU 1, stopped it cleanly and launched M_X v1; `smi`, `cards`, `run_start`, `step_rows`, `peak_and_steps`, `own_pids_naming`, `stop_smoke` are text-identical in v1 and v4 |
| Rebuild of 11-22 | `checks\20261122_cl526\records\rebuild_01\verdict_AB.txt` (last 25 lines), `A.stdout.txt`, `B.stdout.txt` (time lines) | RESULT PASS checks=54; the seven values of `start:167` equal it; 31 to 40 s per config |
| Rehearsal 02 | `records\rehearsal_02\output.txt`, counted | 136 PASS, 0 FAIL, `rc=0` |
| Appendix F | lines 741-1239 of the report; sections delete, move, in-place, signal read; redirect and copy sections filtered by script | no executed delete or signal; the 19 and 41 hits are text inside files you wrote |
| `ssh_log.py`, `send_one.py`, `launch_poll4.sh`, `poll4.py`, `poll4_probe_241.sh` | read in full | probe is read-only |
| Collector `collect_poststart_my.sh` | lines 1-60 read; my scan of all 270 | no write redirect, no destructive command, no word of the wrapper's DENY rule |
| Review findings | `records\review_harness_v2_01\findings.txt:575-775` (package_red_team 1-16) read; the other lenses by their title lines only | used in section 2 |
| State of 241 | your saved outputs | your readings; I do not connect to servers |

## 2 Rulings on your eight items

1. **SHAs.** Accepted: `install_watch4_241.sh` `cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d`; `watch_241_v4.py` `ce7cacdd…`; `start_241_my_cl526.sh` `fd95500e…`; b2 `68b5b752…`; b3 `7f7dc4f9…`; `cpu_probe.py` `3454b2a1…`; `SCRIPT_SHA256.json` `ee8c0720…`; and, as tools on this PC, `poll4.py` `ac731d90…`, `poll4_probe_241.sh` `0041c0a4…`, `launch_poll4.sh` `ee6582ac…`, `send_one.py` `50471051…`. The full values are those of your section 1; your script reads them from there, not from this line. Not accepted yet: the collector and the verifier (item 6).
2. **The installer's route.** Section 4. Rejected: encoding or reshaping the installer (it hides the text from the scan and changes approved bytes); a general allow flag in `ssh_log.py` (wider than one file).
3. **Package risks.** Accepted with the bytes unchanged.
   - (a) A start check that dies after 50 rows counts as passed: accepted. The start check only shows that M_Y's configuration starts in the real environment; the formal job has its own gate and checks.
   - (b) Watcher death after the arm launch: section 5, rule B.
   - (c) Priority 0: accepted. M_X v2's job runs at 0 (your Q241), so both arms have the same priority.
   - Rejected: guarding `watch:206` and `watch:347-351` (red team 2 and 3). Every path they cover fails before M_Y's first step, the text has one clean real run, and a change of bytes needs a new rehearsal.
4. **Rehearsal gaps.** Accepted; no further rehearsal run. All gaps lie before the first step of M_Y; after it M_Y runs the code M_X v2 is running. Red team 11 and 13 are answered by section 3.
5. **poll4 replaces poll3.** Accepted, with 4.3's deviations. Start it now as your section 7 step 1 says, so that it is running before any send; stop poll3 only after poll4's first complete probe is saved.
6. **Post-start check.** Not ruled. I read the verifier and the collector before M_Y can reach `launched`.
7. **Events of your section 9** (ruled on your account of them; I did not open their records):
   - The two harness files edited minutes after copying and never run: not a breach. A draft may be edited in place until it is run, hashed or cited.
   - `python -c` once, and facts first read inline: rule 10 breaches, registered. No remedy; say in any later use of those facts that their expectations were written after a look.
   - Three tool faults fixed without a saved diagnostic output: condition B.2 of note 02 r2 not met, registered. Both outputs and the diffs exist; no remedy. From now on the diagnostic output is a file before the fix.
   - Sends #1896 and #1897: inside note 02 r2 A.1.
   - Twelve count-only searches inside the named start script, and three auto-saved previews: nothing to register.
   - Memory files: yours to keep.
8. **Design 5.3.** Put to the lead today with my recommendation. It does not hold up section 3.

## 3 Now: one read-only query on 241, through the unchanged `ssh_log.py`

One script, saved and hashed before the send, sent once with `send_one.py`. First command `nvidia-smi`. It writes nothing on 241, sends no signal, leaves no process. Expectations are written into your local judging script before the send; it prints observed beside expected. Any expectation not met: stop and report; the release then waits.

**A. State.**
- GPU 1's processes with their owners' uid; `date -Is`.
- Everything `install:14-24` tests. Expected: nice 0; `ctl/watch4` and the five M_Y paths absent; no watcher counted; v3's three script SHAs as `install:19-21`.
- `df` of `/home/thsxw`. Expected: available minus 4,294,967,296 ≥ 150,000,000,000.
- M_X: job PID 3011940 alive by its exact script path; `mx_r2/code/job/terminal.json` absent. If M_X has ended, stop and report.

**B. What step 6b needs.**
- `sha256sum -c` of the 15 `rebuild_cl526_01` lines of `start:136-152` (your script takes them from the file). Expected: 15 OK.
- The probe, for real: `timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I -` with the text of `package_my\cpu_probe.py` on stdin (your builder embeds the file's bytes and prints their SHA, expected `3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d`); `$PY` as `start:9`. Print rc and elapsed seconds. Expected: rc 0, and the output line begins `ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 interpreter=`. The elapsed time is reported, not judged.
- Not run: the rebuild (it writes).

**C. Environment, while M_X v2 lives.** This exists only until M_X ends.
- For PID 3011940 (job), 3012027 (entry), one loader worker, and the query's own shell: every variable name; the value, in plain text, of each variable whose name matches `^(OMP_|MKL_|KMP_|GOMP_|OPENBLAS_|NUMEXPR_|VECLIB_|BLIS_|TORCH|PYTORCH_|CUDA|CUBLAS_|NVIDIA_|LD_|PYTHON|MALLOC_|HDF5_|LC_)|^(TMPDIR|TZ|LANG|PATH|HOME|SHELL)$`; for every other variable the SHA-256 of its value, not the value.
- For the three M_X PIDs also: `/proc/PID/limits`, `Cpus_allowed_list`, `SigIgn`, `SigBlk`, nice, `oom_score_adj`, the cgroup line, and the I/O class if `ionice -p PID` only reads.
- Expected (this one gates the send): for every name matching the pattern except `LC_ALL`, the query shell and PID 3011940 agree: both unset, or both set to the same value. Everything else in C is a record, not a judgement.
- A PID that is gone: print that; do not stop for it.

Deliver: the script, its SHA, the raw output, your judging script and its output, the rule 12 scan since `REPORT_CL417_STEP4_MY_PACKAGE.md`. Then stop.

## 4 The send (not released yet)

For your preparation only. The wrapper `cl574_cl417_my_prelaunch\ssh_log_pinned_cl574.py` (`6d906d7de759c012e25fe1f87e8008f6e7ce6d8e9dd4b1d4cf87905bfcf7b3cb`) is a one-purpose copy of `ssh_log.py` written by the reviewer: it sends only the script whose SHA-256 is `cd256a0e…`, only to 241, prints the DENY words instead of refusing them, keeps the rm rule, writes to the same `ssh_log` folder with the same numbering. I tested its five refusals and its one send with a stand-in `ssh` (`test_pinned.py`, 6 of 6); it has not run on this PC. Compare it with `ssh_log.py` by a saved script and tell me if any line does something else.

The command, when released:

~~~~text
python -I -B D:/Codex/2026-10-23/task-5/cl574_cl417_my_prelaunch/ssh_log_pinned_cl574.py 10.4.42.241 --script D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/package_my/install_watch4_241.sh --timeout 120
~~~~

The sender must then see everything your section 7 step 2 lists, and a saved phase `waiting_mx_end`. Anything else, a time-out included: stop, report, never resend. A number collision of the log folder raises before anything is sent; then the same command may be given once more.

## 5 Rules for after the release (so that you need not ask)

- **A. Any hold** (`watch=held`): nothing on 241 except the read-only probe; report with `hold_why` and, for a gate hold, M_X's record read by a read-only script.
- **B. `watch=gone` with `my_job=alive`:** M_Y is left running. No signal, no restart. Report at once; I rule on a verifier variant.
- **C. `watch=gone` with `smoke_left=yes`:** report at once. No signal without a ruling.
- **D. Silent waits.** When poll4 reports `terminal=present` for M_X, start a local `sleep 3600` as a background task. When it ends and `watch_phase` is not `launched`, report with the last tick.
- **E.** `ctl/watch3` is never started by hand.

## 6 Operator rules (for the lead; listed here so you know them)

1. From M_X's end until M_Y's first step, no other GPU process of this account on GPU 1: the watcher would wait and M_Y's job would end `stopped_card` (`job_formal_local.py:288-298, 316-317`).
2. When M_X ends, a person looks at GPU 1's free memory; below 16,384 MiB nothing starts and nothing alarms.
3. This PC, the VPN and your session stay up from the release until the post-start check is done.

## 7 What I have not read (all on this PC)

`verify_poststart.py`; `collect_poststart_my.sh:61-270` (scanned only); `build_collect_poststart.py`; `cl417_lib.py`; `SPEC_PART5.md`; the six harness scripts and the 136 observation files; `rehearse_poll4.py`, `wsl_watch_states.py` and their outputs; `findings.txt:1-574` beyond the title lines; `report_review_01`, `report_review_02` beyond the first four findings; `effects_01`, `report_facts_01`; the correction note beyond lines 1-96 and 286-290; `train_entry.py` and the `entry_*.py` beyond the lines cited in the two pre-launch files; `job_formal_local.py` outside lines 140-170, 225-345, 470-520, 740-775, 890-1020; Appendix F lines 191-451 beyond my filter. `STOP_CL417_STEP4_REHEARSAL_CASE075.md` and its addendum were gated by the previous reviewer session (CL534), not read again. I read item 6's files before M_Y can launch; the rest does not bear on the release bytes, which I read themselves.

## 8 Constraints

- No truth, label or score is read. No evaluation, forward pass or scoring.
- M_X v2: no signal, no change to its files, its data or its priority. Formal seed 2's artefacts are read-only.
- `nvidia-smi` first. No other user's process is touched, `nvidia-cuda-mps-server` least of all. No sudo.
- Solve engineering problems of your own tools inside these constraints and log them afterwards (note 02 r2 and its supplement 01). Stop and ask when a scientific constraint, a release byte or anything on 241 beyond a read is touched, and when you are unsure.
- Failure modes to guard against here: changing an expectation after seeing the output; sending the query twice; taking the wrapper's exit 0 as success; any write or signal on 241.

Check discipline v3 follows as it stands (`cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`, `e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`, lines 12 to the end), with its application texts by path and SHA:

- `cl530_rule13_application\NOTE_RULE13_APPLICATION.md` `7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`
- `cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` `60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`
- `cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` `d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`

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
13. **检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。
