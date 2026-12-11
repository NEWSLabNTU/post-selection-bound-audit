# CL286 amendment 04 revision 02 — resolution check

Reviewed 2026-11-20, Asia/Taipei. Static review only. This does not authorize release, deployment or truth access. Python references below are under `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\`; other relative references are under `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\`.

The dispatch SHA-256 is `a40207ec6c9e63ecc09d5482031d24a7e8cde9b81feceb9f8c110a3ed7f0648e`. All listed input and report-evidence hashes match. I additionally verified all 54 retained baseline members and all 16 candidate deployment-source members. The independently reconstructed source diff is byte-identical to `SOURCE.diff`, SHA-256 `ae8ceeb8cc94cbe5e27b64b159db32ed696e8e791ae70bc41c76cf2312a5241f`. I did not run/import the package or tests.

## Findings 12–17

| Finding | Resolution | Evidence and qualification |
|---|---|---|
| 12. Pending records outside the permitted task directory | **Partly resolved.** The requested task-local location is implemented; the production execution-root contract is missing. | `cl286_controller.py:85–93,116,125–130,166`: append and recovery use the same canonical-log key beneath the controller's resolved task root. No pending sibling is created beside the formal log. However, the release procedure does not specify the controller path for preflight, truth or restart. Since that path selects both the task root and pending namespace, finding 19 must be resolved in writing. |
| 13. Preflight repairs the formal log | **Resolved**, subject to finding 19's location contract. | `controller:331–369,537–553,463–475`: preflight captures raw initial bytes, uses read-only pending inspection, and checks the same starting SHA in its finally path. Only the truth branch requests recovery or calls `append_receipt`. The real-entry torn-UTF-8 test checks unchanged log/pending bytes and the required instruction. |
| 14. Unrelated unreadable process blocks recovery | **Resolved as directed.** | `cl286_truth.py:122–203,277–296`: basic UID/stat precede optional metadata, group candidates are filtered by session/birth, startup candidates by UID, no requests means no enumeration, and unresolved candidates/enumeration failures produce explicit errors. Unprovable ownership still stops; it is not reported as either alive or gone. See the distinctions below. |
| 15. Structured signing time absent | **Resolved.** | `tests/release_revision01.py:31–44,66–77` writes current timezone-aware `signed_at` and separate `source_approved_at`; `tests/verify_release_revision01.py:14–23,34–52` checks the pinned approval, exact identity/prose and release-input record. Production `freeze_time` and `receipt_text` are byte-identical to the baseline. The disposable test uses the real builder, verifier and consumers. |
| 16. Generic TimeoutError classified as acknowledgement expiration | **Resolved.** | `truth:363–364,428,481`; `cl286_preflight.py:387,494`: only `FileJournal.exchange` raises the dedicated `AcknowledgementTimeout`; terminal and preflight-i classification recognize that type. Ordinary I/O `TimeoutError` is failed and is not continuable. |
| 17. Missing fault-path tests | **Resolved for the requested paths.** | `tests/revision02.py:177–255`, `fault_io_revision02.py:10–65`, `windows_concurrent_revision02.py:18–59`: completed-but-unlogged payload corruption, interrupted marker write, concurrent torn-tail repair, and original staging/copy/promotion operations are exercised without replacing their recovery implementations. The process and release tests likewise use real production functions with synthetic inputs/read faults. The deployment-root changeover scenario in new finding 19 is not among these tests. |

## Pending location, canonical identity and test residue

For the currently located controller, the intended production paths follow directly from `controller:87,501,524`:

| Item | Absolute path |
|---|---|
| Controller | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py` |
| Resolved task root | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution` |
| Formal log | `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` |
| Pending directory for that log | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\bab5f9d644f49b8a` |

Using that same resolved controller/task root for preflight, truth, attach and continue keeps recovery records visible after a desktop restart. The current working directory and controller-session timestamp do not affect the pending location. A restart by itself does not change the key or root.

**The release procedure does not actually bind those four modes to that path.** Its lines 40–41 name builder/verifier commands and the new `amendment04_release_reviewed_01` and `amendment04_release_verify_01` directories. Lines 44 and 50 discuss installed-tree verification. There is no production controller invocation or installation/promotion step identifying which copy will run preflight, truth, or reconnect. Those verification commands cannot be treated as runtime commands.

This distinction matters:

- A package copy in another immediate child directory of the same task root still has the same `parent.parent`; it does **not** split pending records merely because its package-directory name differs.
- A controller launched from `...\cl286_noise_controls_execution\amendment04_release_verify_01\amendment04\cl286_controller.py` instead derives the task root `...\amendment04_release_verify_01`. It would look for pending records there and derive a log at `...\cl286_noise_controls_execution\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`, rather than the real formal log. The documented extraction alone also does not place the separately generated freeze at that controller's expected parent. It is therefore not a ready production layout.
- Different task-root copies can select different pending stores. If both are arranged to reach the same physical formal log, a pending transaction from one is invisible to the other. A sibling task-root copy under `task-5` would derive the same formal-log path but a different pending store; that copy is outside the specified CL286 write domain and must not be authorized as an alternative launcher. A symlink/junction arrangement must be evaluated by its resolved targets, not its displayed name.

Thus a split store is possible in the implementation, but I did not observe one for the real log. Nor does a differently rooted copy automatically keep the log path fixed: often it fails on the wrong/missing log first. The release instructions must remove this ambiguity before any access creates a transaction.

I checked the canonical-key expression as independent standard-library/path-metadata analysis, without importing the controller or reading formal-log contents. The given path, lowercase drive letter, forward slashes, a `..` form, and the native short path returned by Windows (`D:\Codex\20F990~1\task-5\CL149_~1\DEV_TR~1.MD`) all resolve to the same normalized string and key `bab5f9d644f49b8a` on this machine. `Path.resolve()` resolves existing symlink/junction targets and `normcase` folds Windows case/separators; aliases resolving to the same final path therefore share the key. I did not create or retarget a junction to test it. Moving the actual log, changing a junction target, switching to a different resolved volume/path, or using another task root is not the same identity and is not covered by case/short-name normalization. The key names a resolved path, not an immutable filesystem file ID.

For the test residue, directory metadata confirms **4,377 subdirectories and 4,394 files**, and no directory for the real log's key. Their summed logical file length is 11,900,547 bytes; the brief's approximate 18 MB may reflect allocation rather than logical length. No pending file contents or formal-log contents were opened for this check.

These test keys do not affect the selected production recovery or preflight scan: both use only `pending_directory(log).glob('*.json')`, not all keys. They also do not enter the build or tar: `release_revision01.deployed_sources:17–24` scans `amendment04` and `amendment04_authority`, while `access_log_pending` is their sibling. The candidate has 16 source members; the generated manifest makes 17 tar members. The verifier's tree-member enumeration is likewise restricted to those two package subtrees (`verify_release_revision01:66–70`). Root-level test residue is not a deployment member.

Before freeze, record this residue's test provenance and inventory in the release evidence, confirm the selected real-log key is absent or contains only legitimate retained transactions, and keep these directories out of deployment. Retention in place is safe for the current code. If a later authorized housekeeping task archives test keys, it should move only positively identified test evidence and preserve any production pending state; a blanket purge is inappropriate. Future tests should consistently use their disposable task root, as the new dedicated path/concurrency tests do. I made no cleanup changes.

**The release verifier should not require that `access_log_pending` contain only the real log's key.** Other disposable-log keys are intentionally namespaced and excluded from the release member set; their mere presence is not a runtime fault. Verify the package member set, fixed production root and selected real-log transaction state instead. Requiring an otherwise empty state directory would neither fix split stores nor prove correct recovery.

## Uncertain access and the budget ruling

The lead's rule is **one uncertain-access entry consumes one of the 15 authorized accesses**, even though the physical open count remains unknown. Those are different quantities; setting `opens=1` solely to express budget use would make an unsupported physical-count claim.

Revision02 does not change this receipt/report code. `truth:715–742` retains `opens=null`, `gets=null`, `closes=null`, `access_uncertain=true` and `可能已打开，次数不明` for an incomplete marker. `truth:916–929` appends that one receipt, journals it despite the null open count, then stops. `continuation_eligible:307–328` refuses the incomplete role; it is not rerun or replaced with another access. The key/role sequence admits no extra sixteenth role.

There is **no successful final 15-access report** after such an interruption. If the parent survives, `STOP_REPORT_CL286.md` contains one row for the uncertain role with `opens:null` and its unknown-read-state text (`truth:985–987`); it does not contain an explicit numeric `budget_used` total. If the parent died, metadata reconciliation retains the interrupted/J receipt, while the controller stop report may remain generic and contain no count. The success report's `accesses` list at `truth:982` is reached only after all roles succeed; `controller:303` requires 15 completed entries before publishing success.

Accordingly, the current output does not automatically display the lead's budget debit as a total. For an uncertain A1, the correct stop summary is **budget used: 1 of 15; physical opens: unknown**. More generally it is the prior budget-consuming accesses plus one for that entry. Null is not zero and does not leave that slot available for retry. The code's refusal to continue is consistent with this ruling and prevents spending the slot again. The release procedure is silent on this accounting distinction; it does not contradict the ruling. Add the distinction to the later execution/stop-report instructions without changing the protected open counter (note 20).

## New findings

19. **MUST — Pin the production controller/task root and its persistent pending store in the release procedure.** `cl286_controller.py:85–93,501,513–524`; `RELEASE_PROCEDURE_AMENDMENT_04.md:40–44,50–56`.

    Evidence: pending state and the formal-log path are derived from the resolved controller location. The procedure gives fresh build/extraction/tree-verification locations, but no canonical runtime controller path for preflight, truth and post-restart attach/continue. Running the verification copy as the installed controller derives the wrong log/task root. Multiple roots reaching the same formal log would instead split recovery state. With the correct T record invisible after a torn append, `recover_pending_append` sees no transaction; a partial UTF-8 tail fails decoding, a partial keyed entry fails exact matching, or a valid prefix ending before the key may be treated as an ordinary log tail and followed by a new entry. The original exact number/time/bytes can no longer be recovered by that session. This reintroduces the prior torn-write block or damaged/extra log section. There is no production transaction yet, so this is a release-contract defect, not a claim of an observed lost access.

    Smallest fix: state one absolute, resolved production controller path and task root—consistent with the authorized CL286 directory—and use it for all four modes and every desktop restart. Specify how the reviewed package, manifest, freeze and bindings are installed there after verification, while preserving `access_log_pending` outside package replacement. Explicitly prohibit running the verification/test copy against the formal log. Record the canonical log key and persistent pending root in the release checklist. No production code change is needed if one fixed root is guaranteed. If relocatable runtime copies are required, obtain an explicit design/scope decision for a stable independently bound state root rather than deriving it from each copy.

    Check beforehand in a later authorized disposable fixture: write a pending transaction and tear the log, perform the exact documented package installation/restart sequence, then use the documented reconnect command. Require the same pending directory, repaired suffix, original number/time, one authoritative entry and no additional role open. This review did not execute that test.

20. **NOTE — State budget use separately from physical-open evidence in stopped-run instructions.** `cl286_truth.py:735–740,916–929,982–987`; `RELEASE_PROCEDURE_AMENDMENT_04.md:35–56`.

    The program retains a null physical count and stops correctly; it does not render a separate budget total for an uncertain access. The later execution/stop report should explicitly debit one slot for each such entry, retain unknown physical counts, and forbid reclaiming the slot or replacing that role. This implements the lead's reporting convention without changing the one-open counter or numerical code.

21. **NOTE — Record the inherited tests' pending-directory residue as test evidence.** `cl286_controller.py:87–90`; `tests/revision01.py:23–49`; `tests/revision02.py:35–52`; `REPORT_CL286_AMENDMENT_04_REVISION_02.md` (test constraints and “不符之处”).

    Some inherited tests import the controller at its real location, so their disposable logs select separate keys in the actual task-level pending directory. The new dedicated path test patches only the task-location input and proves containment, but it does not isolate every inherited test. The residue remains within the permitted CL286 write domain and does not touch the real-log key or archive membership; it is not an additional freeze blocker. Record it and isolate future fixture state. Do not delete unknown or production transactions merely to make the directory look clean.

## Read-only preflight trace

`main:530` selects preflight mode for preflight reconnect IDs. After source checks and evidence-directory creation, it enters `preflight_log_guard` at 537. The guard reads the log as bytes, computes its original SHA before desktop checks, tolerates a partial UTF-8 tail while recording `last=null`, and writes only `access_start.json` inside the controller evidence directory. Desktop capacity/power checks do not alter the log or pending state.

The first inspection at `main:543` receives those original bytes and leaves `recover=False`. It reads JSON pending records for the selected canonical key; a prefix/hash/length/entry mismatch or incomplete entry raises exactly `有未完成的日志追加，须先做真值阶段的对账`. Completed historical pending records are accepted if their entry bytes already exist in the log. Malformed pending metadata also stops by exception; it is not repaired.

During preflight acknowledgement, `acknowledge_snapshot:463–471` again calls the read-only inspection, compares the original SHA and writes only preflight acknowledgement evidence and the remote preflight ack. Its truth-only `append_receipt` branch at 472–476 is not reachable with a valid preflight identity; wrong-mode/wrong-role receipts are rejected first.

On success or failure, `preflight_log_guard:362–369` rereads the raw log, writes `access_end.json` inside evidence, and compares it to the pre-action SHA. If the first pending check succeeded, it also repeats read-only pending inspection. If that first check failed, `pending_checked` remains false; the original pending error is preserved and finally still compares the raw bytes. If desktop checks fail even earlier, the same raw starting/final SHA evidence is retained. The only `recover=True` call in main is the non-preflight branch at 551–553.

No inspected preflight path appends, truncates or rewrites the formal log or any pending record. The guard itself reads the formal log; pending inspection is performed by `inspect_journal`, not by the initial raw-byte capture. It can miss records located under a different resolved task root/key, which is finding 19, or records created after its final inspection; the latter is a concurrent later transaction, not a preflight write. It does not recursively search other keys or historical sibling `.pending` directories. There are no production records in those old locations according to the supplied brief, and this review did not migrate or create any.

## Process ownership and timeout trace

| Function | Current behavior | Remaining limits and ownership interpretation |
|---|---|---|
| `process_identity:122–140` | Reads UID, stat, boot/start/session/state before optional cmdline. Permission failure retains the collected fields and returns `state=unknown`; disappearance returns None. | The scanner calls with `include_command=False`, so an unrelated denied cmdline cannot erase its basic identity. Unknown basic identity still requires a conservative decision by the caller. |
| `process_metadata:150–156` | Reads only the requested candidate's cmdline/environ; disappearance returns None; permission failure names PID and field in an explicit error. | A genuine candidate is not silently classified gone on permission denial. Other I/O errors also fail rather than yield a liveness boolean. |
| `process_paths:143–147` | Materializes numeric `/proc` paths; enumeration OSError becomes an explicit ownership-unresolved error. | No fabricated empty list or alive=True result on enumeration failure. |
| `same_process:161–166` | Reads recorded PID's basic identity, rejects unknown explicitly, otherwise compares PID/start ticks/boot and excludes zombie. | A readable reused PID is not ours. An unreadable recorded PID remains unresolved, even if it might actually be a replacement; this is a refusal, not a claim that it is ours. |
| `group_present:171–203` | Different boot or a proven reused leader returns false. For members, different session or earlier birth is skipped before optional reads. Matching session/birth candidates require the retained owner token when present. | Known-unrelated members' denied cmdline/environ cannot block. An unreadable basic stat without enough session/birth information cannot be proven unrelated and produces a named refusal. This follows the dispatched criteria; it is not guaranteed progress under arbitrary `/proc` restrictions. |
| `starter_present:277–296` | Empty request set returns false without enumerating `/proc`. Otherwise it skips foreign UID before cmdline, then matches request nonce and freeze/binding arguments. | An unreadable same-UID plausible starter is unresolved. A same-UID unrelated command cannot be proven unrelated without reading it; the required conservative refusal remains. Unknown UID/basic identity also fails explicitly. |

With readable identity evidence, an unrelated process is no longer treated as ours solely because its optional metadata is denied. A live matching task child with inherited token remains present. Permission/enumeration errors do not turn a plausible task owner into “gone.” Vanished processes, a different boot, proven reused birth, or a missing/different owner token can yield gone; the unchanged in-scope worker inherits the token and session, and no new worker path clears them or detaches to another session. These are identity checks over sequential `/proc` observations, not a transactional kernel process snapshot; I did not test the real host's permissions or all process-exit races.

If ownership is genuinely unresolved, reconciliation still stops before publishing orphan receipts (`truth:339`). Such an access can remain unlogged pending resolution of ownership, but no restart or extra open is authorized. The previous false block from a *proven unrelated* denied process is removed. No `kill` or `killpg` call was introduced; explicit terminations remain limited to the task's own local/synthetic child as in revision01.

Only `FileJournal.exchange:481` contains a production `raise AcknowledgementTimeout`. It is raised when the retained acknowledgement deadline expires, after checking for an already committed ack. `RunSession.__exit__:428` and preflight i at `preflight:494` recognize this type, not arbitrary `TimeoutError`. The tests inject an ordinary I/O timeout in the original journal write, and a real expired wait, through both session and preflight-i paths. The former yields failed/失败 and fails continuation eligibility; the latter yields ack_timeout/应答超时. Original deadlines and existing stop-record preservation are unchanged.

T7's two functions are byte-identical to revision01. The supplied revision dispatch reports training ended and PID 588710 absent; I did not independently verify that remote state. Per that dispatch, no further T7 code change is required here; later preflight must record the then-current end record and process state.

## Scope and protected bytes

I independently parsed and hashed every function, including nested functions and decorators, from the retained revision02 baseline and current source. Every supplied function hash agrees. There are exactly **12 changed and four new functions**, no deleted functions, plus the new methodless exception class `AcknowledgementTimeout`.

| File | Baseline → current function count | Changed | New |
|---|---:|---|---|
| controller | 22 → 24 | `append_receipt`, `durable_local_record`, `recover_pending_append`, `inspect_journal`, `main` | `pending_directory`, `preflight_log_guard` |
| truth | 49 → 51 | `process_identity`, `same_process`, `group_present`, `starter_present`, `RunSession.__exit__`, `FileJournal.exchange` | `process_paths`, `process_metadata` |
| preflight | 32 → 32 | `run_preflight` | None |
| runtime | 18 → 18 | None | None |

All these changes implement dispatched items 12–16. `reconcile_accesses`, `run_role`, `run_truth_stage` including its nested `run`, `interrupted_receipt`, `freeze_time`, `receipt_text`, numerical functions and the one-open counter are unchanged. The source diff has changes only in the three production Python files and tests/release tools, with no source deletion. No numerical or access-budget scope expansion was found.

The following are SHA-256 hashes of complete `{qualified_function_name: source_SHA256}` inventories, serialized with sorted keys and compact JSON separators:

| File | Baseline inventory | Revision02 inventory |
|---|---|---|
| controller | `da52167582a4949ba913e23b0e7060820f64933eb906f26388e52ef419c33fab` | `c101780a9705bc157f210af47c975466881b70200475d4df41a78b0f231c67f0` |
| truth | `08cfe8c73555bb788b480e363329453ff03c481f24acef3f0d967d3483998e5b` | `480185de8f499d58e99c5c6b832bab75492c34b49a08fc3e9ec8b4d9f7792bff` |
| preflight | `f1623cb09582ff3ad9725481487a6ef27526ac77d75849a201e8a4a6db3b02b3` | `c12a6d4d4315e801c9cbfeeefe56269df69303eba7884f6a28931b0186cb1330` |
| runtime | `c30701ef53b960d0f2844b886437c1bfbfc4a3599a4964f789211b468c6cbeb2` | `c30701ef53b960d0f2844b886437c1bfbfc4a3599a4964f789211b468c6cbeb2` |

The numerical/access/close block remains `4dd473d788be3dd926e1313f476ad88e19483631c472e8d2ebd2f88801e165b4`; the authenticated reporting block remains `50f7c82565ee0112902c15ad1d33c273a9a9daa6a7ab7603947e875c1ae3047f`. Both were independently extracted and hashed in both trees. The complete runtime, configuration, analysis, roles, constructed module, vendor files, internal authority files and inherited manifest are byte-identical to the baseline. The manifest remains intentionally stale until the later authorized release.

## Fault tests and inherited expectations

These are source/evidence conclusions, not a rerun of the suite. The new aggregate records 4,825 passing assertions, including 4,495 inherited assertions and 330 additions, with no exceptions. I verified the report-listed evidence hashes without opening underlying research or per-window outputs.

| Missing path from revision01 | Current real-function coverage |
|---|---|
| Completed continuation payload corrupted before direct continue and before logging | `tests/revision02.py:207–232` kills the controller before A1 completion, lets the real worker complete, corrupts its DATA payload, verifies no formal append/remote ack yet, waits for the actual deadline, then directly continues. It requires exactly one new A1 log entry and ack before payload refusal, unchanged actual receipt, one A1 open and no A2. The earlier already-logged corruption case at 177–187 is retained separately. |
| Partial open-marker write | `fault_io_revision02:23–49` wraps the original opened-file writer, performs a partial real write/flush/fsync, then exits. `revision02:190–204` requires nonempty invalid JSON, unchanged partial bytes, one uncertainty entry, no reopen or next role. Access, counter and recovery functions remain original. |
| Torn-tail recovery combined with concurrent writers | `windows_concurrent_revision02:18–59` tears an actual `append_receipt` write after its real pending publication and under its native writer lock. Eight native processes then recover/append A1/A2; each role has one entry and one consistent acknowledgement/number, and the original pending bytes remain. This now combines the two conditions that were previously tested separately. |
| Original staging/copy/promotion faults | `fault_io_revision02:29–65` delegates actual stream writes, `os.sendfile`, and the forward `os.rename`, then exits. `revision02:235–255` checks retained partial bytes, B/C actual/product hashes, successful continuation and attempt/adoption counts. These tests do not substitute a fabricated partial staging directory or reverse a completed promotion for the new coverage. The original approximate cases remain in the inherited suite. |
| Unrelated denied process versus plausible denied owner through launch/reconcile | `revision02:82–123` uses the real transport operation, reconciliation and desktop acknowledgement, with `ProcReads` replacing only `/proc` reads/stat/enumeration. It checks exactly one orphan entry, no restricted reads for filtered members, named PID errors for plausible owners, explicit enumeration failure, empty-request behavior and no signal calls. `first_launch:126–132` and `fixture_entry:168–175` exercise the real CLI launcher and subsequent synthetic run with empty requests. |
| Preflight with a pending transaction and incomplete UTF-8 | `revision02:55–68` calls the real controller preflight entry, checks both raw SHAs, unchanged log/pending bytes, exact reconciliation instruction and no SSH/synthetic access. |
| Release-time compatibility | `release_check_revision02:21–72` copies the exact two release scripts into disposable metadata, runs builder/verifier and fresh extraction/tree verification, invokes original production `freeze_time` and `receipt_text`, checks the time lies within the observed build interval, and rejects nine provenance alterations plus wrong pinned approval SHA. This is not a production freeze. |
| Dedicated timeout classification | `revision02:135–174` calls real session/FileJournal and real preflight a–i orchestration; only the I/O operation is wrapped to raise the unrelated timeout. Classification and failed-run ineligibility are checked. |

Test SSH and truth inputs are synthetic, as required. Replacing those external inputs does not replace the recovery functions under review. Windows lock behavior is exercised by the native concurrency test, not inferred from the Linux lock substitute. Real host permissions, storage-power-loss behavior and runtime installation/root continuity remain untested here.

I independently checked that prior IDs 1–4495 each occur once, map to 4,495 distinct current IDs, cover the complete prior ID set, and match prior/current case, name and expected fields. Every mapped current assertion is marked passed. There are **49 changed expected fields**, all with stated reasons that I accept:

| Reason | Count | Prior IDs / assessment |
|---|---:|---|
| Regenerated local path/hash/time under the same assertion | 36 | 711,718,724,725,726,728,730,733,759,819,839,851,867,1342,1343,1345,1610,1611,1621,1622,1674,1687,1700,1713,1726,1739,1740,1754,1755,1769,1770,1784,1785,1820,3689,3690. Dynamic evidence identities, not changed numerical oracles. |
| New local process PID while retaining same-process invariant | 5 | 735 (heartbeat), 767,769,774,1528 (detached/attach identity). |
| New generated preflight run ID while retaining same-ID continuation | 1 | 840. |
| Entry SHA evidence also exists on failed desktop preflight | 1 | 875: False → True, expressly required by item 13; capacity threshold unchanged. The old assertion's name “no access_start” is now misleading, but its new expectation is correct. |
| Added permitted helper-function inventories | 3 | 1477,4386,4405; independently checked against all actual functions. |
| Named basic-identity refusal instead of alive=True | 1 | 1809; item 14. |
| Explicit `/proc` metadata error instead of alive=True | 1 | 1811; item 14. |
| Same set members, different repr order | 1 | 1816; not a behavioral expectation change. |

The other 4,446 expected fields are unchanged. I also independently reconstructed the assertion-call source diff, which exactly matches `ASSERTION_SOURCE_DIFF.json`: the two permission assertions, preflight access-start expectation, and a normalized FileJournal scope assertion. The latter normalizes only the expressly authorized `raise TimeoutError` → `raise AcknowledgementTimeout` spelling before comparing the remaining function bytes. It does not waive numerical, counter or deadline changes. No unexplained changed expectation, skipped inherited ID or changed numerical/one-open/capacity oracle was found.

## Changed truth-stage table rows only

Notation is as in revision01: D=draft, O=open marker, PD=DATA payload, PM=WORK reference, A=actual receipt, J=journal receipt, T=pending desktop transaction, Lg=formal log entry, K=remote ack. Attach never launches; continue logs/acknowledges before checking eligibility/launch. A live owned worker may still advance to A/J after a parent-only death, and must not be restarted. Ordinary desktop/network loss leaves the detached task running until acknowledgement or its deadline.

| Changed interval or condition | Remote crash: attach / continue | Desktop crash: attach / continue | Network loss: attach / continue | Remaining logging/open risk |
|---|---|---|---|---|
| Startup intent/request/history/prepared gaps when a proven unrelated process denies optional metadata | Attach can now determine dead/startup state; continue follows the existing locked startup/history recovery. Empty requests skip enumeration entirely. | Surviving remote startup can advance. Attach inspects it; continue refuses while the real owner is live. After death it uses the revised filtering. | Same ownership rules; ambiguous launch response still does not authorize blind respawn. | Prior false block removed. A truly unresolved plausible owner or enumeration failure explicitly stops; no role is opened on that refusal. |
| D/O/work/PD/PM/A → J orphan publication with a proven unrelated denied process | Attach publishes/logs the retained evidence once. Continue does the same, then reuses completed A or refuses incomplete/uncertain evidence. | Remote normally advances to J and waits; if it also dies, the revised orphan check applies. Attach follows published state; continue refuses a live owner. | Detached work continues; reconnect uses the same revised checks if it later dies. | Prior false unlogged-access path removed for proven unrelated processes. Unresolved plausible ownership can still leave the orphan unlogged pending review, without reopening. |
| J → T → torn Lg → reconnect, fixed canonical task/log root | T now resides inside the task directory. Either command recovers the exact suffix and ack before any eligible continuation. | Same key/root finds T across sessions; partial UTF-8/header/key/JSON is repaired under the real log lock. | Local append recovery is unchanged by an SSH drop; K is retried after the log is complete. | No duplicate entry or second open on the verified exact-prefix path. The outside-task pending write is removed. |
| T → torn Lg → reconnect from a different resolved task root | If the new layout also reaches the same log, neither command finds old T. If it selects a different/missing log, it fails or addresses the wrong log instead. | This is the material restart/install ambiguity in finding 19. A valid UTF-8 prefix before the receipt key may be followed by a fresh entry; other partial states block parsing or exact matching. | A network drop alone does not relocate a running controller, but a newly launched reconnect copy can encounter the same ambiguity. | **Access can remain incompletely logged or acquire a damaged/extra section; authoritative exact recovery is not established.** No automatic second role open is established by this defect; correct ack/eligibility still gate progress. |
| A/J acknowledgement wait versus unrelated I/O TimeoutError | Actual deadline still gives ack_timeout and reviewed continue after logging. Unrelated I/O timeout now gives failed: attach may reconcile access evidence, continue is refused. | Remote deadline behavior is retained; a remote I/O failure is no longer relabeled as continuable expiration. | Same distinction after reconnect. | False continuation eligibility removed. Any completed/orphan access is still subject to normal reconciliation and ownership proof. |
| Uncertain-access entry after incomplete O | Attach logs one uncertainty entry; continue logs/acks then refuses reopening. | Same code outcome; surviving remote parent reports unknown opens and stops. | Same code outcome after reconnect. | **Policy accounting changed/clarified: debit one budget slot.** Physical opens stay unknown; no new slot or second open is allowed. There is no successful final report for this stopped run. |

The preflight-specific change is separate from truth writes: both inspections now preserve the original raw log bytes and never invoke suffix repair. An unfinished selected transaction stops preflight with the required instruction. The role numerical/access sequence, DATA placement, J/K deadline retention, Q/H ordering, cross-attempt adoption/archive semantics and all other revision01 table rows are unchanged.

## What was not checked

I did not execute/import the package, tests, release builder or verifier; connect to any server; run the CL286 pipeline; send a signal; freeze or deploy; contact anyone; or use a skill/sub-agent/multi-agent workflow. I did not delete, move, clean or modify any existing file. Only this resolution file was written.

I did not open truth/H5, ledgers, prediction shards, per-window/per-action/scored outputs, restricted results directories, or the formal access-log contents. I did not read/list/search for evaluation labels. I read source, specified documents and aggregate acceptance/mapping evidence, hashed the named artifacts, and inspected path/directory metadata for canonical keys and pending-residue counts. No test pending payload was needed for that metadata check. The gate record was read only in its authorized section 2.

I did not open tar contents, raw execution traces or underlying synthetic result tables. Consequently, reported executions and real-server process/permission/filesystem/training facts are not independently runtime-certified here. Symlink/junction normalization was reasoned from the resolved-path logic; no alias was created or retargeted. The later release must supply and validate the fixed runtime-root/install/reconnect contract in finding 19 before the candidate is frozen.

Freeze must wait: 1 MUST
