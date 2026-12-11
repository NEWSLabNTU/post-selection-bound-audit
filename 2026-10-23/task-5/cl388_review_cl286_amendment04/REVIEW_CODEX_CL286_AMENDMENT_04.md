# CL286 amendment 04 — independent diff review

Reviewed 2026-11-20 (Asia/Taipei). References below are relative to `cl286_noise_controls_execution/`; unqualified Python filenames mean `amendment04/`. This is a static review, not an execution authorization.

The dispatch SHA-256 is `d33e0a5de5060987d4889345efdf6d51d88ef0bb5065c3c23c324e172473a2ad`. Every hash in its input list and the report's “交付与身份” section matched. I also verified all 43 members of `PRE_REVIEW_SOURCE_SHA256.json`, both new authority copies, amendment03's 32 manifest members, and the prior ACCEPTANCE hash. An independently reconstructed complete source patch is byte-identical to `SOURCE_DIFF.patch`. Archives were hashed, not opened.

## Numbered findings

1. **MUST — Reconcile access evidence before refusing or starting continuation.** `cl286_truth.py:147–150, 317–321, 350–361, 574–594`; `cl286_controller.py:448–480`.

   Evidence: `poll` exports only `journal/*.receipt.json`. A dead parent can leave a completed `.actual.json` without a journal envelope; `--attach` sees no access and exits. If the parent and worker die with only `.opened.json`, neither attach nor continue makes an interrupted receipt: continue rejects before launching. A stopped actual receipt is rejected at line 578 before journaling. Completed receipts can also be rejected on payload/product verification before they are logged. Independently, controller `--continue` polls only for liveness, launches, and only later calls `acknowledge_snapshot`. Thus a failed continuation, including an acknowledgement-timeout terminal, can leave even an existing journal receipt unlogged. Preventing a second open does not satisfy the obligation to log the first one.

   Smallest fix: add reconciliation of dead-run receipt/marker evidence, without starting a role or reading result values, and invoke it before either continuation rejection or launch. Publish a stable receipt from the actual record, or an explicitly incomplete/uncertain access record from the retained evidence; preserve conflicts for review. Log stopped accesses too. Eligibility to resume must be checked separately from the obligation to log. Keep opened-without-actual refusal. Check beforehand with synthetic parent/worker deaths after the marker, after actual publication, and before journal publication; corrupt a synthetic payload; repeat attach/continue and verify one authoritative entry and zero further opens. Also test continue after acknowledgement timeout without an intervening attach.

2. **MUST — A physical open can precede its only open marker and be reported as zero opens.** `cl286_runtime.py:135–153`; `cl286_truth.py:414–416, 480–496, 587`.

   Evidence: `Access.acquire` calls the truth constructor at line 141; only after it returns, or raises into the handler, does it increment and persist the open marker. A hard death inside/just after the constructor can occur after the file is open but before that marker exists. `interrupted_receipt` treats a draft without a marker as definitely unopened, and `run_truth_stage` journals only truthy `opens`. This is inherited code, but the new recovery claim still encounters it. The draft guard prevents an automatic second open; it does not prevent losing the first access from the log.

   Smallest fix within receipt/continuation scope: persist a conservative attempt-intent before entering the constructor and distinguish “confirmed unopened” from “may have opened; count unknown.” Unresolved attempts must be accounted for and must never reopen automatically. Do not change the one-open counter or claim an exact zero from missing evidence. Any proposal to move the actual `Access` open/counter code itself needs an explicit scope amendment. Check beforehand with a synthetic constructor that records its open and exits before returning, and with termination during marker writing; verify an uncertainty receipt, no duplicate entry, and no reopen.

3. **MUST — The authoritative desktop append is not recoverable from a torn write.** `cl286_controller.py:61–106`.

   Evidence: one `stream.write(entry)`, flush and fsync is a durable completed append, not an atomic append of the entire Markdown/JSON entry. A desktop crash during write/flush can leave a prefix. If the key is present, `existing_receipt` rejects the incomplete section permanently. If the numbered header is present but the key is not, the next call advances the number and appends another section after the damaged one. A partial UTF-8 character can prevent parsing altogether. Existing idempotency tests exercise complete entries, not these states.

   Smallest fix: persist a complete pending-append record containing the exact prior length/hash, number, timestamp and entry bytes before touching the log. Under the same exclusive writer, recognize an unchanged prefix or an exact partial prefix of that pending entry and append only its missing suffix; verify and fsync before acknowledging. Preserve unrelated/conflicting bytes and stop for review; never truncate or rewrite prior log text. This retains SPEC line 145's append-only rule. Check beforehand on a disposable Windows log by terminating after every meaningful byte boundary, including before/inside the key and UTF-8 text, then recovering with concurrent appenders.

4. **MUST — The continuation payload is stored in WORK, contrary to the storage boundary.** `cl286_truth.py:77–94, 130–139, 446`; `config.json` (`paths.run`); `SPEC_CL286_v0_3.md:122,216`.

   Evidence: A-role per-window scalar tables are written to `WORK/truth_run_01/<role>.result.json`. They are not minimal run logs. Their scalar content is within the allowed class, but calling them IPC checkpoints does not exempt their location. In addition, `cl286_truth.py:413` and `cl286_controller.py:128` still say A produces no files.

   Smallest fix: place these payloads in a deterministic, task-owned continuation subdirectory of the already bound DATA area; retain only identity/path/hash metadata in WORK. Update persistence and recovery together, check that destination's capacity, and correct the A receipt disposition. No new numerical field or desktop transfer is needed. Check beforehand with synthetic payloads, directory-containment assertions, and a controller-transfer inventory showing that only metadata crosses to the desktop.

5. **MUST — T7 confuses a reused PID or zombie with the original live training process.** `cl286_preflight.py:310–355`.

   Evidence: `training_process_present` returns whether `/proc/588710/stat` exists. It discards the boot/start identity already available from `process_identity`, and does not exclude state `Z`. With an end record and an unrelated process at that PID, `finished` remains false; old slow epochs continue raising `TrainingEpochPause`. A long-lived replacement process can block h indefinitely. The helper is replaced by booleans in the T7 tests.

   Smallest fix: compare against the original training process's recorded identity (boot ID/start ticks and bound command/run identity), and exclude zombies. Do not establish the original identity by trusting whatever happens to occupy the PID later. Keep the end-record requirement and the running-training 1800-second boundary. Check beforehand using process-metadata fixtures for matching, gone, zombie and reused PID; later confirm the named timing/end metadata and original process identity on 241 without opening research data or sending a signal.

6. **MUST — A reused process-group number can block continuation on an unrelated process.** `cl286_truth.py:113–119, 173–174, 318–319`.

   Evidence: `same_process` protects against PID reuse, but `group_present` asks only `killpg(recorded_number, 0)`. A different group with that number yields true, regardless of boot/start identity; lack of permission can raise an uncaught `PermissionError` instead. Either prevents continuation although this run is gone. Signal zero delivers no signal and does not stop/alter that unrelated process; the defect is the unqualified liveness decision, not destructive signalling.

   Smallest fix: replace the bare group-number probe with read-only `/proc` identity checks bound to this launch/session, including any surviving task children. Ignore a proven reused group; continue to refuse while an actual task child lives. Do not simply delete the orphan-child check. Check beforehand with synthetic process metadata for a dead leader/live task child, reused leader/group, reboot and permission failure; assert that no nonzero signal is sent.

7. **MUST — Startup and preparation checkpoints have unrecoverable interruption gaps.** `cl286_truth.py:169–188, 317–333, 549–560`; `cl286_controller.py:450–469`.

   Evidence: after run-directory creation but before `launch.json`, a failed launcher leaves `state='starting'`; another fresh launch fails `mkdir(exist_ok=False)`, while continue refuses a “starting” run. Death after `launches/0001.json` but before `launch.json` also leaves an immutable history entry with no accepted current launch. For a later generation, death between history publication and replacing `launch.json` makes retry collide with the same generation's different timestamp/PID. Finally, a valid launch that dies before `prepared.json` can never continue because missing preparation is rejected even when no role was attempted. These are pre-access blocks, not protection against a repeated open.

   Smallest fix: under the run lock, reconcile immutable launch history/current launch and distinguish an abandoned startup from a live starter using the recorded request/process identity. Reuse/reconcile the committed generation rather than overwriting its history. Permit the original truth-free preparation to finish when same-identity evidence proves no role attempt occurred; retain the conservative refusal otherwise. Do not remove directories to bypass the guards. Check beforehand with synthetic termination after each startup write, before detached execution, and on both sides of `prepared.json`; require either safe continuation or a precise unresolved-live-owner refusal.

8. **MUST — Interrupted preflight e cannot be resumed if its probe file already exists.** `cl286_preflight.py:243–248, 400–418, 448`.

   Evidence: e creates the fixed `synthetic_handle.h5` with mode `x`; its passed `e.json` is written later. A crash between those operations leaves no passed checkpoint. Continue correctly retries e but the fixed filename makes it fail, producing a genuine-failure record and blocking subsequent continuation. The before-h test cannot encounter this gap because e has already passed.

   Smallest fix: give each uncompleted e attempt a fresh task-owned subdirectory from the allowed step orchestration, as h already does. Preserve the prior probe as evidence; do not open or delete unknown files. Check beforehand with an operator-created synthetic probe, terminate after its creation/before `e.json`, and verify that continue preserves a–d and completes a new e attempt without touching development truth.

9. **MUST — A crash around CL168 output publication makes truth-free continuation collide with existing output.** `cl286_truth.py:612–622`; unchanged `cl286_roles.py:315–346`; `vendor/wrap_cl168.py:121–123`.

   Evidence: `roles.cross` writes staging and promotes `authorized-out` to `out` before the new `cross_<n>.completed.json` is committed. If the process dies during this work or after promotion but before the checkpoint, continue sees no checkpoint and invokes `roles.cross` again. The wrapper rejects nonempty staging/output; even an already completed, valid `out` is not adopted. B/C accesses are not reopened, but the run is blocked solely by an interrupted publication sequence.

   Smallest fix: in the continuation orchestration, persist the cross attempt's identity first, verify and adopt an already completed promoted set using its wrapper reconciliation evidence, then commit the checkpoint. For an incomplete task-owned attempt, preserve its directories under attempt history before rerunning only the truth-free wrapper with fresh destinations. Do not loosen guards or modify its numerical code. Check beforehand with synthetic stops during staging, after promotion, and before/after checkpoint publication; verify unchanged B/C open counts and output hashes.

10. **SHOULD — Complete the function-scope evidence for all four files.** `amendment04_checks/FUNCTION_SCOPE04.json` (`functions`); `tests/function_scope04.py:9–16,53–65`; `REPORT_CL286_AMENDMENT_04_PRE_REVIEW.md:159–210`.

    Evidence: the report's explicit “允许” lists cover truth/preflight only. They correctly describe their changed predecessor functions, but there is no equivalent controller/runtime function inventory. My independent inventory below covers the omission. Smallest fix: include those two files, changed/deleted/new functions and bases in the next evidence revision; do not represent the current two-file table as a four-file proof.

11. **NOTE — Release material is intentionally pending; its generation contract must be written before freeze.** `REPORT_CL286_AMENDMENT_04_PRE_REVIEW.md:12,51`; `cl286_runtime.py:73–80`; `cl286_controller.py:398–403`.

    Evidence: the inherited manifest is byte-identical, still lists the deleted release helpers and old source hashes, and cannot authenticate amendment04. No remaining Python import or executable reference to `prepare_release`, `release` or `release03` was found in amendment04; the report generator merely mentions their removal. Removal is within the permitted tests directory. The blocker is not a dangling import. Smallest required written release procedure is given below; generating a corrected manifest alone is not sufficient evidence for freeze.

## Independent scope and numerical check

I parsed source as data with `ast`, hashed every function including nested functions and decorators using its original source bytes, and did not import either package. Results:

| File | Old/new functions | Unchanged old functions | Changed/deleted predecessor functions and scope |
|---|---:|---:|---|
| controller | 12 / 20 | 6 | `append_receipt`, `append_success`, `fetch_reports`, `main`, `receipt_text`; removed `main.reply`. T2–T5/T8 transport, idempotency and naming. Nine new functions/methods implement receipt formatting, file evidence and short connections. |
| truth | 14 / 41 | 9 | Exactly the report's allowed `run_role`, `run_truth_stage`, nested `run`, `remote_journal`, `main`. All 27 additions match its list. T1/T2/T4/T5, subject to findings above. |
| preflight | 28 / 31 | 24 | Exactly allowed `training_epoch_check`, `preflight_journal`, `run_preflight`, nested `step`. Three additions are `training_process_present`, `save_check`, `perform_rehearsal`; exception class adds no function. T2/T5/T7. |
| runtime | 18 / 18 | 17 | Only `authenticated`: one literal `amendment03_deploy.tar` → `amendment04_deploy.tar`, T8. Access counting unchanged. |

For reproducibility, these are SHA-256 digests of each complete `{qualified_function_name: source_SHA256}` dictionary, serialized with sorted keys and compact JSON separators:

| File | Amendment03 inventory SHA-256 | Amendment04 inventory SHA-256 |
|---|---|---|
| controller | `47cca825a60bd320498fc49c004f3a5c3f6429d463c36338aeade561bc7b3c4c` | `0e119fae8873536f538e8b7919245431105e596c00cb5bab2e34c08399a7223e` |
| truth | `52089511c84ea7245bb0e1be074df90fd4d81bf141c004abd4f8de3ffcfd48c1` | `1e05fe1d08bb3c950c029dd5228c6e50276bd24f7c4ef9f9938f2218604c8ba6` |
| preflight | `94ab95c8aeb28ee6cd730e4adb6ec783bb89bd0a3111db78dbe005fb353c8cd2` | `c2ab9a1234d973be0cebd9ca8be9225ee8a77f8a4306ad94a9d13fb7b7582e55` |
| runtime | `9bd002e898980529268c3c63c9431b02a3726093a12d5aa32480da6717395223` | `c30701ef53b960d0f2844b886437c1bfbfc4a3599a4964f789211b468c6cbeb2` |

Every old/new function hash recorded by the executor for truth/preflight matched my own calculation. `run_role`'s 52-line body from receipt initialization through `receipt['end'] = now()` is exactly unchanged (`da8b6a4f58ddc2a0f0f8befdf9de40fd078c7b1a7ead269f04343ac18cc3c331`); this includes numerical dispatch, access, finish and close. The 34-line block from `stage = 'authenticated scalar reporting'` through `report['accesses']` is exactly unchanged (`50f7c82565ee0112902c15ad1d33c273a9a9daa6a7ab7603947e875c1ae3047f`). The A/B/C call order and numerical summary expressions are unchanged; the cross checkpoint wraps the existing cross call.

`cl286_analysis.py`, `cl286_roles.py`, `cl286_constructed.py`, `manifest.json`, both vendor files and all four authority files are byte-identical. Configuration comparison found only the exact transport block and two appended authorities; all 15 previous authorities remain identical and in order. No numerical threshold, budget or capacity change was found. File-level differences are confined to the four allowed Python files, configuration, tests, and T8's external authority copies. The new payload's placement is the specification violation in finding 4.

## Durable writes and interruption table — truth

The actual order is **payload before actual receipt, desktop log before remote acknowledgement**. For one successful A role:

| Symbol | Write / operation | Source |
|---|---|---|
| S | Launch request; immutable launch history; `launch.json`; initial heartbeat; `prepared.json`. Periodic heartbeat replacements continue independently. | truth:186–203,327,560 |
| D | `<role>.draft.json`, exclusive create, flush/fsync. | truth:414; runtime:36–46 |
| O | Physical constructor open, then `<role>.opened.json`, exclusive create, flush/fsync. Open itself is not a checkpoint. | runtime:141–153 |
| W | Numerical work; for B/C, standard products are written and inventoried. Handle close precedes the following payload write. | truth:417–444 |
| P | `<role>.result.json`, atomic immutable publication. | truth:446;77–86 |
| A | `<role>.actual.json`, atomic immutable publication; then pipe send/child join, neither durable. | truth:449–471 |
| J | `journal/<seq>_<role>.receipt.json`, including payload hash and persisted expiry. | truth:240–255 |
| L | Authoritative desktop Markdown/JSON entry, then flush/fsync. | controller:85–106,360 |
| E | Desktop `<role>.json`, acknowledgement metadata, flush/fsync. | controller:361;257–268 |
| K | Remote `journal/<seq>_<role>.ack.json`, atomic publication and readback hash. | controller:369–372; truth:339–347 |
| Q / H | Desktop `.ack_confirmed.json` and remote `<role>.acknowledged.json`. These are concurrent successors of K, with **no ordering between them**. | controller:373; truth:594 |
| N | Next role's draft/open, after H and any intervening summary/cross work. | truth:600–622 |

Notation: “attach” never launches; “continue” below assumes prior truth-continuation review, same identities, dead task group and no genuine-failure terminal. A hard remote crash means the parent is gone; if a worker survives, it can still advance P/A, and continue must wait until the owned group is gone. A child-only crash with a surviving parent follows `interrupted_receipt`, which is different from loss of the parent. Disk-loss/power-loss guarantees are not inferred from a process-crash analysis.

| Interruption interval | Persisted state (remote / desktop) | Remote process crash: attach and continue | Desktop crash or network drop: attach and continue | Open/log/run outcome |
|---|---|---|---|---|
| Directory/request → launch history → current launch → prepared (each boundary) | Partial S / session evidence, no access entry | Attach reports absent/starting/exited. Continue can reject missing/current launch or preparation, or collide with history; finding 7. | Remote can complete startup; attach finds original PID. Continue refused while alive. If launch never occurred, stale startup remains. | No access yet; unnecessary permanent block possible. |
| Prepared → D | Prepared; possibly no draft / no L | Attach stops dead run. Continue can run this role if no draft exists. | Remote proceeds independently; attach catches J later. Continue refused alive. | One future open; no lost completed access at this boundary. |
| D → physical open → O | Draft, perhaps open without marker / no L | Without O, surviving parent may falsely report zero; dead parent exports nothing. Continue refuses draft or missing actual. | Remote proceeds to P/A/J; attach later logs. Continue refused alive. | No automatic reopen; actual access may be unlogged/unknown (finding 2). |
| O → end of work/close → P | Draft/O; possibly B/C partial products; no A/J / no L | Parent alive/child dead: interrupted receipt can reach J. Parent dead: attach sees none; continue rejects. A worker that finishes can advance to A but parent cannot publish J. | Detached role finishes and waits at J; attach logs then acknowledges if within deadline. Continue refused alive. | No second open. Parent-loss case leaves access unlogged; incomplete access intentionally cannot resume. |
| P → A | D/O/P and completed or stopped work; no A/J / no L | Attach sees none. Continue rejects opened-without-actual, despite payload. | Remote normally writes A/J; attach logs it. Continue refused alive. | No second open; cannot claim completion from P alone. Unlogged after parent loss. |
| A → pipe completion → J | D/O/P/A, no J / no L | Attach does not read A. Continue can publish completed A only after launch and payload/product checks; stopped/damaged evidence is refused before logging. | Remote publishes J and waits; attach logs it. Continue refused alive. | Completed access can remain unlogged. No reopening of this role; finding 1. |
| J → L | D/O/P/A/J / no L | Attach logs and acknowledges J before reporting dead status. Continue launches first; may fail on original expiry or terminal before reconciliation. | Remote waits, heartbeat runs. Attach appends once then K. Connection failure retries every 60 seconds. | No next open before K. If expiry occurs, terminal failed; attach still logs, then stops. |
| During L (not a completed write) | Same remote J / partial or absent L | Attach can encounter torn log; continue does not repair it. | Remote waits; attach can fail permanently or append after a partial header. | Missing/partial/duplicate numbered section possible; finding 3. |
| L → E | J / complete fsynced L, no E | Attach recovers original ack from L and writes K; dead run needs reviewed continue. | Attach's new session reconstructs ack from L. A half-written old E is not reused by that new session. | Exactly one complete log entry; no second append. Remote cannot advance yet. |
| E → K | J / L/E | Attach verifies L, sends K. Continue starts first; still subject to expiry/terminal rules. | Retry sends the same response. A failed SSH can leave K absent or fully present, never a published half-K. | L remains exactly once. No next role until K. |
| K → Q, with H absent or present | J/K; maybe H / L/E, no Q | Attach verifies L against K and writes proof; continue recovers A and K if otherwise eligible. | Remote can write H and begin N before Q. Attach verifies existing L/K instead of appending. | Exactly one L. Current role never reopened; next role may already be underway. |
| K → H, with Q absent or present | J/K, no H / L/E, maybe Q | Attach verifies/records K. Continue replays A/J/K and writes H, without reopening. | Remote writes H; desktop proof is independent. Attach safe under complete-write assumptions. | Exactly one L; next role waits for H, not Q. |
| Q and H → N | D/O/P/A/J/K/H / L/E/Q | Attach logs any later J then stops. Continue skips completed role and resumes first untouched role. Cross boundary has finding 9. | Remote proceeds until next unacknowledged J; attach catches up. Continue refused alive. | No repeat open for completed role. Partial next role follows earlier rows. |
| Final role → aggregate report → terminal history/current terminal | All role evidence; maybe success report / all L, perhaps no fetched report | Attach reconciles J first, then fetches report; complete success report can establish success without terminal. Missing report needs reviewed continuation; genuine failure refuses. | Detached reporting completes; attach fetches/verifies/publishes, `append_success` prevents a complete duplicate section. | No additional truth access for reporting. Partial success-report append stops for reconciliation (controller:241–244). |

Caught failures also write `STOP_REPORT_CL286.md`, terminal history and current terminal; preflight writes its report in `finally`. Those writes are not guaranteed after a hard kill. Child exit after A but before a clean join can add stopped/exitcode information to the parent's receipt while A still says completed (`truth:468–470`); reconciliation must preserve and explain both, not choose completion merely to resume. No normal recovery path reviewed here deliberately opens an evidenced role twice. That conclusion does not excuse the missing/ambiguous log paths.

## Preflight a–j interruption table

`preflight.identity.json` precedes the checks. Each check calls its implementation, then atomically writes `<letter>.json`; passed records are reused only with the same run/freeze/binding identity. A missing record repeats the step; a recorded failure refuses continuation, except `等待训练结束`. An ordinary desktop/network loss does not interrupt remote a–h: the remote advances to i and waits. Attach never starts a new process; continue while that process/group lives is refused. Preflight never appends an access entry; the desktop log must retain its original SHA.

| Boundary / item | Remote writes before its passed record | Remote crash and subsequent continue | Desktop crash/network drop and attach | Log/open consequences |
|---|---|---|---|---|
| Identity → a | Identity only; a validates authentication, gates, seals and H5 stat | Missing identity after launch currently blocks. Once identity exists, absent a repeats a; passed a skips. | Remote performs a; attach later reaches i. | No development open; no access entry. |
| a → b | a.json; b performs late checks | Passed a retained; missing b repeats; failure b stops. | Remote proceeds. | No development open/log append. |
| b → c | a/b; c decodes permitted nontruth inputs | Missing c repeats; passed c skips. | Remote proceeds. | Same. |
| c → d | a–c; d synthetic scoring parity | Missing d repeats; passed d skips. | Remote proceeds. | Same. |
| d → e | a–d; e creates synthetic_handle.h5 before e.json | If probe exists without e.json, retry fails mode x; finding 8. Passed e skips. | Remote finishes e; attach does not reopen probe. | Synthetic handle only; no development access. |
| e → f | a–e; f module/sentinel checks | Missing f repeats with new process modules; passed f skips. | Remote proceeds. | No development open. |
| f → g | a–f; g temporary permission probe/capacity evidence | Missing g repeats using a new UUID probe; passed g skips. Orphan self-created probe may remain. | Remote proceeds. | No development open or journal append. |
| g → h | a–g; h_attempts/<unique>/rehearsal and synthetic output/resource files | Missing h repeats in a fresh attempt; completed h skips. Real h failure stops; training pause can continue. Must wait for owned surviving children. | Remote continues synthetic work, then waits at i. | Only synthetic opens; T7/group-identity findings still apply. |
| h → i receipt | h.json; J_PREFLIGHT with nonce/expiry | Missing i re-enters exchange, reuses J/nonce; original expiry still applies. | Attach verifies unchanged desktop log and current desktop checks, supplies ack. | No access append. |
| i receipt → desktop evidence → remote ack → i.json | J; desktop preflight_ack; remote K; then i.json | If K exists, repeat i accepts it even after expiry; otherwise timeout may fail. Continue currently launches before reconciling. | Exact ack retry/readback; crash after K leaves remote able to commit i. Concurrent Q/i writes are independent. | Same log hash; failed/changed hash blocks acknowledgement. |
| i.json → j.json | i records ack including desktop SHA; j derives confirmation | Passed i reused; j is rewritten from that ack, with old j archived if present. | Remote finishes j; attach can verify/fetch completed report. | j references the original acknowledged desktop evidence; new attach checks are additional evidence. |
| j → PREFLIGHT.json → report → terminal history/current terminal | Passed checks, then reports/terminal | Passed steps reused and report rebuilt if no genuine-failure terminal. Existing failure record is preserved/refused. Completed report can be fetched without terminal. | Attach reconciles i before terminal handling and fetches report. | No development access or access-log modification. |

## T1–T8 disposition

| Item | Disposition and source |
|---|---|
| T1 | **Implemented with unsafe recovery gaps.** `truth:163–194,295–333`: setsid/nohup, redirected stdin/stdout/stderr, launch identities and flock. `>> run.log` preserves earlier attempts instead of overwriting, a safe difference. Startup recovery needs finding 7. |
| T2 | **Implemented for ordinary completion; incomplete for crash accounting.** `truth:229–292,339–347`: atomic receipt/ack, persisted 24-hour deadline, 60-second heartbeat and next-role gating. Findings 1–2 cover accesses that never reach a receipt. |
| T3 | **Implemented for completed log entries and network loss; incomplete for torn log writes.** `controller:144–146,271–373`: 60-second SSH lifetime, 30-second polling, 60-second unlimited reconnect, per-failure evidence, conflict rejection and ack readback. Finding 3. |
| T4 | **Partly implemented.** `controller:383,448–487`: attach reads launch/heartbeat and never launches, reconciles published J before terminal. It cannot reconcile orphan A/O evidence; finding 1. |
| T5 | **Partly implemented.** `truth:169–180,549–622`; `preflight:400–418`: same identities, dead-run guard, passed-step and completed-role reuse, incomplete-open refusal. Findings 1,6–9 prevent complete recovery. Prior review for truth continue is a procedural instruction/help text, not an enforced approval token. |
| T6 | **Implemented as ordered.** Configuration transport is exactly 30/60/24/60; all old values unchanged, including 1 TB/80 GB. Authority additions are the explicit T8 exception. |
| T7 | **Literal PID-existence interpretation implemented, but unsafe blocking remains.** `preflight:310–360`: end record plus absent PID bypasses duration rejection; live/unproven finish retains >1800 rule. Finding 5. |
| T8 | **Code/local naming implemented; release/deployment intentionally pending.** `controller:53–55,120,235–244,398–407`; `runtime:73`; exact two local authority copies verified. Fresh manifest/tar/freeze/v3 and remote copies are not certified by this review. |

## Continuation payload and desktop boundary

`Roles.search` (`cl286_roles.py:193–231`) returns a dictionary keyed by `(method, amplitude_index)`. `persist_role_result` stores the same lists of row dictionaries; `recover_role_result` reconstructs those keys. It adds serialization metadata `schema`, `role`, `method`, `index`, `rows`, `is_none`; therefore the JSON is not literally the old in-memory object with nothing added, but it adds no numerical observation. B/C's former `None` becomes empty rows plus `is_none=true`. The allowed row fields are exactly:

| Fields | Meaning / allowed class |
|---|---|
| P, mean, worst | Per-window reduced gain/loss scalars from the existing ADE calculations; allowed scalar class, not raw draws. |
| P32 | Existing aligned maximum scalar, or null outside support; not a quantile or per-frame vector. |
| H | Existing per-window headroom scalar; no new truth read. |
| n, L_w | Draw count and legal-action support metadata. |
| window_id, vehicle_day, recording_id | Existing identity/group metadata. |
| method, index, schema, role, is_none | Encoding/continuation identity, not experimental measurements. |

`cl286_analysis.py:58–69` reduces the draw vector before it reaches the returned object. No truth coordinates, trajectories, masks, per-frame errors, draw vectors or small-cell quantiles are persisted by this new payload path. The whitelist checks field names, not a general recursive type schema; the actual unchanged producer supplies scalar/identity values. Finding 4 remains necessary because the location is WORK.

Controller transfer audit: local reads comprise configuration/freeze/manifest/source hashes, the authoritative log, report bytes and its own evidence. Remote RPC polling returns identity/state, launch, heartbeat, terminal, receipt/ack envelopes and report-name presence. Launch returns PID/request; ack returns the response and hash. `fetch_reports` requests only `REPORT_CL286.md`/`STOP_REPORT_CL286.md`, or `PREFLIGHT_REPORT_CL286.md`. It never requests `.result.json`, products or per-window tables. Success report rendering contains aggregate analysis and access receipts; it does not include the recovered row lists. The preflight report includes synthetic resource summaries/receipts, not payload rows.

Receipt fields contain role/seed/epsilon, times, counts, status/error, path/hash provenance, gate/unlock metadata, planned support, authority/freeze identities, product path/hash inventory, optional last-window identity and `resume_result_sha256`. Journal envelopes add run/mode/sequence/creation/expiry/payload hash; acknowledgements contain log number/hash/time or preflight nonce/desktop-evidence hash. None includes P/mean/worst/P32/H row values. `last_window` is an identifier, not a numerical result. The new payload is referenced only by its hash. I found no code path copying that file or its per-window scalars to the desktop.

## Training cases, process control, atomicity and long outages

| T7 case | Actual behavior | Assessment |
|---|---|---|
| End record present, original PID gone | finished=true; records available epoch durations, accepts >1800; missing epoch start marked unavailable | Ordered behavior. The timing file must still exist and parse. |
| End record absent, PID gone (crash) | finished=false; may pass while durations are <=1800; latest epoch grows to current monotonic time; >1800 raises training pause; empty rows raises ordinary failure | Correctly does not claim successful completion, but “waiting for training to finish” misclassifies a crashed process. Report an unproven/crashed training state for review instead of promising that waiting will resolve it. Do not waive the two-part finish condition automatically. |
| End record present, PID present | finished=false; normal duration/start checks continue | Correct for the same genuinely live process; wrong for reuse/zombie, finding 5. |
| Tail has no complete row | If finished, returns empty durations (latest defaults to 0); otherwise raises “duration cannot be established” | Safe to retain the running guard when timing is unknown. For finished training, absence must remain explicit evidence, not a claim that epochs were measured. Malformed JSON/missing log still fails even if the end record exists. |

All explicit signal-related calls in the four changed files were checked. `controller:183` terminates only its own `Popen` child in the retained legacy `stream_command`; production `main` supplies the short-connection runner instead. `subprocess.run(timeout=60)` may kill only its local SSH child. `preflight:622` terminates only the `multiprocessing.Process` that this rehearsal created, then joins it. `truth:116` uses signal zero, with the identity problem in finding 6. There are no other kill/killpg/terminate/signal calls in these four files and no call targeting training or MPS. Normal detach has no remote stdin read: protocol input is base64 in argv, the detached job has `/dev/null`, and short SSH has local `DEVNULL`.

`atomic_bytes` writes a unique same-directory temporary, flushes and fsyncs it. Mutable records use `os.replace`; immutable records use **hard-link publication**, not rename, to prevent overwriting an existing receipt/ack. Identical retry bytes are accepted; differing bytes raise. It fsyncs the containing directory, then removes its temporary link. This is a safe difference on a filesystem supporting those operations. A crash can leave a temporary, but a published destination is complete. Newly created ancestor-directory durability and actual 241 filesystem semantics were not exercised here. Draft/opened/interrupted files use the older exclusive-create writer, not this atomic helper; it fsyncs the file but can leave partial JSON on process death during writing.

The heartbeat has one writer after the initial synchronous beat; unique temporaries and atomic replacement avoid torn reads. It reads `phase` while the main thread changes it, so phase may be stale but does not control role ordering. A heartbeat failure records `session.error`; exchanges and session exit detect it. It is not checked continuously during a long role/preflight step. Flock is attached to an open file descriptor, not the mere presence of `run.lock`; death releases the lock when the holder is gone. A stale empty lock file alone is harmless. Launch/history/group/prepared guards can still reject after lock release, as findings 6–7 describe.

Windows `exclusive_writer` serializes cooperating log writers using `CreateFileW` access/share rules; it rereads the current file under that handle before allocating a number. Complete identical replay reconstructs the original number, local timestamp and before/after hashes, including after later entries. Conflicting content or a remote ack without a matching entry stops. A crash **after L's fsync but before K** is safe: attach recovers the original entry and supplies the missing ack. A crash **during L** is finding 3. Concurrent preflight controllers can propose different desktop-evidence acknowledgements; immutable K accepts one and rejects the other, rather than silently replacing it.

If the desktop stays offline beyond the original receipt deadline, the remote writes a stop report and failed terminal, retains A/P/J, and opens no next role. On the next **attach**, after local/environment checks succeed, `acknowledge_snapshot` runs before terminal handling: the completed access is logged/verified and acknowledged, then the controller returns the failure and fetches reports. On the next **continue**, no such ordering guarantee exists: it attempts launch first; `RunSession` rejects the failed terminal, and controller startup handling can exit before acknowledging anything. Finding 1 applies. A still-live process also makes continue refuse before reconciliation.

The current implementation cannot resume a timeout-failed run merely because a reviewer approves it: terminal status `failed` is disallowed. A hard-dead run with no terminal can also immediately hit its original expired J when continued. Recovery must first account for the access using attach/reconciliation; any later truth continuation requires the T5 review and an explicit, narrowly defined treatment of acknowledgement-timeout state that preserves the original deadline/stop evidence. It must not delete the terminal, change frozen code ad hoc, reopen the role, or treat all genuine failures as resumable.

Every production short SSH uses `-T`, BatchMode, strict host-key checking, public-key preference, ConnectTimeout=30, ServerAliveInterval=30 and CountMax=6; the outer process timeout is 60 seconds. The first is `nvidia-smi`. Launch writes request/run metadata and starts the detached job once; an uncertain SSH result is followed by polling, never blind launch replay. Poll reads only the transport metadata listed above; ack atomically writes one validated response; fetch reads only the report allowlist and verifies sha256sum against downloaded bytes. RPC operations also authenticate the frozen package/configuration/dependencies on each invocation. Every connection stores stdout/stderr/exit evidence; timeout/255 additionally records failure and retries without a limit, except launch is deliberately not resubmitted. A lost ack response is retried with identical bytes. No published partial acknowledgement results from a connection dying halfway through publication.

## Dispatch tests and inherited assertions

This table assesses the test source and supplied assertion records, not a rerun. The synthetic SSH process and Linux journal-handle substitution do not by themselves invalidate transport tests. Substitution of the particular behavior being asserted does.

| Test | Source route and assessment |
|---:|---|
| 1 | `INHERITED_1270.json` maps IDs 1–1270 once each to 1,270 distinct current IDs. I checked both ACCEPTANCE files, names/cases and every stored changed expected value. All current rows record passed. Assertion-source comparison independently confirms the changes described below. This proves mapping/evidence consistency, not fresh execution. |
| 2 | `tests/lifecycle04.py:132–153` kills a real local controller, leaves detached process alive, releases a long-step gate, and attaches through real controller/RPC/journal/child-role functions. The delay is injected before A1's worker (`fixture_entry.py:26–36`), not inside numerical computation; it still exercises process independence and subsequent complete role execution. |
| 3 | `lifecycle04:156–169`; stub SSH returns 255 while file journal waits, A2 marker remains absent, controller retries then completes. Real reconnect/exchange code; it does not simulate a connection severed halfway through a remote write. |
| 4 | `lifecycle04:172–179`; `controller_fixture_entry.py:23–29` exits immediately before local proof writing, after real remote ack. Actual log/ack reconciliation executes on attach. “Before recording” means local confirmation proof, not the authoritative log: L is deliberately before K. |
| 5 | `lifecycle04:248–267`, `transport04.py:60–75`, `m5_windows.py:65–70`: real append/conflict logic, unchanged log bytes and no wrong ack. Native Windows handle tested separately. |
| 6 | `lifecycle04:235–245` lets a real FileJournal deadline expire after one synthetic access and checks stop/no A2. `transport04:118–130` also tests the exception/session path; its Python list called `opened` alone is not evidence of an actual open. Reduced fixture deadline is appropriate for timeout control flow, not evidence of a 24-hour soak. |
| 7 | `lifecycle04:182–194`; parent `os._exit` immediately before A2, after A1's full receipt/ack/checkpoint. Real continuation, payload recovery and later roles execute. Does not exercise A-before-J, startup, cross-publication or torn-write gaps. |
| 8 | `lifecycle04:197–206`; synthetic worker opens then exits via `InterruptedOpenRoles`, while parent remains to construct an interrupted receipt. Real incomplete-open refusal executes, but no test of simultaneous parent loss or constructor-before-marker loss. It does not prove comprehensive interrupted-access logging. |
| 9 | `lifecycle04:209–218`; `fixture_entry.py:53–66` exits before h, and on continue replaces a–g calls with failure probes. The probes prove skipping; h itself calls the original rehearsal. Covers exactly the requested before-h boundary, not interrupted e. |
| 10 | `lifecycle04:136–144` repeats live launch (directory guard); `transport04:77–89` exercises actual flock rejection with a second open descriptor. Neither simulates a stale startup transaction or reused process group. |
| 11 | `transport04:133–152` executes real duration logic at 1900, 1800 and 1800.01, with end-record combinations. It replaces `training_process_present` and time; thus it covers numerical/finish branching, **not process identity**. `paused_training` injects TrainingEpochPause instead of the actual monitor; it proves orchestration only. Finding 5 remains untested. |
| 12 | `lifecycle04:270–288` uses 2915/2455 synthetic inputs, kills/reattaches the controller during original rehearsal, and checks one launch/PID and a–j. MemoryRoles wraps the original search/scoring paths, rather than substituting a completed report. The aggregate records generation 1, A1 2455 gets, B1 2915 gets, C1 stopped with zero opens/gets, and CL168 allowed stopped. This covers full-scale preflight transport, not 15 full-scale production truth accesses. |

Full-scale C1/CL168 stops are inherited: `rehearsal`, `rehearsal_worker`, `rehearsal_roles` and numerical role modules are byte-identical. `preflight:637–646` accepts only the named synthetic pre-write guard stops and sets a full-duration estimate to null unless all four measured roles completed. `rehearsal_worker:563–565` checks CL168 support/T1 before writing. These are not new transport exceptions and not completed C/CL168 calculations.

The old ACCEPTANCE SHA is `aecb71ddc8a7f5fd9169313f24b742690397f6b692d3d5bab355f62a9144eb44`, independently matched. Of 1,270 mapped expected values, 1,225 are textually unchanged and 45 differ. Actual behavioral changes are within supplement class 1 (SSH255, file acknowledgement/wire format/transport evidence) or class 2 (replacing whole-truth-file equality with function scope). Receipt authority/version metadata also follows T8. No changed analysis, count, budget, one-open, capacity or active-training numerical oracle was found.

It would be inaccurate to say every one of the 45 literal differences is a changed behavioral expectation in those two classes. The remaining distinctions are:

- IDs 613,623,629,635,641,647,653,659,671,677,683,689,695,701: 14 reordered dictionary representations; decoded key/hash dictionaries are equal.
- ID 665: the unchanged `next(rglob(...))` corruption fixture selects a different synthetic file. The assertion still compares all files before/after validation. I checked the mapping and source, not either prediction shard; the supplied corruption metadata is not a new numerical oracle.
- IDs 711,718,766,869,973,1078,1082: dynamically regenerated report/journal hashes under the same equality assertion. IDs 721 through 763 in steps of 3 likewise retain the numbered-entry/hash-chain invariant while bytes change under T8.
- ID 1099: a different temporary fixture path in the same schema-error assertion. ID 1264: the expressly ordered archive-name substitution (the inherited test compares against amendment02), not a numerical expectation change.
- IDs 866,970,1075 change only `freeze_path` and the two appended `authorities`; every other decoded receipt field is equal. These are receipt/T8 metadata changes.

There is also a source-expression change that the unchanged expected value “3” alone hides: `tests/revision03.py:96` checks `len(added[:3])` instead of `len(added)`. In isolation this weakens the old total-count check. In combination with `function_scope04.py:78–84`, which independently requires identical amendment03 configuration plus exactly two new authorities, the intended total remains enforced. Record this T8 adaptation explicitly. No unapproved changed numerical expectation was identified; the missing tests are the fault windows in findings 1–9, not a reason to relabel those gaps as passed.

## Written release requirements before freeze

The release procedure must name the external generator/reviewer, its exact source/hash and commands, the approved post-fix source snapshot, and all outputs. It must specify a complete manifest of the final deployed members (including all imported modules and configuration, excluding deleted helpers and generated/self-referential artifacts); exact tar member names and exclusions; generation order **approved sources → manifest → tar → signed freeze containing manifest/tar hashes → v3 binding referencing that freeze**; and explicit failure on an unreviewed source change. Preserve the old package and records.

Independently compare the generated manifest and every archive member against that approved snapshot; extract only into a new task-owned verification directory in the later authorized release task and verify paths, member set, bytes and hashes. Check both local and remote installed trees against it. The manifest must no longer refer to removed release scripts or old production hashes. Review v3 against v2 field by field, preserving all non-version/source-binding values and rechecking each permitted bound SHA without reading truth. The two T8 authority copies must have the pinned hashes on both ends. Record the external builder's identity and these checks in the new freeze/report; “can be generated outside the package” is not a reproducible release procedure. Deployment still waits for the amendment03 retry to finish and begins with `nvidia-smi`; truth requires a separate dispatch.

## Checks possible before truth on the real server

None were performed in this review. After the relevant authorization, all findings can be exercised without research truth:

- Verify final package/authority/binding identities, interpreter, filesystem/mount permissions, 1 TB/80 GB conditions and native SSH options. Check hard-link publication, replacement and directory fsync on the actual run and DATA filesystems using only task-created files.
- Use an isolated synthetic run and disposable desktop journal to exercise every table boundary, including parent-plus-worker loss, pre-marker constructor death, A-before-J, short SSH loss during ack publication, torn Windows log writes, cross promotion, e's probe and launch-history gaps. Inject only into task-created processes/files; retain original evidence.
- Test real detached survival across closing an SSH connection, duplicate-start exclusion, heartbeat replacement during main-thread writes, dead-holder lock release and live task-child refusal. Verify read-only PID/group identity handling; never kill or stop training, MPS or another user's process.
- Read only the named timing/end metadata and process identity needed for T7; verify completed, crashed, reused-PID, zombie and empty-tail cases with synthetic metadata where real circumstances cannot safely be induced. Preserve the exact live-training boundary.
- Exercise an expired synthetic receipt with both attach and continue, with and without a failed terminal, proving logging occurs before any restart/refusal. Check immutable conflict handling and concurrent desktop controllers.
- Run the authorized a–j preflight/full-scale synthetic rehearsal with the real short SSH transport. This later preflight may read its explicitly authorized nontruth inputs; it must retain the development-truth sentinel, no forwards and unchanged formal access-log SHA. Confirm C/CL168 stopped statuses are reported honestly and inventory every downloaded file/field.

## Not checked

I did not run/import the package, execute tests, connect to any server, dispatch work, contact anyone, use a workflow skill, or delegate. I did not open truth/H5 files, ledgers, prediction shards, scored/per-window/per-action result files, or restricted results directories, and did not read/list/search for evaluation labels. Named training paths were inspected only as source/configuration strings. Archive contents, raw execution traces and underlying synthetic result tables were not opened. Thus I do not certify runtime filesystem/network behavior, actual 241 process identities, training completion, or the claimed executions beyond consistency of supplied aggregate records and their test source. Some supplied coverage lines remain unobserved; no fault-path execution is inferred from aggregate pass counts. Only this review file was written.

Freeze must wait: 9 MUST
