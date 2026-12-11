# CL417 supplement 09, section 1: watcher v3 is paused

2026-11-22, written 20:58–21:00 (UTC+08:00). Dispatch `PROMPT_CL417_SUPPLEMENT_09.md` `7c9b2104a1be73778e73ce0a5b25be02c4556d3b0a1a34c4cd903b79a2ab3309` (SHA recomputed). The user also wrote "Pause v3". Sections 2 and 3 are not started (section 6: stop after each delivery).

Supersedes, for the M_Y launch only, section 5 (the watcher v3 line) and the M_Y start in section 4 of `STATUS_CL417_2026-11-21_2216_restart_on_evo.md`. That file is untouched.

## Result

**Watcher v3 is stopped, and M_X v2 was alive and advancing afterwards.** All paths below are under `checks/20261122_supp09_s1/`.

| Section 1 item | Evidence |
|---|---|
| 1 PID and identity | 3037548 from `watch.log`, equal to `watch.pid`. Owner thsxw, command line names `watch_241_v3.py`, deployed SHA `4fa3c829...64b8` |
| 2 M_X independent | 6 M_X processes compared (job 3011940, entry 3012027, 4 loader workers): ancestry ends at PID 1 without the watcher; none in the watcher's group or session (3037548). The watcher was alone in both and had no children. Shown at 20:53:54 (precheck) and again in the same script immediately before the TERM |
| 3 one TERM | Sent 20:55:07 to PID 3037548 only. Gone in the same second |
| 3 M_X afterwards | Job and entry start times unchanged, no end record, step log 131,555 -> 131,561 by 20:55:12. A separate probe at 20:57:43 read 131,798, job alive, watcher gone |
| 4 nothing else on 241 | The pause script has that one TERM and no write, deletion or move |
| M_Y | Not deployed: `my_r2` holds only `inputs`. 0 `watch_241` processes left, 0 crontab lines naming cl417 or the watcher |

Raw records (under `records/`):

- `precheck.txt` `538b57ab1fcff9d0fcae9273541cb08b2af81a3009bb120049f57279e4942631` (ssh #1653)
- `pause.txt` `e56fa61c425cc6faa5b2e468f30b9650e5e703b6c05533ac2386c4aef0cd3614` (ssh #1654)
- sent script `built/pause_v3_241.sh` `9256dcde87b0640a51647d6597a848e13203deaef8863555e427db539b166c9e`, unchanged after the run
- `rehearsal.txt` `145c3d6b201db8d365a23d6874b175d45eb32ce0355be4d0c322960539e72947`: the TERM ending on stubs, 6 of 6 expected outcomes, no signal sent. The shared checks were rehearsed by the read-only precheck on 241 itself.

Not checked: systemd user timers and `at` jobs as other possible launch routes; the content of M_X's checkpoints or configuration (section 3.1).

## Monitoring from here

- `poll2.sh`, run `poll_02`, started at 20:56; first record `records/poll_02/tick_1.txt` `3c893700bd88ee2255bebe6c1a8c47636c08bd15a61a807198bb21613e1cd363`.
- Every 10 minutes it wakes the session on: job or entry gone, an end record, step log older than 30 minutes (so reported within about 40), a watcher reappearing, M_Y deployed, evo below 50 GB, or 4 unanswered probes in a row. Verdict rehearsal 9 of 9.
- It runs for about 100 hours and **only while the PC and this session stay up**.
- The 20:42 poll ended by itself at 20:57:43 on `watcher=GONE`, as expected.
- `ctl/watch3/state.json` still says `waiting_mx_end`. It is stale and was left untouched.

## For the reviewer

1. **evo is falling.** Available bytes: 143,698,182,144 (20:42:37), 137,704,841,216 (20:56:03), 136,891,437,056 (20:57:43), about 27 GB/h over those 15 minutes. If that rate held it would reach this task's 50 GB margin around midnight (inference from three readings; the rate may be a burst). M_X reads its data and environment from evo and writes to `/home`. I did not investigate the writer and freed nothing.
2. **`--allow-term-own` was used.** It is `ssh_log.py`'s own option for one form, a TERM to an own process that the user approved. No refusal occurred and no other tool was used. The retired runner was not used.
3. **The pause script's SHA was not reviewed beforehand.** Section 1 asked for a saved script and did not name a SHA.
4. **The user lifted the no-subagent line** for this task, in a message sent at about 20:53: sub-agents and multi-agent orchestration are permitted if useful. None was used for this section.
5. **One local tool refusal:** the harness refused a foreground 25-second wait before a read. I dropped the wait and read the files as they were. Nothing on 241 was involved.

## Rule 12 scan

Window: every tool call of this session after the 22:16 status was written, up to this status. Reading of the hits:

- On 241: 1 signal (the TERM above), 0 deletions, 0 moves, 0 runner calls. The other delete, move, signal and runner hits are the scanner's own patterns, rehearsal stubs and quoted text.
- Delivered files written: 0. TaskStop: 0.
- In place, outside the task: at 22:16:26 on 11-21 I appended to a memory note and **rewrote one line of the memory index with `sed -i`** (an overwrite; discipline v2 now forbids it). At 20:57 on 11-22 I appended one line to that index.
- Redirections: new record files, written under `set -C`, plus scanner false positives.

The raw output follows as produced.

~~~~text
CL417 rule-12 scan
script_sha256 57fd50471aafdb5d0e9e03f75f845c13b718aeecda4ad2bd0ab3feb069c00c9f
session_record 8b03a9f6-435a-4847-995f-d13142dfcada.jsonl bytes_read 7793901 sha256_of_bytes_read 293ed873d4192b1763737bd04e135d8400464da41c0893eaa2cd4f7ab950854b unparsed_lines 0
window: after line 2286 11-21 22:16:19 (Write of STATUS_CL417_2026-11-21_2216_restart_on_evo.md)
window: last call line 2627 11-22 20:58:51
tool_calls_scanned 45 {'Bash': 17, 'Grep': 1, 'ReadNotifications': 1, 'Write': 19, 'mcp__ccd_turn__update_plan': 5, 'mcp__ccd_turn__wrap_up': 2}
fields scanned: Bash/PowerShell command; Write content; Edit new_string; TaskStop and every file-writing tool listed by path
== file-writing tool calls: 19
  L2362 11-22 20:39:51 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_2040\remote_status.sh
  L2363 11-22 20:39:56 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_2040\local_status.sh
  L2364 11-22 20:40:01 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_2040\run_checks.sh
  L2395 11-22 20:41:54 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_2040\monitor_probe.sh
  L2396 11-22 20:42:00 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_2040\monitor.sh
  L2473 11-22 20:52:58 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\part_checks.sh
  L2474 11-22 20:52:59 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\part_end_precheck.sh
  L2475 11-22 20:53:04 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\part_end_term.sh
  L2476 11-22 20:53:10 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\rehearse_term_end.sh
  L2477 11-22 20:53:16 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\run_precheck.sh
  L2521 11-22 20:54:31 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\run_pause.sh
  L2522 11-22 20:54:36 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\poll2_probe.sh
  L2523 11-22 20:54:37 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\poll2_verdict.sh
  L2524 11-22 20:54:43 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\poll2.sh
  L2525 11-22 20:54:48 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\rehearse_poll2.sh
  L2568 11-22 20:56:46 Write created outside-task C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\cl417-supp09-v3-paused.md
  L2570 11-22 20:57:07 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\scan_commands.py
  L2625 11-22 20:58:42 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\status_body.md
  L2626 11-22 20:58:50 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_supp09_s1\finish_status.sh
== TaskStop calls: 0
== delete: 1 matching lines
  L2570 11-22 20:57:07 Write content of scan_commands.py:13 | ('delete', re.compile(r'\brm\b|\brmdir\b|rmtree|os\.remove|\bunlink\b|Remove-Item|\s-delete\b')),
== move: 1 matching lines
  L2570 11-22 20:57:07 Write content of scan_commands.py:14 | ('move', re.compile(r'\bmv\b|os\.rename|os\.replace|Move-Item|\bgit mv\b')),
== in_place_or_append: 5 matching lines
  L2287 11-21 22:16:26 Bash command:1 | cd "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory" && cat >> cl417-exposure-retraining-stage-a.md <<'EOF'
  L2287 11-21 22:16:26 Bash command:17 | sed -i 's/^- \[CL417 M_X launched on 241, M_Y via watcher\].*/- [CL417 M_X v2 on evo, M_Y via watcher v3](cl417-exposure-retraining-stage-a.md) — v2 22:04 GPU1 0.51 s\/step ~11-24 end; cache
  L2570 11-22 20:57:07 Write content of scan_commands.py:15 | ('in_place_or_append', re.compile(r'\bsed\s+-i|>>|\btee\b|Add-Content|Set-Content|Out-File')),
  L2571 11-22 20:57:10 Bash command:1 | printf '%s\n' '- [CL417 supp 09: v3 paused, M_Y held](cl417-supp09-v3-paused.md) — supersedes the CL417 line above; runner retired; next correction note, then watcher v4 for review; subagent
  L2625 11-22 20:58:42 Write content of status_body.md:51 | - In place, outside the task: at 22:16:26 on 11-21 I appended to a memory note and **rewrote one line of the memory index with `sed -i`** (an overwrite; discipline v2 now forbids it). At 20:
== redirect_write: 21 matching lines
  L2364 11-22 20:40:01 Write content of run_checks.sh:8 | sha256sum "$D"/*.sh "$P/ssh_log.py" > "$R/scripts_before.sha256"
  L2364 11-22 20:40:01 Write content of run_checks.sh:9 | bash "$D/local_status.sh" > "$R/local.txt" 2> "$R/local.err"
  L2364 11-22 20:40:01 Write content of run_checks.sh:11 | ( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/remote_status.sh")" --timeout 170 ) > "$R/remote.txt" 2> "$R/remote.err"
  L2364 11-22 20:40:01 Write content of run_checks.sh:13 | sha256sum "$D"/*.sh "$P/ssh_log.py" > "$R/scripts_after.sha256"
  L2396 11-22 20:42:00 Write content of monitor.sh:10 | sha256sum "$D/monitor.sh" "$D/monitor_probe.sh" > "$R/scripts.sha256"
  L2396 11-22 20:42:00 Write content of monitor.sh:16 | ( cd "$P" && timeout 100 python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/monitor_probe.sh")" --timeout 90 ) > "$f" 2>&1
  L2477 11-22 20:53:16 Write content of run_precheck.sh:8 | cat "$D/part_checks.sh" "$D/part_end_precheck.sh" > "$D/built/precheck_241.sh"
  L2477 11-22 20:53:16 Write content of run_precheck.sh:9 | cat "$D/part_checks.sh" "$D/part_end_term.sh" > "$D/built/pause_v3_241.sh"
  L2477 11-22 20:53:16 Write content of run_precheck.sh:12 | sha256sum "$D"/*.sh "$D"/built/*.sh "$P/ssh_log.py" > "$R/scripts_frozen.sha256"
  L2477 11-22 20:53:16 Write content of run_precheck.sh:14 | bash "$D/rehearse_term_end.sh" > "$R/rehearsal.txt" 2>&1
  L2477 11-22 20:53:16 Write content of run_precheck.sh:19 | ( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/built/precheck_241.sh")" --timeout 120 ) > "$R/precheck.txt" 2>&1
  L2521 11-22 20:54:31 Write content of run_pause.sh:11 | sha256sum "$D/run_pause.sh" "$D/built/pause_v3_241.sh" > "$R/pause_sent.sha256"
  L2521 11-22 20:54:31 Write content of run_pause.sh:12 | ( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/built/pause_v3_241.sh")" --allow-term-own --timeout 400 ) > "$R/pause.txt" 2>&1
  L2524 11-22 20:54:43 Write content of poll2.sh:10 | sha256sum "$D/poll2.sh" "$D/poll2_probe.sh" "$D/poll2_verdict.sh" > "$R/scripts.sha256"
  L2524 11-22 20:54:43 Write content of poll2.sh:16 | ( cd "$P" && timeout 100 python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/poll2_probe.sh")" --timeout 90 ) > "$f" 2>&1
  L2525 11-22 20:54:48 Write content of rehearse_poll2.sh:11 | good | sed "s/^$3\$/$4/" > "$f"
  L2526 11-22 20:54:50 Bash command:1 | D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_supp09_s1; bash $D/run_pause.sh; echo "=== poll rehearsal"; (set -C; bash $D/rehearse_poll2.sh > $D/records/poll2_rehea
  L2571 11-22 20:57:10 Bash command:5 | python -I -B "$(cygpath -m $C/checks/20261122_supp09_s1/scan_commands.py)" "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl" STATUS_CL
  L2626 11-22 20:58:50 Write content of finish_status.sh:12 | python -I -B "$(cygpath -m "$D/scan_commands.py")" "$J" STATUS_CL417_2026-11-21_2216_restart_on_evo.md "$(cygpath -m "$C")" > "$R/scan_02.txt" || { echo "STOP: scan failed"; exit 3; }
  L2626 11-22 20:58:50 Write content of finish_status.sh:16 | { cat "$D/status_body.md"; printf '%s\n' '~~~~text'; cat "$R/scan_02.txt"; printf '%s\n' '~~~~'; } > "$C/$S"
  L2626 11-22 20:58:50 Write content of finish_status.sh:17 | ( cd "$C" && find "./$S" ./checks/20261122_2040 ./checks/20261122_supp09_s1 -type f -not -path '*/records/poll_02/tick_*' | sort | xargs sha256sum > "$M" )
== copy_or_open_for_write: 1 matching lines
  L2570 11-22 20:57:07 Write content of scan_commands.py:17 | ('copy_or_open_for_write', re.compile(r'\bcp\s|Copy-Item|shutil\.copy|open\([^)]*,\s*[\'"][wa]')),
== signal: 4 matching lines
  L2475 11-22 20:53:04 Write content of part_end_term.sh:5 | kill -TERM "$p" || halt "the TERM was not accepted" 5
  L2476 11-22 20:53:10 Write content of rehearse_term_end.sh:9 | kill() { echo "STUB_CALL $*"; [ "$case_name" = refused ] && return 1; sent=1; }
  L2476 11-22 20:53:10 Write content of rehearse_term_end.sh:19 | calls=$(printf '%s\n' "$out" | grep -c '^STUB_CALL -TERM 999999$')
  L2570 11-22 20:57:07 Write content of scan_commands.py:18 | ('signal', re.compile(r'\bkill\b|\bpkill\b|\bkillall\b|SIGTERM|SIGKILL|-TERM\b|Stop-Process')),
== retired_runner: 2 matching lines
  L2568 11-22 20:56:46 Write content of cl417-supp09-v3-paused.md:11 | - `launch\run_start_241.py` (the runner) is retired: never send with it. Everything to 241 goes through the original ssh_log.py; a refusal means stop and report the exact command.
  L2570 11-22 20:57:07 Write content of scan_commands.py:19 | ('retired_runner', re.compile(r'run_start_241')),
not covered: processes or other sessions not started by a tool call of this session; files a called program writes without naming them in the call
scan_end
~~~~
