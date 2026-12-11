# running notes (cl574, CL417 M_Y gate) — started 2026-11-23 12:45
- ledger 11-23 entries + handoff read (handoff sha ok a786b749). folder access granted only D:\Codex\2026-10-23\task-5 -> mount $HOME/mnt/task-5
- dossier read in full: stage A prompt, RECORD 1719, supp 01-09, design v1.0 frozen (267 lines), cl514, cl520, cl521, cl526(+sealed), cl534 RULING_CL417_HARNESS_V2
- STEP4 SHA list 13,563 lines: sha256sum -c on device -> 0 non-OK. report sha e5cfcdda…
- report lines 1-740 read. Appendix F (741-1239) pending.
- key design clause: design line 116 "另核实际初始化、软硬件及数据顺序"; CL526 §2: user to confirm how rebuild result enters paper / satisfies 5.3 (still OPEN = report ruling 8)
- report 8 rulings: 1 SHAs; 2 installer route (ssh_log refuses: nvidia-cuda-mps x1, os.kill x2); 3 package risks (a) smoke dead after 50 steps counts pass (b) watcher death after arm launch leaves M_Y running w/o launched (c) priority 10->0; 4 rehearsal gaps; 5 poll4 replaces poll3; 6 poststart deviations; 7 events registering; 8 user confirmation design 5.3
- rehearsal gap flagged by executor: non-success record whose result says finished (job lines 963/966/969) -> watcher line 152 decides on state alone (by reading). CHECK in watch_241_v4.py:141-156
- GPU1 margin: est 18,780 MiB free after M_X ends vs 16,384 threshold
## verified by my own scripts (13:1x)
- installer lines 29-383 == watch_241_v4.py (sha ce7cacdd both). v3(4fa3c829)->v4 diff = only the gate (lines 120-185 new fns; main 328-348) + docstring/import stat/SCRIPTS path/dry text. their DIFF == mine modulo blank lines.
- assembling arm script per installer 402-451 from local pinned v3 arm (launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh 7ece89f9) => fd95500e EXACT.
- arm script 19 embedded files: 15 code files byte-identical to M_X v2 start script (152f3599…, launch/out_r2/.../cl417-mx-s20261007-v2) incl train_entry a93c6010, job_formal_local a85d4d20; only 4 JSON differ (formal_application, frozen_roots, job.json, job_payload). non-embedded diff vs M_X v2 script: arm paths, 18/20 filtered file_list SHAs, manifest sha, 6b block (40 lines), start_gpu.txt line, payload/job shas in launch line.
- Appendix F scan: 19 delete / 41 signal hits all = text inside written files, 0 executed rm/kill; lines 191-451 (redirect/copy) read by filter only.
## watcher v4 facts (read all 355 lines)
- gate 329-346 try/except -> hold_mx; success needs lstat regular + strict JSON + state==completed_finished + result.terminal_state==finished (141-157)
- post-gate do_arm (263-318) is v3 code unchanged: smoke b2/b3 (pass = rows>=50 and no terminal; not checking alive) -> stop_smoke SIGTERM by cmdline substring ddir -> peak<=16384 -> wait_card -> run_start arm (timeout 1800) -> sleep 120 -> terminal? hold : launched -> exit. No try/except after gate.
- arm script 6b: probe timeout 300, rebuild timeout 600 at nice 19, PRE dir must not exist (one attempt). RB_WANT param b8b01e0d init 24bee786 torch 38f702ea AVX2 2.11.0+cu128 threads 24.
- installer: nice==0 check, W not exist, pgrep watch_241 none, 5 target dirs absent, v3 scripts sha, mkdir, cp b2 b3, write watcher/probe/pins, assemble arm, sha -c 6 files, chmod a-w, dry, nohup setsid watcher, sleep 15, print.
## TODO checks
- 11-22 rebuild duration (timeout 600 @ nice19, 241 load ~64 per CL286) ; RB_WANT == rebuild_01 raw; three configs equal
- job_formal_local terminal write atomic? wait limit; card gate
- smoke b2/b3 vs arm diff
- user ruling on design 5.3 still open (no record after cl526) -> ruling 8
- correction note (106KB) gated? not in ledger 11-23.
## verified 12:50-13:05 (own scripts / code read)
- job_formal_local.py (a85d4d20, same bytes embedded in M_X v2 and M_Y scripts) read lines 140-170, 225-345, 470-520, 740-775, 890-1020:
  - terminal.json written by write_exclusive (151-159): O_EXCL create, write, fsync, fchmod; NOT atomic rename.
  - card_check before run: ANY process of this account on the bound card -> own_process -> stopped_card (job ends; 288-298, 316-317). After run: only run leftovers.
  - end of run (945-971): after-look card_check; after['stops'] -> stopped_card even after a finished training; disturbed+policy mark_disturbed -> stopped_disturbed.
  - payload decisions (decoded by me from M_X v2, M_Y, b2 scripts): others_on_card_policy=continue_disclose in all three => stopped_disturbed branch NOT taken. wait.limit 86400, interval 1800, run_wait_s 1814400.
- payload leaf diff M_X v2 vs M_Y: 1007 leaves each, 89 differ: 20 roots basis/path, 20 h5_dir, 18 file_list_sha256, 18 h_count, cl417/arm, manifest sha, inputs, cache_path, exp_name, to_prefix, write_domain x2, deploy_dir, control_path, run id, step id, samples (529498 vs 526206). Steps 4137*100=413700, 4111*100=411100.
- smoke b2 payload vs M_Y: 27 leaves differ: exp_name, write_domain x2, deploy_dir, control_path, run id, step id, 20 roots/N/basis/path. Same inputs/cache_path, same samples. b2/b3 scripts = same template, same 15 code files.
- real cmdline of M_X entry and 4 workers (collectors_241_01/mx_shape.stdout.txt:30,37,52,67,82): absolute .../mx_r2/code/train_entry.py => watcher matcher (ddir substring + train_entry) matches entry and workers. launcher.py:123,126 builds absolute entry path.
- real-run precedent: REPORT_CL417_LAUNCH.md:63-69: 11-20 watcher v1 (6eaea9a7) ran smoke b1 on GPU1 (64 steps, peak 10254), SIGTERM 5 entry procs then job, clean; then launched M_X v1 21:17. Functions smi, cards, run_start, step_rows, peak_and_steps, own_pids_naming, stop_smoke textually identical v1==v4 (my comparison); do_arm, wait_card identical v3==v4, differ from v1.
- same report line ~71: 'start_mx-smoke_a2' ended stopped_card/own_process because of own process on GPU0 => own-process stop has happened for real.
- rebuild 11-22: A 23:25:44-23:26:16; B mx_v2 23:26:29-23:27:09, my 23:27:09-23:27:40 => 31-40 s each vs timeout 600. verdict_AB RESULT PASS checks=54. RB_WANT values match record.
- Q241 00:23:35: GPU1 procs: 3 x uid 1000005 (3034 MiB each) + M_X entry 3012027 (10258). GPU0 has thsxw pid 2472843 (4406 MiB). /home avail 4.52 TB.
- ssh_log.py (a921bbcc) read whole: DENY at :10, applied :34-36 to whole script text.
- poll4_probe_241.sh (0041c0a4) read whole: read-only. poll4.py (ac731d90) read whole. launch_poll4.sh, send_one.py read whole. collector (968599a0): lines 1-60 read; script scan: 0 redirect-writes, 0 destructive cmds, 0 DENY hits.
- review findings package_red_team 1-16 read (findings.txt 575-775). RT-11: 15 rebuild digests + probe never run on 241 before launch; RT-13: env parity unverified.
- CL286 N r1 package: grep finds no GPU selection strings (inference: N uses no GPU).
## NOT read yet (on PC)
- findings.txt 1-574; report_review_01/02; effects_01; report_facts_01; SPEC_PART5.md; verify_poststart.py; collector 61-270; build_collect; cl417_lib.py; harness_v2_r2 six scripts + 136 observation files; poll4 rehearsal scripts/outputs; correction note body (only headers); STOP_CASE075 (+addendum) (gated by prior session cl534); train_entry.py and entry_*.py bodies; job_formal_local other lines; diag_init.py (prior session read); report Appendix F 191-451 (filter only).
