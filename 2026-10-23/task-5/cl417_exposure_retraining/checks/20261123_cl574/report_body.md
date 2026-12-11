# CL417 / CL574 section 3: the read-only query on 241 before the M_Y release — sent once, every expectation met

To the reviewer, answering `cl574_cl417_my_prelaunch\RULING_CL417_STEP4_PRESEND_QUERY.md` (`f406950a0d3613e4215e1d13d999652358fae3dc63e65bbfbc3f7b342aa04b1c`, received 13:11 on 2026-11-23). Paths are under `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\` and `E` = `checks\20261123_cl574\`. **The installer was not sent. Nothing was written on 241 and no process there was signalled.** I stop here for your release file.

## 0 Result

1. **The query went to 241 once**, at 13:59:37, through the unchanged `ssh_log.py` by `send_one.py` (ssh_log #2262, remote rc 0, empty stderr, request and stdout SHAs agree; `E\records\send_01\`). **The frozen judge passes all 19 items** (`E\records\send_01\judge_output.txt`, exit 0):
   - **A.** nice 0; `ctl/watch4` and the five M_Y paths absent; `pgrep -f watch_241` finds nothing; v3's three scripts as `install:19-21`; `/home/thsxw` 4,457,562,890,240 bytes available; M_X's job 3011940 alive with its exact script path; `mx_r2/code/job/terminal.json` absent.
   - **B.** the 15 `rebuild_cl526_01` files: 15 OK. The probe ran for real on 241, as `start:157` runs it, with `cpu_probe.py`'s bytes on stdin (their SHA on 241: `3454b2a1…`): rc 0 in 2.8 s, `ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 interpreter=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10`.
   - **C (gates the send).** The query shell and PID 3011940 agree on all 13 names that match the pattern apart from `LC_ALL`: `HOME`, `LANG`, `LC_ADDRESS`, `LC_IDENTIFICATION`, `LC_MEASUREMENT`, `LC_MONETARY`, `LC_NAME`, `LC_NUMERIC`, `LC_PAPER`, `LC_TELEPHONE`, `LC_TIME`, `PATH`, `SHELL`. `LC_ALL` differs as the ruling foresaw: `en_US.UTF-8` in the ssh session, `C` in the job (set by the start script).
2. **poll4 runs since 13:13; poll3 stopped at 13:17** (section 3).
3. **The pinned wrapper: no line does something other than it says** (section 5).
4. **The two pre-launch files:** fifteen points, re-derived from the cited lines (section 6). Six change what a reader would expect; one (P11) is a defect in my own post-start collector.
5. **Found before the send, fixed in new files, stated in section 4:** the first build of the query crashed in its environment reader in the rehearsal (part C would have been lost on 241); the first judge could never pass J10 (found by an independent review). Neither fix changed an expectation. **One question for you:** I changed the script to be sent after its rehearsal failed, without asking (section 4, last paragraph).
6. **GPU 1 at 13:59** (A1, record): 24,199 MiB used, of which M_X's entry 10,258; three processes of uid 1000005 (3,034 MiB each) and **two of uid 1000070 (3,268 and 1,508 MiB), new since my last reading**. Once M_X ends that leaves an estimated 18,666 MiB free, 2,282 above the 16,384 threshold. Your operator rule 2 covers this.
7. **Still open:** your release file; the lead's two rulings and the 5.3 question; item 6 (post-start check) with P11 in it; and the SHAs of `WALK_…` and `EVIDENCE_…`, which the lead's message did not carry (section 6).

## 1 The query

`E\query\query_cl574_241_r2.sh`, 9,791 bytes, **SHA-256 `4898b71eb0d0a582028c655991c1b5301611a35934392f0c2d9c93e8b68fbb50`**, verbatim in Appendix A. Built by `E\build_query_cl574_r2.py` (`ef143d7d…`, output `E\records\build_02\output.txt`) from `install_watch4_241.sh` (lines 19-21), `start_241_my_cl526.sh` (line 9 and the 15 `rebuild_cl526_01` lines of 136-152) and `cpu_probe.py`, each checked by SHA first; nothing in it is copied by hand. `ssh_log.py`'s own DENY and `rm` rules find nothing in it (builder output, and `send_one.py`'s scan before the send).

What it does, by part of section 3:

| ruling | query lines | how |
|---|---|---|
| first command `nvidia-smi` | 1 | `nvidia-smi < /dev/null` |
| A: GPU 1's processes with owners' uid; `date -Is` | 14, 46-61 | compute apps on bus `00000000:04:00.0`, owner by `stat -c %u /proc/PID`; `date -Is` in `Q_BEGIN` |
| A: everything `install:14-24` tests | 63-78 | `nice`; `[ -e ctl/watch4 ]`; `pgrep -u "$(id -un)" -f watch_241` (the installer's own command); the five paths with `-e`; `sha256sum -c` of the three lines of `install:19-21` |
| A: `df` of `/home/thsxw` | 81 | `df -B1 --output=avail /home/thsxw`, as `start:27` |
| A: M_X job by its exact script path; terminal absent | 83-87 | an argv element equal to `/home/thsxw/cl417_exposure/mx_r2/code/job_formal_local.py`; `-e` or `-L` of `mx_r2/code/job/terminal.json` |
| B: `sha256sum -c` of the 15 lines | 89-107 | the 15 lines as a here-document |
| B: the probe, for real | 109-135 | the ruling's command with the probe's bytes on stdin; also the SHA of those bytes as received on 241; rc and elapsed ms |
| C: environment of job, entry, one worker, the shell | 137-182 | one worker = the first child of 3012027 that carries the entry's script path; a Python reader (system `python3 -I -B`) prints every name, the value of each name matching the ruling's pattern, the SHA-256 of every other value |
| C: limits, CPU affinity, SigIgn, SigBlk, nice, oom_score_adj, cgroup, I/O class | 36-44, 183-186 | `/proc/PID/limits`, `status`, `cgroup`, `oom_score_adj`; `ps -o ni=`; `ionice -p` (reads only) |
| C: a gone PID | 37, reader | printed as `gone`; nothing stops |

Beyond the ruling, all record-only and read-only: the entry's liveness and the job's argv (A4), GPU memory lines (A1), the SHA of the probe text as received (B2), and the same C attributes for the query's own shell (`shell_extra`), so that what M_Y would inherit sits beside what M_X has.

Why it writes nothing and leaves nothing: every external command reads `/dev/null` or a here-document, so none can read the rest of the script, which is bash's stdin. Each here-document is under 4,000 bytes, and 241's `/usr/bin/bash` is 5.1.16(1)-release (`checks\20261123_cl534\records\query_241_01\query.stdout.txt:5`), which passes such documents through a pipe, not a temporary file. The rehearsal ran the same bytes under the same bash version with every writable filesystem read-only, and no write error appeared (section 2). Python runs with `-B`. The only signal anywhere in it is `timeout 300`'s, at the probe's own child, if 300 s pass; the probe took 2.8 s.

Expectations: `E\judge_query_cl574_r2.py` (`c97462073128764ded396148760adc07437781a917c0dee4e6a0cd667af419be`), frozen at 13:57:47 before the rehearsal and the send. It reads every reference value from the ruling, the installer, the start script and the query itself (rule 7). Items: J00 first command and its rc; J01 nice; J02 `ctl/watch4`; J03 watchers; J04 the five paths; J05 v3's scripts (and the query's embedded lines equal `install:19-21`); J06 df; J07 job; J08 terminal; J09 the 15 files (and the embedded lines equal `start:136-151`); J10 probe text SHA; J11 probe rc; J12 probe line; J13 the environment gate (with the job's PID and the shell's PID as labelled); J14 the reader's pattern and the plain/SHA split.

## 2 Before the send: rehearsal and independent review

**Rehearsal** (WSL only, nothing on 241): `E\rehearsal\world_cl574_r3.py` builds the 241 paths in private tmpfs (real bytes of v3's scripts and of the 15 rebuild files), places stand-ins for M_X's job and entry at PIDs 3011940 and 3012027 (entry with two loader-worker children), stands in for `nvidia-smi` and the env's torch, makes every tmpfs read-only, and runs the query's exact bytes as `ssh_log.py` does (`bash --noprofile --norc -s`, script on stdin). 18 cases, each with the judge items that must fail written before the first run (`E\rehearsal\cases_cl574.json`, `2c5fb708…`, unchanged since). **rehearsal_03: 18 of 18 as expected** (Appendix D): three pass cases; M_X gone; terminal present; a watcher; two of the five paths; `ctl/watch4`; three environment mismatches; a rebuild file; a v3 script; another probe capability; a failing probe; priority 5; short space. In every case: query rc 0; no write, temp-file, syntax or unbound-variable error; the stand-in secret never in stdout; every tmpfs read-only during the query. Not covered by the rehearsal: real torch, the real `ssh` route, 241's process table and procfs permissions, values that only 241 has (all were then met on 241 itself).

**Independent review** before rehearsal_03: workflow `wf_370f7236-34b`, four lenses (ruling fidelity, safety on 241, judge correctness, bash behaviour), each finding attacked by a second agent; 14 standing, 5 refuted (`E\records\query_review_01\summary.txt`, Appendix E). It found the J10 defect (section 4, fault 5) and tightened J05, J09 and J13. Points not acted on, with reasons: `E\rehearsal\FIX_JUDGE_r2_REASON.md`.

## 2a The send and the judgement

| step | time | evidence |
|---|---|---|
| poll4's tick 10 complete | 13:59:17 | `done_00010.txt` |
| frozen r3 list re-checked (12 files OK); `send_one.py` = `50471051…` | 13:59:27 | command output |
| `send_one.py query_cl574_241_r2.sh records\send_01\query 420` | 13:59:37-41 | `send_output.txt`: `PLAIN_TEXT_SCAN no deny or rm hit`, `SEND OK ssh_log=#2262 … remote_rc=0` |
| wrapper's own record copied | 13:59:4x | `ssh_log_meta.json`, `remote_stderr.txt` (0 bytes) |
| judge r2 | 13:59:4x | `judge_output.txt`: `JUDGE PASS items=19 failed=[]`, exit 0 (Appendix C) |
| frozen r3 list unchanged after send and judge | 13:59:4x | command output |

I sent between two poll4 probes so that the two would not share a log number and poll4's process count would not see the query's own `pgrep` (review S6/S12). The time limit was 420 s, above the probe's 300 s (review S14).

Records from C (not judged; raw in Appendix B):

- **Limits** of the job and of the query shell: identical, line by line. nice 0, `oom_score_adj` 0, `Cpus_allowed_list` 0-23, `ionice` "none: prio 0" for all four processes.
- **Signal masks:** job, entry and worker `SigIgn 0000000001001007`, `SigBlk 0`; the shell `SigIgn 0000000000000004`, `SigBlk 0000000000010000`. That is the expected difference between a `nohup … &` child and a waiting bash; M_Y's job is started the same way (`start:7704`).
- **cgroup:** job, entry and worker in `user.slice/user-1000090.slice/session-24774.scope`, the shell in `session-26708.scope`.
- **Names** (`E\env_names_cl574.py`, `E\records\env_names_01\output.txt`, no value printed): the job has three names the shell lacks (`OLDPWD`, `SHLVL`, `_`), and the shell none the job lacks. Of the hashed values in both, 7 agree; `PWD`, `SSH_CLIENT`, `SSH_CONNECTION` and `XDG_SESSION_ID` differ (session-specific). The entry has the job's names plus `CUBLAS_WORKSPACE_CONFIG`, `CUDA_DEVICE_ORDER`, `CUDA_VISIBLE_DEVICES`, `PYTHONHASHSEED`, `PYTHONPATH` and `CL94_LAUNCH_RECORD`; the worker equals the entry.

What this shows and what it does not: the session that sends the installer will reach 241 by the same route as this query (`bash --noprofile --norc -s` over the same `ssh` options), so its environment is expected to be this shell's; that is inference, as EVIDENCE row 7 says ("a proxy"), not a reading of that session.
