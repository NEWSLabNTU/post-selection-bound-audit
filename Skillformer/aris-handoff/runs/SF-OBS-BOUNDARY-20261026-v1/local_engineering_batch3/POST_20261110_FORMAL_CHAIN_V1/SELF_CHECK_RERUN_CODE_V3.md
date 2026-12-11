# Self-check: rerun chain code, round-2 fixes (for code review round 3)

Author: Claude Opus 5.5. This self-check was written before the round-3 dispatch. Test results come only from saved logs.

中文摘要：
- 第 2 轮复审的 9 项阻断，已全部按一般规则修复，每项都有对抗用例。
- 更正上一轮的计数：classify 实为 21 项，总数 56，不是 22 项、57。
- 新增 241 站点配置。
- 在 241 上用真实入口做了整合走查，发现并修复 5 个缺陷（R3-1 至 R3-5）：
  - watchdog 取消扫描遇到不确定只扫一次，就一直等到 term；
  - 执行器把另一主线作业的子进程判为未知；
  - 241 配置的 TOOLS 改得过宽；
  - 回放工具没有按 pin 构建 bundle；
  - readback 的进程普查遇到不确定只做一次。
- 测试：243 回归 71/71，241 全套 55/55；241 整合走查 k6 r1→r2→r3 全部符合预期。

## Correction to round 2

The round-2 dispatch said `classify` had 22/22, 57 in total. The saved log `SERVER_TESTS/r1c1356` shows 21/21, so the total was 56. That count was mine and wrong; the reviewer's figure is right.

## General rules added in this round

- **G5. One contract per evidence class.** Each evidence class is verified under its own contract.
  - Completed runs use the acceptor's success contract.
  - Every non-complete run has its prefix verified by the classifier itself, with the acceptor's validator. Any prefix verdict the acceptor attached must agree with it.
- **G6. Values come from user words.** A user-facing decision (approval token, window minutes) is derived from the user's exact words and the exact text the user saw. It is never taken from a field the tool wrote.
- **G7. Same checks at every boundary.** Every boundary re-validates the same registered evidence (probe, monitor, terminal readback) from its own reads. It never trusts a value another step passed along.
- **G8. Destructive test steps need receipts.** A test step that deletes anything must first prove, by receipt, that it created the exact object.

## Item-by-item

| # | Rule | Change | Adversarial cases (test) |
|---|------|--------|--------------------------|
| 1 | G5 | `classify_started`: for COMPLETE, the success contract applies (`complete_run` → `validate_prefix_success`) and a failure record alongside it is contradictory | the unit fixture no longer attaches failure-prefix metadata to COMPLETE runs. Cases: PASS; failing gate; evidence failure; failure record alongside a COMPLETE run → refused. `cpass` (server): the real sanity run lraw1001 goes through accept v14 → classifier (original chain) and accept v15 → classifier (rerun chain) → PASS; a failing gate gives DEFINITE_FAIL |
| 2 | G5; typed rows | `prefix_pieces` (own `validate_prefix_failure`; attached verdicts must agree); `recorder_rows` (kinds step0_V0, scheduled, anomaly, validation, failure; update ranges; order; step rows exactly 1..n); F(ii) bound checked against every verified progress source; D2 now also covers recorder V0 values | UNKNOWN run with a valid curve and no failure record → (一); diagnostic row at 19,100 against steps ending at 19,000 → (四); refused: unknown kind, validation without a value, step0 not at 0, rows out of order, step rows not 1..n; invalid or mismatched prefix evidence → (四) |
| 3 | G6 | token = `"批准 " + sha256(body)[:12]`, where the body is everything the user sees before the single reply instruction; the body must name every plan SHA, the manifest, the review request and response SHAs and every scope. `review_request` is pinned in the approval record. `prepare_rerun_v1 finalize` writes the final request after the review | changed plan with the same manifest and the same reply; review request swapped; two reply instructions; plus the 13 round-1 cases rebuilt (16 refusals) |
| 4 | G6, G7 | window: the question names the exact job list; the reply must be a bare duration matching `minutes`; the approval expiry must not pass the window end. Gate and runner run `check_probe_evidence` (exact argv, SHA, inspection CLEAR, ≤ 30 min old, single-use claim naming this entry, one folder). The probe exempts only `target_tree` (exact command lines watchdog → supervise → batch → run-one → helpers, parent kinds, one session, the plan's spec SHA and the launch SHA when known) | window refused: 不同意, 好的, minutes not from the reply, reply with a condition, question about other jobs, future start, too short. Probe refused: claimed by another action, stale, not CLEAR, other command, stdout from another folder. Tree: exact tree only; path mention, other session, other spec, launch or task excluded |
| 5 | G7 | `monitor_rerun_v1`: `authorize` before SSH (approval via the single validator, ≤ 7 days, the locked active target, no open readback); exclusive lock file with a claim per task (≥ 30 min since any earlier claim); streams read with a 1 MiB bound and the call ended beyond it | real use in walk v3 (two calls); refusals covered by `check_monitor` cases and by `authorize`'s requirements (see open questions) |
| 6 | G7 | `readback_timing`: `_r1` may go without a monitor only after launch summary start + launch action seconds (policy-pinned summary); otherwise a monitor started after the policy-pinned predecessor finished; `check_monitor` requires exact argv, no truncation, the state's own entry, marker and attempt | `_r1` without a monitor inside the window refused; `_r2` without a monitor refused; approval-supplied lower bound refused; changed predecessor summary refused; monitor refused for: other argv, truncated, started before the previous action, other marker, other entry state (plus round-1 cases). Walk v3 `_r1` runs with no monitor on an absent root |
| 7 | G7 | `amended_state`: both terminal states are re-verified by `classify.classify`; the outcome must equal the registration, and a certified terminal must classify (四). Exceptions lead to REPORT_USER | certified not re-verifiable; certified outcome differs; COMPLETE outcome differs → REPORT_USER |
| 8 | positive absence | accept v15 requires `training_dir_present is False` for every not-started class; the classifier requires it on every rerun not-started branch, and an empty GPU-check map at zero admissions | unit: present, missing, GPU-check dir → refused. Walk v3: a self-consistent wire with `training_dir_present=true` is refused by acceptance |
| 9 | G8 | `server_replay_rerun_v1`: p1 refuses unless both roots and the marker's receipt are absent, then writes a receipt (device and inode of both directories, launch.json marker) under `selftests/drreplay_receipts/`; p2 and p3 act only on matching directories; p3 deletes the receipt | used in walk v3 |

## Round-3 changes found by the 241 integrated walk

The walk on 241 runs the real entry (executor, gate, runner, acceptor, real probe, VPN, clock and monitor). It exposed five defects. Each was fixed as a general rule, and each fix has its own adversarial cases.

| # | Found | Rule | Change | Cases |
|---|---|---|---|---|
| R3-1 | walk k2: the test watchdog stayed alive after the task finished; its proof would come only at the term deadline (~action_seconds after launch, about 20 h) | A cancel census that shows only uncertainty is retried, not given up | **supervisor v15, changed in place** (it had never been deployed). The derive script `derive_supervisor_v15.py` gains one asserted replacement. After the supervisor exits, the watchdog's cancel census is retried every `CANCEL_RETRY_SECONDS` = 1 s while it shows only uncertainty (unknown/unreadable, no live marker process), until clear (NOT_NEEDED) or the term deadline. A census with a live marker process still breaks to the unchanged term phase. The proof keeps the first and the last three cancel censuses (`CANCEL_KEEP` = 4); the acceptor uses the last. New SHA `a4d9594f…1849`, pinned in common v24 `REVIEWED_REPLACEMENTS` | `test_watchdog_retry_v1.py` (real `watchdog()` in its own session, scripted censuses, signals recorded, none sent): (a) 3 uncertain then clear → NOT_NEEDED at 3.1 s (term at 41 s), 4 scans, last clear, retry gaps ≥ 0.9 s; (b) 10 uncertain then clear → 11 calls, 4 kept (first + last 3); (c) a live marker process → exactly one cancel scan, then term → sweep, CLEARED at 46 s, nothing signalled |
| R3-2 | walk k3 r2: the executor's probe reading refused the other mainline's own short-lived `nvidia-smi`, a child of its CL125 job process | A process tree is attributed as a whole, but never on the GPU | **executor v14** (derive script `derive_executor_v14.py` + one replacement): a probe row whose parent chain (by ppid) reaches an other-mainline process counts as that job's process while it holds no GPU memory. A descendant on the GPU stays unrecognized (human decision). The rule extends only other-mainline trees | `test_probe_descendants_v1.py`: child and grandchild accepted (3 rows); refused: descendant on the GPU, same command line with another parent, no coexistence record, a stray child of the probe's own sshd |
| R3-3 | walk k1: gate init refused, "plain file required: update_execution_policy_gate_v8.py" | A site override changes only what it names | 241 profile: `TRANSPORT_DIR` (241 transport) is new; `TOOLS` (the policy writer) keeps its original value; the runner loads the transport from `TRANSPORT_DIR` | walks k2 to k4 pass gate init, open and close |
| R3-4 | walk k2 p1 (test tool): "bundle copy differs from the plan's bundle pins"; a refusal after the bundle root was created left it behind without a receipt | Test objects are built from the plan's pins, and a creation is recorded at once (G8) | `server_replay_rerun_v1.py`: each pinned bundle file comes from the original bundle if its SHA matches, else from the upload's file of that name if its SHA matches. Every source is resolved before anything is created. The receipt is written right after the bundle root is created (task root null) and completed after the launch. p2/p3 refuse a receipt without a task root | walk k3 p1 and k4 p1: 43 files from pins, receipts complete |

| R3-5 | walk k4 r3: a finished task (state COMPLETE, terminal BATCH_TERMINAL, watchdog NOT_NEEDED) read back as UNRESOLVED, because the readback's single marker census had unknown = 7 | An uncertain census is retaken; the readback never runs into its own deadline | **remote v16** (derive script `derive_remote_v16.py`, with replacements added in this round). While the census has unknown or unreadable rows, it is taken again, up to `CENSUS_ROUNDS` = 240 times, `CENSUS_RETRY_SECONDS` = 0.5 s apart, and never within `CENSUS_RESERVE_SECONDS` = 30 s of the readback deadline. A certain census ends the loop, with or without marker processes, because both COMPLETE and RUNNING_BY_READBACK (`stage_running`) need certainty. The last census is returned, so every acceptance rule is unchanged. Measured on 241 (`scan_noise241_v1.py`, read-only): 33 of 40 censuses were uncertain, all from processes of any user that exited between the `/proc` listing and the owner read | `test_readback_census_v1.py` (a real stub task launched by the real `launch` and finished; real `readback` with the scan wrapped). On 241: real → COMPLETE after 26 censuses; 3 forced uncertain → COMPLETE (≥ 4); always uncertain → UNRESOLVED after 240; a live marker process on a terminal state → UNRESOLVED (never COMPLETE); a 45 s deadline → UNRESOLVED after 29, no TimeoutError. On 243 the same cases pass, with real → COMPLETE after 1 census |

Two intermediate versions of R3-5 were wrong, and my own tests caught both before any walk used them. First, the loop stopped on any marker match. That left the stand-in RUNNING case (walk k5 r2) UNRESOLVED, because `stage_running` also needs certainty. Second, the loop had no deadline reserve, and the test's 120 s deadline raised TimeoutError. The k5 walk used the first version, so it was abandoned and its roots were removed by receipt. Its r2 record is kept.

Open question (not changed in this round): `a4_detached_process_v3.scan` reads a process's owner before it filters by uid. A process of any user that exits between the listing and the read therefore counts as unknown. A process that is gone cannot be a live marker process, so such rows could be dropped at the source. That would change a module of the original bundle (one more replacement), so I left it as a proposal. R3-1 and R3-5 make the chain tolerate this noise.

Disclosure for R3-4: the refused k2 p1 had already created `a4_dr_bundle`, which is also the formal bundle path. I removed it only after checking its identity: 43 files, all newer than the test start, the 243 wire SHA and our supervisor v15. The formal bundle would carry the 241 wire. The k2 test watchdog (pre-fix supervisor) ignores TERM. It was the only process carrying its marker, and its command line was exact. I ended it with KILL through a pidfd, then removed the k2 and k3 test roots after the receipt check (`cleanup_walk_241_v3.py`). After the VPN dropped at 12:14Z, an orphan sshd of our dropped test connection (started 20:09:47 local, no children) made the next probes fail the one-sshd rule. I ended it with TERM.

## Unit and `cpass` results (243, saved logs)

Round-3 regression on the final bytes, `SERVER_TESTS_r3fin.log` (all passed):

| Suite | Tests | Result |
|---|---|---|
| chain24 | 7 | 7/7 |
| chain24r1 | 13 | 13/13 |
| classify | 24 | 24/24 |
| cpass | 2 | 2/2 |
| stage17r | 14 | 14/14 |
| sup15 | 5 | 5/5 |
| wdretry (new) | 3 | 3/3 |
| probedesc (new) | 2 (5 cases) | 2/2 |
| rbcensus (new) | 1 (5 cases) | 1/1 |

Total on 243: 71 tests, 71 passed.

Earlier in round 2, two runs failed on fixture bugs in the tests, not in the code under review. Both were fixed in the tests only:
- `r2u1430` classify `test_recorder_row_types`: `KeyError: 'V0_ADE'`, from a prefix curve built from rows without V0 values (fix: `curve=False`);
- `r2c1442` chain24r1 `test_cli`: `Path + str` (fix: parentheses).

## 241 site profile (RERUN_V1_241)

This is new in this round. The user moved later work to server 241 (two RTX 5090; GPU0 is ours, GPU1 runs the other mainline's CL125). The user's words:
- "现在241上面快那肯定要尽快用上啊，我的意思是用241来继续推进";
- "不用问CL125了，我直接回答同意".

How the profile is built:
- It is derived by `POST_20261110_SITE241_V1/derive_site241_v1.py` with asserted replacements only.
- It sets WORK to `/home/thsxw/skillformer_obs_boundary_v1` and the host to 241.
- GPU0 is pinned by UUID. A PATH shim `nvidia-smi -i <GPU0 UUID>` is installed, and the probe checks its SHA.
- `site_rebase` maps the original 243 WORK prefix to the 241 WORK and changes nothing else.
- The expected bundle replaces supervisor v14, stage v17 and wire (241 WORK bytes), as reviewed constants.
- The CL125 coexistence record carries the user's verbatim reply.

Data verification: `setup241.sh` recomputed every role file against the 243 manifests, with this result:
- 4 manifests, 5,219 files, 23.8 GB;
- 0 mismatches, 0 missing;
- `SETUP_COMPLETE` at 10:11Z.

241 test results: full sweep on the final bytes, `SERVER_TESTS_t241r.log` (all passed):

| Suite | Tests | Result |
|---|---|---|
| site241 | 6 | 6/6 |
| stage17r_241 | 14 | 14/14 |
| classify_241 | 24 | 24/24 |
| sup15_241 | 5 | 5/5 |
| wdretry_241 | 3 | 3/3 |
| probedesc_241 | 2 (5 cases) | 2/2 |
| rbcensus_241 | 1 (5 cases) | 1/1 |

Total on 241: 55 tests, 55 passed.

Observed on 241 during the walk: GPU0 is shared with the whole lab, not only with the other mainline. Between 12:30Z and 12:51Z, the users waynecheng191 and tracg135 ran jobs on GPU0, at up to about 20 GB and 100%. A readback uses no GPU. A launch depends on the unchanged free-memory start rule, and the probe never counts other users' GPU apps as ours.

Disclosures for 241:
- In site241, two checks (`rebase`, `bundle`) need the original plan files, which exist only on the local host. On the server they record "local-only" and return. They are covered by `smoke241` on the local host.
- sup15_241 test (a) first failed with `LAUNCH_UNKNOWN` (t241a, t241b).
  - Root cause, from the diagnostic `sup15_diag241_v1.py` (t241d): the test built its bundle from 241's verbatim copy of the 243 bundle. That bundle's wire pins 243's WORK, so the watchdog's `own_root` refused at once and no state was ever written.
  - The test now swaps in the 241 wire, exactly as the expected bundle does (`c.REPLACED`).
  - The formal path was never affected: `prepare_rerun_v1.bundle_files()` uses `c.REPLACED`.

## Integrated walk on 241 (final bytes: label k6, `RERUN_V1_241/test-evidence/w241_k6/`)

The walk goes through the real executor v14, gate v24, runner v24, accept v15, classifier and amended_state, on a policy copy. Each readback is preceded by a real 241 probe with my recorded inspection, a real VPN check (`rasdial`, method record) and a real 241 clock measurement. Only the SSH hop is replaced: `server_replay_rerun_v1.py` runs each payload byte for byte on 241.

| Step | Server tests | Result |
|---|---|---|
| r1 (window-end route, no monitor) | `wk6p1` | READBACK_PASS, UNRESOLVED (task root absent); occupancy retained. p1 then replayed the real launch payload: LAUNCHED; the stage guard stopped (DEADLINE, failed `auth`), with no admission, no GPU query and no training directory; terminal COMPLETE with the watchdog proof inside 900 s |
| r2 (after the real monitor MON_R2, 13:39:35Z) | `wk6p2` | READBACK_PASS, RUNNING_BY_READBACK (stand-in session in our own test task, removed and files restored); occupancy retained |
| r3 (after the real monitor MON_R3, ≥ 30 min later) | `wk6p3` | READBACK_PASS, COMPLETE in 12.3 s (R3-5 retaking uncertain censuses); occupancy RELEASED by r3; launch SHA recovered by r3; p3 removed the test roots and the receipt |
| check | `check.log` | classifier: qout1003 class (三), "never admitted (NOT_STARTED_DEADLINE)"; amended_state STOPPED_EXHAUSTED. Refused tampers: extra file in RETURNED/, a terminal registration naming another readback, a not-started run without the absence attestation, a substituted GPU cap, a substituted bundle root. A valid receipt was accepted |

Earlier labels and why they stopped (all records kept):
- k1: R3-3.
- k2: R3-4 and R3-1.
- k3: its r2 was stopped by R3-2. The executor bytes then changed, so its synthetic review no longer covered them.
- k4: its r3 read UNRESOLVED (R3-5). That run did exercise the uncertain-census path end to end (READBACK_PASS, UNRESOLVED).
- k5: prepared with the intermediate R3-5 version, abandoned after r2.

No step was retried on one label after gate init, and no gate was left open: k2's executor closed its gate, CLOSED_PENDING_RESULT.

## Disclosures and open questions

- The `cpass` rerun-chain case uses the real files and the real acceptor. Its v17r admission guard fields are synthesized, because no v17r run has completed. The guard is produced by stage v17r's own `evaluate_guard`, and the run uses its own cap and horizon.
- Walk v3 on 243 was abandoned after its p1 was interrupted. Its test watchdog (pre-fix supervisor) still waits for its term deadline on 243, untouched. The integrated walk of this round runs on 241 (walk241, label k4). Its probe, clock, VPN check and monitor calls are real. Its review, approval and window confirmation are synthetic, as in v2.
- `monitor_rerun_v1.authorize` is exercised by the real walk calls. There is no separate unit refusal table for the monitor CLI. Its refusals are the same validators that are tested elsewhere: `check_rerun_approval` and the policy conditions.
