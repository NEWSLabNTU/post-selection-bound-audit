# CL417 step 4, the part after the rehearsal: specification

Written 2026-11-23 after `rehearsal_02` passed 136/136. It governs three builds: **A** post-start check, **B** poll4 (hold visibility), **C** effects listing and step table. Expectations are fixed here, before any of these scripts exists or runs.

Abbreviations:

- `T5` = `D:/Codex/2026-10-23/task-5/`
- `C` = `T5 cl417_exposure_retraining/`
- `O` = `C checks/20261122_cl526/`
- `D` = `C checks/20261123_cl534/`
- `P` = `O records/package_build_01/package/` (frozen; pins in `O records/rehearsal_01/package.sha256`)
- `H` = `/home/thsxw/cl417_exposure`; `W` = `H/ctl/watch4`; `X` = `H/mx_r2`; `Y` = `H/my_r2`
- `E` = `/mnt/evo/thsxw/cl417_exposure/h5_trainorder`
- `C2` = `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007` (seed 2; read-only)

## 0 What the reviewer requires

- CL514 6.4: "M_Y 启动后核对的脚本：沿用 v31 的做法（D4 的参照按 train_entry.py:267 更正为 17 个键，预期在运行前写定），加上第 3 节的初始权重比较（对 M_X v2）"; the last part is replaced by CL526 section 2.
- CL526 section 2: "M_Y 启动后的核对改为：`seeded` 事件的三个状态摘要与种子等于 M_X v2 的；M_Y 与 M_X v2 的配置差异键集合等于事先列出的集合，其中被第 692–698 行读到的只有 `exp_name` 与 `cache_path`。" Also: (a) the start script records both CPU dispatch variables and the capability before the entry; (b) the pre-start rebuild's digests equal 11-22's.
- CL514 section 2: "若有 .pyc 的 ctime 晚于 seed 2 的启动时间，停下报告。" The same bytecode must hold for all three trainings.
- CL534 section 4: any exception in the gate, or a half-written record, holds M_Y. "the post-start check or the poll must show a hold within one poll interval. Say in the delivery where that is shown."
- CL534 section 3: for what the rehearsal does not cover (real torch, probe and rebuild on 241, transport through ssh_log.py), "The package delivery says for each which check on 241 covers it, or that none does."
- CL526 section 4: "包里请单列：启动脚本每一步的顺序与进程关系、每一步写出什么、哪一步在演练里跑过。"
- CL514 6.4: paths, SHA-256 and "脚本抽出的全部含删除、移动、覆盖、发信号、`sudo` 的行" for the watcher and start-script plain text.
- Supplement 08: after a launch the monitoring tests PID liveness, not only marker files.

## 1 Rules for all scripts

- Remote scripts are plain text, read-only: create, change, signal nothing; first command `nvidia-smi`; no here-document (bash may write a temporary file); `export LC_ALL=C`; end with an explicit end marker. They must pass `ssh_log.py`'s rules as plain text: none of the denied words anywhere, comments included (see `DENY` and `RM` in ssh_log.py), and nothing disguised to get past them.
- Rule 13 on 241: named paths only. `find` or directory listing only inside `H`. Bound source files and the 16 `.pyc` are named one by one; no search of any UniTraj directory. `/proc`: named PIDs only (a `job.pid` file, `pgrep -P PID`). No `/proc` glob over processes. `/proc/PID/fd/*` of a named PID is allowed.
- Local Python: run as `python -I -B`; load `O cl417_lib.py` from its source (read bytes, `exec(compile(...))`), never through cached bytecode; bind every reference by SHA; write only with exclusive creation; delete, move or overwrite nothing.
- Every check prints id, compared count, every mismatch, and its scope. A check that compared 0 items fails. No tolerance except the 2 s ctime margin of v31. Reference values are read by script from pinned files, not typed, unless already typed in `cl417_lib.py` or here.
- Scripts are complete and self-contained. No TODO, no placeholder, except the one named in B.

## 2 A: post-start check

Files: `build_collect_poststart.py`, `verify_poststart.py`, `rehearse_verify_poststart.py`.

### A.1 `build_collect_poststart.py OUT_SH (my|mx-shape)`

Derived from `build_collect_31.py`; it compares nothing. `my` is the collector to be sent after the launch. `mx-shape` is the same code with M_X v2's directory and run id substituted (`X`, `cl417-mx-s20261007-v2`, its seal); it exists only to exercise the same commands read-only on 241's real files, and its output never gets a verdict. The two differ only in those substitutions.

The collector prints, with v31's line formats where they exist (`HOST INTERP CARD PROC ENV OPENH5 ENT FILE LINK PYC_CODE PYC RUNS MANIFEST BLOB HEAD`):

- watcher facts: presence of `W`, every file under it with SHA; blobs of `state.json`, `watch.log`, `watch.err`, `watch.pid`, any `ALERT*`, `start_cl417-my-s20261007-v1.out`; whether the PID in `watch.pid` is a process of this account with `W/watch_241_v4.py` as an exact argv element;
- job facts: PID from `Y/code/job/job.pid`; that process, the entry (its child), the loader workers (the entry's children); no PID hard-coded; missing things are printed as absent, never an error;
- M_X now: blob of `X/code/job/terminal.json` if present; first line of its `run_events.jsonl` that holds the `seeded` event;
- the arm's deploy listing and files, inputs, links, seal, prestart files; blobs of config, payload, job, application, frozen roots, run record, events, start_gpu, `prestart/cpu_probe.txt`, `prestart/rebuild.out`; heads of lineage and job.out; arm terminal record if present; number of step-log rows;
- seed 2 by named files: the 13 entry files, `job_formal_local.py`, its five delivered artifacts; blobs of its config, run record and events as in v31 (run record path: `find` is not allowed outside `H`; use the exact path `/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/runs/32f9d9371c094e85893cb4d83f001c13/run_record.json` and its sibling events);
- the bound paths (from the seed-2 payload), and the 16 `.pyc` paths of v31's `PYC` lines: `PYC|sha|%.9Z|path`, or absent;
- `MANIFEST` as in v31 (nice 19, `sort --parallel=2 -S 700M -T /proc/self`, so that a sort that needed a temporary file fails instead of writing); only when the files exist;
- `COLLECT_END|date`.

With nothing of M_Y deployed it must still end with rc 0 and `COLLECT_END`, and every missing file must be printed, not skipped silently.

### A.2 `verify_poststart.py COLLECTED.txt OUT.json`

Exit: **0** PASS; **10** FAIL; **20** NOT_READY; **30** HOLD; **40** incomplete or damaged collector output. Evaluated in this order:

1. 40: no `COLLECT_END`, a damaged blob, or an unparsable required line.
2. 30 `HOLD` (print the kind and the why): saved phase `held` or any `ALERT*` file; or `W` present with no live watcher and phase not `launched` (the watcher died, or the install failed); or phase `launched` while M_Y's job is not alive or has a terminal record.
3. 20: `W` absent; or phase not `launched` yet; or no run record, no `device` event, no step-log row, or no open H5 in the entry's tree yet.
4. Otherwise all checks below; 0 or 10.

Checks, following `verify_31.py` by id and method, references from pinned local files and the saved v31 blobs (`L.saved_blobs()`), not from M_Y's own files:

- **P1** the installed files = the package (six SHAs; the package pins), nothing unexpected among scripts. **P2** watch.log: v4 start, `mx_ended` with `completed_finished`, `smoke_passed` with peak <= 16384, `start_script` of the arm rc 0 and no stops, `arm_launched` PID = job.pid. **P3** M_X's terminal record now: state `completed_finished`, `result.terminal_state` `finished`, equal leaf by leaf to the record in the watcher's saved state.
- **A1-A8** as v31, for M_Y. A5 uses `P start_241_my_cl526.sh` (members and DEPLOY_WANT). A6: additionally the control folder is empty.
- **B1** effective config = `L.my_config_expected` from v31's saved M_X v2 config, every leaf, and file SHA = `L.MY_CONFIG`. **B1k** differing key set = `L.CONFIG_KEYS` (15). **B1r** `L.read_and_different` = `exp_name`, `cache_path`. **B2** payload = `L.my_payload_expected`, every leaf. **B2k** key set = `L.PAYLOAD_KEYS` (17). **B3, B4, B5** application, frozen roots, job.json = M_X v2's saved ones plus M_Y's substitutions, as in v31 B3-B5. **B7** as v31. **B8** payload SHA = `L.MY_PAYLOAD`, job.json = `L.MY_JOB`.
- **C1-C5** as v31 with the M_Y arm of P1. Seal SHA: 5ded86b5d8ce444a4f4bba4597ef45d7991f9422085ef4af8e66f8b232a1bbb1. Root table: the pinned T8 file.
- **D1** as v31, nice 0. **D2** as v31, and the job has both CPU variables unset. **D3** as v31, plus the installed arm script and probe, and the 16 `.pyc`.
- **D4** as v31 with the corrected reference: `source_sha256` = the seed-2 payload's `bound_source_sha256` plus `base_dataset.py` = the constant at `train_entry.py:64` (read from the pinned source by script), exactly 17 keys (`train_entry.py:267`).
- **D5, D6** as v31. **D7** as v31 without `seeded`. **D7s** `seeded`: seed and the three state digests = M_X v2's saved event, and M_X's present event is still that one.
- **D8** as v31, with the title corrected: it compares a set and a count ("the set of samples really loaded = the filtered list; seed and numpy state as registered"), not an order.
- **D9** start record: exactly three lines; line 1: threshold 16384, bus 00000000:04:00.0 picked, reason `qualified` or the v3 rule's `none_qualified_bound_first_card_job_waits` (INFO shows which); line 2: at entry both variables `unset`, capability AVX2, torch 2.11.0+cu128, interpreter = INTERP (the inherited states are recorded, shown as INFO); line 3 = `cl526_rebuild ` + the package's RB_WANT; job.out's `job_start.start_gpu` = the file; `prestart/cpu_probe.txt` = line 2.
- **D10** pre-start rebuild = 11-22's: the DIAG object equals the one in `O records/rebuild_01/B.stdout.txt` (`DIAG|my|`), every leaf; state file SHA and param_sha file SHA (0906878a8abeab1df0dbb6e11f14273c9fa8478aa711417d68eec3fc0e9d6b46) as that day.
- **D11** the 16 `.pyc`: SHA and ctime string = v31's saved lines; each ctime earlier than seed 2's start threshold, derived as in `pyc_gate.py` from pinned files. Scope: files added to those directories since are not visible (no directory search).

INFO as in v31 where useful. Write the JSON exclusively. The last line: `RESULT <PASS|FAIL|NOT_READY|HOLD|ERROR> checks=.. failed=.. items_compared=..`.

### A.3 `rehearse_verify_poststart.py VERIFIER NEW_WORK_DIR [COLLECTED_MY_NOW]`

Builds a **synthetic** post-start collector output for M_Y from: the saved v31 record's formats and blobs with M_Y's substitutions, the package's and pinned launch bytes (`C launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/`), P1, and the spec's expectations. It is a stand-in: the source_sha256 map is built from the registered reference, not copied from M_X's record. Digests of bytes that exist only on 241 are stated, not invented: use their registered SHA in `FILE` lines.

Expected outcomes are written in the file before any run:

- base: rc 0, every check PASS;
- at least one mutation for **each** check id, whose expected outcome is rc 10 and that id FAIL (other ids may fail too and are printed);
- each of the five exit classes, including: phase held, alert only, alert empty, watcher dead in `waiting_mx_end`, `waiting_card`, `smoke`, `launching`, install without a PID, launched with job gone, launched with terminal record, not deployed, still waiting, launched without run record, no COLLECT_END, damaged blob;
- if COLLECTED_MY_NOW is given (the real collector's output from 241 before any deployment): rc 20.

Runs the verifier as a child process, saves every input and output under NEW_WORK_DIR, prints PASS/FAIL per case and `REHEARSAL cases=N failed=M`.

## 3 B: poll4

Files: `poll4_probe_241.sh`, `poll4.py`, `launch_poll4.sh`, `rehearse_poll4.py`, `wsl_watch_states.py`.

poll4 is poll3 (95c92e49) with the fewest changes. It replaces poll3 only when the reviewer has approved the package. The waiter protocol, cursor, stop and refusal behaviour, rcs and write-once events stay. `PROBE` points at `poll4_probe_241.sh` beside poll4.py; `PROBE_SHA = '__POLL4_PROBE_SHA256__'` is the one placeholder (the lead fills it when freezing, in a new folder).

Probe: every field of `poll2_probe.sh` with the same meaning, plus:

| field | values | alarm values |
|---|---|---|
| `watch` | `absent`, `alive`, `done` (process gone, phase launched), `held`, `gone` (process gone, phase not launched), `no_pid` (W without watch.pid), `unreadable` | `held`, `gone`, `no_pid`, `unreadable` |
| `watch_phase` | the saved phase, `none`, `unreadable` | `held`, `unreadable` |
| `watch_alert` | `none`, `present` (an empty file counts) | `present` |
| `watch_err` | `none`, `empty`, `nonempty` | `nonempty` |
| `watch_stale` | `no`, `yes`: alive and `state.json` older than 2400 s (the longest silent step is run_start's 1800 s timeout) | `yes` |
| `smoke_left` | `no`, `yes`: watcher not alive and a smoke b2/b3 job or child of it is alive | `yes` |
| `my_job` | `none`, `alive`, `gone`, `unreadable` (uid and exact script path as an argv element) | `gone`, `unreadable` |
| `my_terminal` | `absent`, `present` | `present` |
| `my_stale` | `none`, `no`, `yes`: no step-log growth for 1800 s once the log exists | `yes` |
| `hold_why` | one ASCII line, at most 200 characters: the alert's or the state's why, else `none` | not a trigger; appended to every event line |

- `held` takes precedence: phase held **or** an alert file, whether or not the process still lives.
- A change into an alarm value is `ALERT`, also when it is the first value seen; leaving one for a non-alarm value is `RECOVERED`; any other change is `CHANGE`. A watcher that exits after a hold must never be announced as `RECOVERED`. The existing eight keys keep poll3's wording. Every event wakes the waiter, as before.
- An incomplete probe still reports exact alarm answers it did print, as poll3 does.
- The watcher's smoke stop matches any command line of this account that contains a smoke code path. So the probe must never put such a path on any external command's argv: use only shell builtins for those paths (`[ -e ]`, `$(< file)`, `case`).
- `my_deployed` and `watchers` keep their meaning; their alerts at an approved deployment are by design.

`launch_poll4.sh` as launch_poll3.sh: only the rehearsed bytes; paths relative to its own folder.

`rehearse_poll4.py POLL4_PY NEW_WORK_DIR WORLD_OUTPUT.txt`, expectations written first:

- poll3's behaviours still hold (refusal, auth, partial, failing after 4, write-once, waiter, silence);
- every alarm value of the table raises `ALERT` on the first probe that shows it, from the normal state and from each phase before it; the hold is in an event file written on that tick and the waiter returns it at its next 5 s look;
- the states produced in WORLD_OUTPUT classify as expected.

`wsl_watch_states.py PACKAGE_DIR FROZEN_SANDBOX FIXTURE_DIR PROBE_SH COLLECTOR_SH` produces WORLD_OUTPUT inside WSL, each state in its own namespace of exactly `rehearse_package_v2.py`'s confinement (copy that mount chain, work from a new `/tmp` folder, refuse unless confined as `sandbox_case_v2.py` checks). States are produced by the **real installer and real watcher v4** wherever possible: absent; waiting (alive); held by a failed M_X record; held by a malformed record; held after the gate; died by a pin refusal; plus crafted files only where the real one cannot be produced (launched, job gone; stale; empty alert). It may reuse the world builder of `sandbox_case_v2.py` by loading its definitions. In each state it runs the probe (and, where given, the collector) as `bash --noprofile --norc -s` with PATH shims, and prints `STATE|name|expected watch|...` followed by the raw probe text as base64. No signal, no deletion outside its tmpfs. Expectations for each state are in the script.

## 4 C: effects and the step table

Files: `extract_effects.py`, `START_STEPS.md`.

`extract_effects.py NEW_OUT_DIR FILE...`: for each named text (the lead passes watcher v4, installer, probe, the three `plain/*.plain.txt`, the post-start collector and the poll4 probe):

- every line that can delete, move or rename, overwrite or append, create, change mode, signal, elevate (`sudo`, `su`), start a process, or send over a network, by category, with line number and full text; Python and shell forms both (including `os.replace`, `open(..., 'w'|'a'|'x')`, `O_TRUNC`, `fchmod`, redirections, `cp`, `nohup`, `setsid`, `subprocess`, `Popen`, `.terminate()`); false positives are kept, nothing is filtered by judgement;
- for each file, `ssh_log.py`'s own DENY and RM rules (imported from the pinned a921bbcc file) on the plain text: every hit with line and text, and `WOULD_REFUSE` or `WOULD_PASS`; no send and no reshaping;
- the 15 `rebuild_cl526_01` digests and the probe digest in the start script's PRE_WANT beside the saved read of 241 in `O records/my_checks_01/collect.stdout.txt` (the probe is not on 241 yet: say so);
- counts per category, and a scope line.

`START_STEPS.md`: one table, in execution order, from the sending of the installer to the loader workers, including every internal step of the installer, the watcher (gate, card wait, start check, stop, second card wait, arm start, 120 s look), the start script (1-8 and 6b) and the job (gate, entry). Columns: no.; step with file:line; process (who runs it, parent, priority); what it writes; what stops it and what that leaves; rehearsed in which numbered `rehearsal_02` cases, or not; which check on 241 covers the unrehearsed part (named check id, or "none"). After the table:

- the process tree as a short list;
- every way to a hold or a silent death, and which poll4 field or post-start exit shows it and how fast;
- the complete behavioural difference from v3 (including priority 10 to 0);
- for real torch, probe, rebuild, transport and environment parity: the check on 241 that covers it, or "none".

State only what the code or the named records show; mark inferences as inferences.
