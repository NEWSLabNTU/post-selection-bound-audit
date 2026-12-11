# CL612 package review: watcher v5, installer, configs and rehearsal

I found no blocking defect in the safety logic. Nothing in the code lets a start happen while M_X v2 is alive, without the release line, off GPU1, or as a restart. There are 5 should-fix items and 5 notes. Finding F4 becomes blocking if CL526's two records are required for M_Y.

## SCOPE (every tool call, in order; read-only; no python or shell run, nothing written, no server contacted)
1. Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md` (whole file). The relayed user request names this file, but the computed list does not. One named-file read, not a content search. I flag it for the reviewer to rule on.
2. Glob packages\ `*.py`
3. Read packages\watch_241_v5.py
4. Read package_my\watch_241_v4.py
5. Read packages\make_payload_cl612.py
6. Read packages\build_packages_cl612.py
7. Read launch\make_payload_cl417.py
8. Glob launch\out_r2\241\00000000_04_00.0 `**/*`
9. Glob records\packages_01 `**/*`
10. Read packages\diff_lists_cl612.py
11. Read records\packages_01\diff_output.txt, lines 1–138 (the tool truncated it)
12. Read records\packages_01\build_output.txt
13. Grep diff_output.txt `^PAIR|UNEXPECTED|CONSTRAINT_4|DIFF_LISTS|^rc=|SCRIPT E|SCRIPT same|FILE `
14. Read diff_output.txt, lines 475–542
15. Grep packages\ (*.py) `CL526|watch4|records`
16. Read packages\build_installer_cl612.py
17. Grep launch\job_formal_local.py `terminal\.json|completed_|cache_path|entry_revision|job\.pid|def write_json|os\.replace|step_log_rank0|timing_rank0`
18. Grep job_formal_local.py `def write_exclusive` (-A 14)
19. Read job_formal_local.py, lines 965–1014
20. Read localtest\world_watch5_cl612_r2.py
21. Grep job_formal_local.py `CUDA_DEVICE_ORDER|gpu_bus_id`
22. Glob packages\localtest `*`
23. Read localtest\fake_job_cl612.py
24. Read localtest\cases_watch5_cl612.json
25. Read localtest\check_watch5_cl612.py
26. Read localtest\wsl_run_watch5_cl612_r2.sh
27. Read records\watch5_local_02_check_output.txt
28. Glob records\installer_01 `**/*`
29. Glob packages\installer `**/*`
30. Read packages\package_checks_cl612.py
31. Read records\installer_01\output.txt
32. Read records\installer_01\package_checks_output.txt
33. Read installer\install_watch5_241.sh, lines 1–40 (installer shell lines plus the first start script's header; no base64)
34. Grep install_watch5_241.sh `^(CL612_|cat > |WANT=|\( cd|echo "installed|chmod -R|python3 |\[ "\$\{PIPE|cd "\$W"|nohup setsid python3|WP=|echo "\$WP"|sleep 15|echo "watch_|tail -c 600)`
35. Grep job_formal_local.py `Popen|entry_launcher\.py|train_entry\.py'|DDIR \+ '/train_entry|start_new_session|killpg`
36. Read job_formal_local.py, lines 470–539
37. Grep job_formal_local.py `a93c6010|entry_code_sha256|ENTRY_FILES|rev12`
38. Grep launch\out_r2\241\00000000_04_00.0 (*.sh) `CL526|start_gpu|=== 8|=== 7`
39. Read installer\SCRIPT_SHA256.json
40. Read install_watch5_241.sh, lines 31586–31625
41. Grep packages\out (*.sh) `^(JPID=|nohup setsid|DDIR=|WD=|INPUTS=|idx=)`

No listing showed a name containing SEALED. Apart from call 1, nothing outside the named scope was touched.

## Findings

**F1 — should-fix. An exception during a start check leaves that start check running with nothing watching it.**
- watch_241_v5.py:205 parses with no guard: `r = json.loads(line)`. This is in `peak_and_steps`, which runs before `clean = stop_smoke(...)` at :355.
- main at :414-415 catches it: `except Exception as exc: hold(arm, 'exception: ...')`.
- Failure scenario: b2 reaches 64 rows. `peak_and_steps` reads `timing_rank0.jsonl` while the entry is still appending to it. A partial last line raises; it is more likely if the entry's writer does not flush per line. main then holds 'my' and exits, and b2 (the full formal config under the start-check identity) keeps training on GPU1 for days.
- The same happens for any exception in `step_rows`, `terminal()` (:116, an unguarded `json.load`) or `save()` (for example /home full) inside the smoke loop.
- This is inherited from v4, where it crashed instead of holding.
- Fix: skip an unparsable timing line, as the job.out parse already does. Wrap the start-check section of `do_arm` in try/except so that any exception calls `stop_smoke(sdir + '/code')` before re-raising.

**F2 — should-fix. Release-file races hold permanently, and each one costs the package.**
- :291 `if info.st_mtime < STARTED: problems.append('written before this watcher started')`
- :294 `if not problems and text != expected_release(arm):` and then `hold(...)`
- Three ways this goes wrong:
  - (a) The watcher polls between the creation and the write of release/<arm>. For example, `ssh 241 'cat > .../release/mx'` holds the empty file open while the data travels. Result: "content is not the expected line", and a hold.
  - (b) The release is delivered by the base64-tar route, by `scp -p` or by `rsync -t`. Each of these restores the PC-side mtime, which can be earlier than STARTED (PC clock or earlier creation). Result: a hold.
  - (c) CRLF line endings or a missing final newline. Result: a hold.
- After any of these the installer cannot be re-sent: it stops because $W and mx_r3 already exist (install_watch5_241.sh:13, :15).
- Fix: treat an empty file, or a strict prefix of the expected line, as "wait one more poll", and hold only on a real mismatch. The release procedure should say: write on 241 with `printf '%s\n' "<line>" > release/.tmp && mv release/.tmp release/<arm>`; never use tar, scp -p or rsync -t.

**F3 — should-fix. A stalled gate gives no reason.**
- :322 `if kind == 'success' and not alive and not own_pids_naming('%s/%s/code' % (H, dir_name)):`
- :327 records only `gate_record=kind, gate_job_alive=alive`.
- Failure scenario: any process of this account whose command line contains `/home/thsxw/cl417_exposure/mx_r2/code` keeps v3 waiting with no limit. Examples: the lead's `tail -f .../mx_r2/code/job/job.out`, a poller or waiter started with that path, or an orphaned DataLoader worker of v2's entry.
- state.json would then show `success` and `alive false`, with no reason.
- This is safe (nothing starts), but it cannot be diagnosed. The same applies to M_Y's gate on mx_r3.
- Fix: put the blocking pids and command lines in STATE and log them once. Tell the lead to keep no process naming the deploy folders open.

**F4 — should-fix (verification gap); blocking if CL526's two records are required. CL526's M_Y records may have been lost.**
- watch_241_v4.py:4: "SCRIPTS is watch4 because the M_Y arm's start script now carries CL526's two records".
- The baseline for "the packaged M_Y" is `launch/out_r2/.../cl417-my-s20261007-v1` (diff_lists_cl612.py:22, :149).
- A grep of the out_r2 scripts for "CL526" finds nothing, and `make_payload_cl417.start_script` (:131-198) writes only start_gpu.txt.
- Nothing in scope shows that the out_r2 M_Y script equals the watch4-pinned one. So P2 cannot show whether the new M_Y keeps CL526's records.
- Fix: compare the out_r2 v1 M_Y `start_241.sh` digest with watch4's SCRIPT_SHA256.json pin. If they differ, diff the watch4 script against the new M_Y script and carry the records over.

**F5 — should-fix. Gaps in what the rehearsal covers.**
- What it does exercise: it loads the frozen watcher file (world_watch5_cl612_r2.py:60-63) and replaces only `time` and `smi` (:127-128). bash, /proc and signals are real. So the gate, `job_alive`, the release check, hold, the job branch of `stop_smoke` and the b2→b3 retry run for real.
- Not exercised:
  - `cards()` parsing, and every case where the card does not qualify. `smi` returns a fixed GPU1 that qualifies and "no process table" (:128).
  - The entry-first SIGTERM branch at :229-236. The stand-in start check is a single process with no entry_launcher or train_entry (fake_job_cl612.py:25-33).
  - The timing parse (the F1 path). No timing_rank0.jsonl is written.
  - A peak above 16384, the 4 h timeout, a STOP from a start script, and an arm job that ends within 120 s.
  - The exception → hold path, and a malformed or partial terminal record.
  - v3 reported a success while its job was still alive, and a lingering process naming mx_r3 (the M_Y gate).
  - A bad release for 'my', and a release that is not a regular file or belongs to another user.
- The real start scripts are never run (stand-ins, :41-45). The installer only went through `bash -n` (package_checks_cl612.py:43).
- Fix: add cases for each gap above, and rehearse install_watch5_241.sh in a namespace with stand-in mx_r2/my_r2 inputs (symlinks plus .pkl files). Include one failure forced after the input copies.

**F6 — note. Installer preconditions and failure part-way through.**
- install_watch5_241.sh:13-16 do not check that `$H/ctl` exists. :29 `mkdir "$W" ...` then fails after the input copies at :24-27.
- Any stop after :24 leaves mx_r3 and my_r3 (and possibly $W) in place, with no rollback. A re-send stops at :13 or :15, so recovery needs a ruling: remove them, or use new names.
- In every one of these cases nothing is started, because the watcher start is the last step.
- `[ -d ]` (:16) accepts a symlink to a folder, and `cp -a` would then copy the link itself, so v3 would share v2's own folder. Add `[ ! -L ]`.
- `tree_of` (:23) has no pipefail, so an unreadable file drops out of both sides and the trees still compare equal.
- After `sleep 15` the installer does not confirm the watcher is alive. Use `[ -d /proc/$WP ]`; kill is a deny word.
- The copy reads M_X v2's live inputs while v2 is running. It only reads, but the Q1 answer (item 3) says M_X v2's files are not opened; if that is meant to cover this send too, the copy conflicts with it.

**F7 — note. The start-check row count.**
- :188 `return sum(1 for _ in open(os.path.join(d, 'step_log_rank0.jsonl')))` counts lines: a partial last line counts, and so would any non-step row. The docstring says "64 complete step rows".
- Whether the step log holds exactly one row per step is outside my scope (it is written by train_entry).
- Separately, the 4 h timeout (:351, :366-367) stops a start check with fewer than 64 rows and then holds.
- Fix: count only newline-terminated rows that parse.

**F8 — note (inherited from v4). The terminal record is not written atomically.**
- job_formal_local.py:151 uses `os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)` and only then `os.write` (:155).
- `job_record` (:145-148) holds on an empty read. A poll that lands inside that microsecond window would turn a successful v2 or v3 into a permanent hold.
- Fix: if the record cannot be parsed and the job is still alive, wait one more poll instead of holding.

**F9 — note. Design points for the lead to confirm.**
- (a) release/my is accepted whenever it is written after the watcher started (:291). A release given early starts M_Y automatically days later, when v3 finishes.
- (b) `TAGS['mx'] = ()` (:36): the revised entry first runs on 241 as formal v3, and the ≤16384 MiB peak check is never applied to the revision.
- (c) The alert name changed from `ALERT_mx_not_successful` to `ALERT_<arm>_held`. Any monitor still watching for the old name will miss it.
- (d) `log(event='watch_start'...)` at :402 is outside the try. A write failure there crashes the watcher with no alert; nothing has been started at that point.
- (e) An exception at :412-413, after both arms have launched, writes `ALERT_my_held` while M_Y is in fact running.

**F10 — note.** The rehearsal pins live in `records\frozen_watch5_02`, which is not in my scope. So I could not confirm that the rehearsed watcher bytes equal the installed `75e1d4da…`.

## Claims I tried to refute and could not
1. **Configurations.**
   - v3 vs v2, and the new M_Y vs out_r2's M_Y: job_payload, formal_application and frozen_roots are byte-equal after replacing the arm folder, the run id and the train_entry digest (diff_output.txt:2,4,5,120,122,123).
   - job.json differs only in three derived digests.
   - The start scripts have the same shell-line counts and differ only in names, directories, derived digests and the entry digest. The embedded job_formal_local.py and the 12 other entry files are identical; only train_entry changes, from rev11 to the revision (:118, :236).
   - UNEXPECTED is 0 and constraint-4 differences are 0 (:617-620).
   - b2/b3 against the new M_Y: only names, directories, identity and the entry digest differ, and they use the same inputs folder (:469-616). They embed the rev11 train_entry (:352, :468).
   - Both arms embed the same revision, `2626bdaa…` (:618).
   - make_payload_cl612 refuses a formal build on rev11 and a start-check build on the revision (:38-41), and requires the 12 other files to be byte-equal to rev11 (:50-58).
   - Caveat: F4.
2. **Watcher.**
   - Nothing starts before `gate('mx')` passes (:403-409). That needs `completed_finished` with `result.terminal_state` finished, v2's process gone, and no process of this account naming mx_r2/code.
   - The liveness check needs the same user id and the exact job path in argv, so a reused pid does not count as alive (:159-167).
   - Any other end state, an unreadable record, or the job gone without a record means hold (:313-320).
   - No start happens without the release line (:407).
   - The order is v3, then M_Y, and M_Y is gated on mx_r3 in the same way (:32).
   - Nothing is restarted. b3 starts only after b2 stopped on the card with 0 rows, under a new identity.
   - An exception inside main means a hold with an alert.
   - Only GPU1 is used (:29, :256-258), and all four scripts carry `idx=1; want=00000000:04:00.0`.
   - A start check is stopped only at 64 or more counted rows, or at the timeout (see F7).
   - A release token placed before the watcher started means a hold (rehearsed).
   - The functions v5 claims to keep from v4 are byte-identical (package_checks_output.txt:4-29).
3. **Installer.**
   - No write happens before the precondition and space checks (lines 4-21).
   - It writes only under mx_r3, my_r3 and ctl/watch5.
   - The installed bytes are checked with `sha256sum -c` against pins equal to the built files (31599-31608).
   - The scripts, the watcher and the pins are made read-only; release/ stays writable (31610).
   - The dry run must pass, and the watcher start is the last step (31611-31614), so a failure at any earlier step starts nothing.
4. **Rehearsal.** It runs the frozen watcher with only `time` and `smi` replaced, and all 8 cases pass (watch5_local_02_check_output.txt:78). Its gaps are listed in F5.