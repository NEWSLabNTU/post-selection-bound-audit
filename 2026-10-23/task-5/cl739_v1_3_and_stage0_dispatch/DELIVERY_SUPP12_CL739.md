# CL739 Supplement 12 delivery

**Synthetic acceptance passed on 241 for attempt 2. The freeze record is unsigned.** The package to review is [V1_3_PACKAGE_CL739_final2.tar](v1_3_final2/attempt2/V1_3_PACKAGE_CL739_final2.tar), SHA-256 `4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a`. All second-attempt paths below are relative to [the attempt directory](v1_3_final2/attempt2/). The top-level tar and freeze draft belong to the failed first attempt.

## Step 0 and plan

The dispatch and original receipt match the supplied SHA-256. The receipt ends in RESULT: PASS. All seven digest claims and three source-line claims matched. The gate's two code findings agree with the supplied sources. The previous 241 identity comparator checked the manifest after JSON normalization. Supplement 12 adds a raw-byte comparison for the manifest. See [step 0 evidence](records/s12_inputs.out).

First plan SHA-256 `86e0751ce87b620ee39ea3b91c4ddee3d6086e4a253846c40800744a8abdbff6`. Second plan SHA-256 `a7ae796e2614bc00e23a985848ad0627c52bdc5801cd3dab2c1cea5e094f9101`. Each was recorded before its respective acceptance run. All bound checks and test fixtures retained their bytes. Readback recomputed plan and file digests. [Second plan](v1_3_final2/attempt2/ACCEPTANCE_PLAN_CL739_SUPP12.md) · [Pre-run record](v1_3_final2/attempt2/records/acceptance_plan_digest_s12.txt)

## First attempt

In P33 hang the group exited at 2.99 s with DONE present and no timeout record visible. The 1 s publication allowance could expire before visibility. The logs do not identify which filesystem operation or scheduling delay occurred. The suite had one failure in 30 tests. Both identity processes exited with rc 0. The runner skipped the subsequent fault suite and comparisons after the failed regression suite. All first-attempt artifacts were retained. [First raw suite](fetch_final2/tests_supp11.log) · [Revision rationale](records/S12_ATTEMPT2_REASON.md)

## Second attempt on 241

The second candidate reserves at most 15 s of the registered 30 s margin for record publication. Failure returns control early. Expiry sends the termination signal even if the writer is still blocked. The normal P33 hang and signal-blocked cases terminated at 2.24 s and 3.26 s with timeout records visible. The 30 unchanged suite selections, including the package-external P34F, passed. [Raw regression suite](v1_3_final2/attempt2/fetch_final2/tests_supp11.log)

| Check | Observed |
|---|---|
| Signal-blocked busy loop with watchdog record write raising OSError | Second candidate exited at 2.04 s with rc −9. The prior final package survived the 32 s bound and required harness cleanup. |
| Same loop with a 65 s writer stall | Second candidate exited at 16.98 s with rc −9. The prior final package again survived the bound. |
| Writer killed after flushing the first JSON byte | During DONE publication both public files were absent and the driver classified engineering_failure. During MANIFEST publication DONE parsed and the driver classified complete while the manifest was absent. The old writer left a visible opening brace in each interrupted target, and the old partial DONE triggered the driver parse error. |
| G_direct and P_del on syn_noise | Each ran once on this candidate, with rc 0. Each matched all 18 r2 files byte-for-byte, including DONE and MANIFEST. Each added only the readings file, whose parsed values matched the corresponding s11_final output. The local comparator controls rejected a whitespace-only manifest mutation and a single changed reading. |

The four fault conditions used the P33 chain-like launcher under the 241 nohup/setsid run, with instrumented synthetic subprocesses and unchanged package sources. Old-package controls used the same harness. The wrapper recorded signal-ignore mask 0x7. The run ended at 02:30:33 UTC+08:00. Twelve raw log files were recovered and checked against server digests. Historical tests emitted ResourceWarning messages about unclosed handles. Their recorded outcomes are in the raw suite. [Faults](v1_3_final2/attempt2/fetch_final2/faults.log) · [Identity comparisons](v1_3_final2/attempt2/fetch_final2/launch.log) · [Readback](v1_3_final2/attempt2/records/s12_readback.out) · [Comparator controls](records/s12_identity_controls.out)

## Package and unsigned record

The staged tree, tar members and digest list agree for all 49 files. Only cl162/s07_watchdog.py and cl162/run_planted.py differ from the prior final package. The 07 copy, driver and reading module retain their bytes. The earlier external comparison scripts are intact. The scoped record diff changes the supersession block and the Supplement 09 watchdog account. It documents delayed SIGKILL effectiveness during uninterruptible I/O and the observable gap between DONE and MANIFEST. [Staged code](v1_3_final2/attempt2/v1_3_final2/code/) · [File digests](v1_3_final2/attempt2/V1_3_FINAL2_FILE_SHA.txt) · [Code diff](v1_3_final2/attempt2/records/final2_vs_final.diff) · [Unsigned freeze record](v1_3_final2/attempt2/FREEZE_RECORD_v1_3_r2.md) · [Record diff](v1_3_final2/attempt2/records/FREEZE_RECORD_v1_3_r2.diff) · [Scope check](v1_3_final2/attempt2/records/check_s12_scope_run1.out)

## Prerequisites and session audit

- **Prerequisites for scope and supersession.** The dispatch receipt, C01–C10 and prior final tar are enumerated by observed and expected value in records/s12_inputs.out. The reference tar supplies all 49 members. The original freeze record supplies the unchanged text.
- **Prerequisites for the 241 results.** SSH 3249 and 3257 are the two read-only preflights. Each stdout lists the synthetic labels directory, object-ID cache, prior package and test paths, identity references and the three absent destination paths before deployment. SSH 3250 and 3259 record package and harness verification and launch. SSH 3255 records the first P33 diagnostic. SSH 3288 and 3293 are the complete raw fetches. For each, the entirety of request.txt, stdout.txt, stderr.txt and meta.json in the corresponding numbered directory is the source. The identity runs used the Supplement 11 feature set and object IDs with syn_noise labels. The unit-test real-mode branch used generated synthetic fixtures.
- **Tools.** Both attempt directories contain the launch, fault and comparator scripts bound in the plan. The unchanged test harnesses create and clean up their own synthetic fixtures and process sessions. The final local readback checks the 36 file comparisons, two readings comparisons, both suite summaries, run status, plan and script hashes. No real label or gain table was opened.
- **Background.** The Supplement 11 delivery, launcher, session scan and comparison sources established the baseline procedure. Earlier attempts' evidence is kept separately. The current Codex tool-call scan is [records/scan_session_s12_utf8.txt](records/scan_session_s12_utf8.txt). It identifies calls from the new dispatch through delivery, flags signal and replacement operations, and abbreviates embedded script payloads. Full scripts, SSH requests and package diffs supply the omitted payloads. This scan covers Codex-issued calls, not system calls inside Python or remote subprocesses.

The first scan stopped at the Windows GBK stdout encoder on U+2212. Its 34 lines remain in records/scan_session_s12.txt. The identical scanner with UTF-8 output recorded 82 calls through the scan invocation. This final report-link update followed the scan.
