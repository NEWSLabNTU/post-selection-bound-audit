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

