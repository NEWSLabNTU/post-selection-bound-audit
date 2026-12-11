# Consultation: repeated engineering stops in CL286 revision 12

This is advice only, based solely on the appendix; it authorizes nothing, and I have not seen S9's result. Tags: **F** = fact from a cited source, **I** = my inference, **P** = proposal.

## Verdict

- **Seven different first-contact failures, not one recurring defect.** Each is in the environment or in executor-built fixture, guard or checker code. None is shown to be a revision-12 candidate defect (F: S02, S05, S06, S07).
- **The candidate's remote recovery is still almost untested.** One case reached one refusal generation; no continuation generation has run natively and no case is accepted (F: S07).
- **Structural cause (I, high confidence).** The derived F4 chain (driver, guard, controller, transport, hooks, witness, predicates) was never run end to end before remote use. Under the stop rules each remote attempt finds exactly one never-executed line, then costs a full report, gate and dispatch round.
- **The rounds are eating a fixed window.** The approval expires 2026-12-02 04:42:11 Taipei (F: S25, S11). The S7 report is stamped 20:53 and the S8 dispatch 23:19, so that one turnaround used 146 of 480 minutes.
- **Route.** Stop finding harness defects remotely: run one local full-chain rehearsal, settle the window explicitly, then run one remote round with pre-declared branches.

## 1. Causal table

| Stop | Proximate cause | Class | Confidence | Competing explanation | Cannot be inferred |
|---|---|---|---|---|---|
| S2–S4 | `os.link` denied (WinError 5) in the restricted context and passing under `require_escalated` (F: S02, S03). The test asserted before printing the IPC receipt (F: S01). | Environment/permission, plus an evidence-capture gap | High for the denial; medium for "sandbox policy" | ACL or other OS restriction; S4 also changed to an observation copy | The original S2 error; which policy denied; native directory durability |
| S6 | Fixture used `1.` list entries; `last_number` requires `## 第 N 条` headings (F: S05, S31) | Fixture defect; the dispatch described the format in prose ("numbered entries", S09 step 4) | High | None credible | Nothing about the candidate |
| S7 (connection) | First SSH returned 255; VPN reconnect and permission context changed together (F: S06) | Environment | Cause unresolved | VPN versus sandbox, confounded | Which one |
| S7 (guard) | `f4_guard` resolves every opened path, including `nul` from `stdin=DEVNULL` (F: S21, S06). It fired after upload and preparation. | Executor guard defect at the guard/controller boundary; ordering turned it into a resumption problem | High | None | Whether later native steps were sound |
| S8 | Line 58 of `f4_predicates.check` indexes four ID keys on a durable record that `run_truth_stage` writes with only freeze and bindings identity (F: S14, S30 lines 1033 and 1088, S17) | Checker/producer contract mismatch; the reviewer acknowledges the miss (S19, S08) | Medium-high that the checker is wrong | The governing text may require run identity in the durable record, which would make it a candidate gap | CL849 r2/S1 are not in the packet; revision 11's record shape |
| Cross-cutting | Producer-to-consumer checks were added only for the boundary that had just failed: package in S10 item 3, mapping and authority in S11, acknowledgement in S08 | Integration and coordination | High (I) | Bad luck with independent defects; but three consecutive remote-phase stops on never-run lines argues against it | — |
| Cross-cutting | Refused drafts show only lexical flags (S26–S28). The S8 report was refused because the gate's `PROTECTED` pattern matches "truth" in `cl286_truth.py` (F: S20, S29). | Documentation tooling | High | — | Total time cost |

## 2. Required stops versus avoidable delay

| Stop | Required? | Avoidable part, and by whom |
|---|---|---|
| S2 | Yes: a deliverable test mismatch with unknown cause (S01's account; the dispatch itself is not in the packet) | Executor: printing the receipt before asserting would have removed the S3 round |
| S3→S4→S5 | Yes: permission denial is class 6 (S13 A), and each dispatch said stop after delivery | Coordinator: S3 could have carried the fallback "if an OS denial is shown, request the supported permission and continue the local suite". S12 §3 asks for exactly that. About two rounds. |
| S6 | Defensible. E.1 excludes checks before a one-shot send, the dispatch stops on any unexpected result, and doubt resolves to stopping (S13 A). | Executor: generate the baseline with `receipt_entry`. Coordinator: say whether an attended synthetic send into the task's own fresh root is a one-shot step under A.3. |
| S7 guard | Yes: guard refusal (class 6) with remote state already occupied | Executor: run the native controller's first call locally before upload. Coordinator: the 146-minute turnaround inside a running window. |
| S8 | Yes for sending. The repair changes what a pinned predicate means, which E's last line sends to class 5. | Coordinator: S9's offline items 1–2 could have been pre-authorized in S8 as "on a checker fault, stop sending and validate the repair on saved output in the same delivery" |

**Rule interaction (I).** The general autonomy rule (S32 §0 and §3, S12 §5 item 9) was effectively inoperative from S6 on. Each dispatch restated a blanket first-unexpected-result stop. E.1 excludes pre-send checks. From S7 on every check was a pre-send check or touched remote state.

I do not propose changing discipline v4. The dispatch should instead classify each phase explicitly, as S10 already did once ("no intermediate approval is required solely because…").

## 3. What earlier passes predict

**Useful evidence**
- S4 and S5 show candidate logic under local harnesses.
- S7's journal check used the real producer and parser, and its package check used the real publisher and consumers.
- S8's DEVNULL subprocess check exercised the real path.
- S8 generation 1 is the strongest item: native launch, poll, acknowledge, reconcile, fetch and a refusal before A3.
- The unchanged checker ran through "desktop and durable acknowledgement" for A1 before aborting on line 58 (I, from the S17 traceback and S14 statement order).

**Low predictive value**
- The 72 files compiled, the manifest and member hashes, the 160 step-0 checks, the 60 binding controls and the preservation counts. They confirm identities the executor itself produced.

**Smallest exercise that would have caught each defect**

| Defect | Missing exercise |
|---|---|
| S2 evidence gap | Log the receipt before the assertion |
| S6 fixture | Feed `receipt_entry` output to `last_number` |
| S7 guard | Any `subprocess.run(..., stdin=DEVNULL)` under the installed guard |
| S8 checker | Run `check()` on one witness row produced by the real `run_truth_stage` with `FileJournal`, not a hand-written row |

**Still never run against native output (F: S14, S15)**
- The data-hash line and the "scheduled refusal observed" predicate.
- All of `controls()`.
- Every continuation path and every case-specific predicate for F4b–F4e.
- The F4old denial-message match.
- The final comparison, the publication checks and F4main.

Each of these is a candidate next stop. S9's replay can cover only F4a generation 1.

## 4. After S9

**P0 — now, coordinator, read-only on the PC.** Settle three facts:
- Whether the uploaded payload enforces `expires_at_utc` remotely (`p14_common.py` and `p14_entry.py` are not in the packet).
- Where the 8-hour window came from. It is not in S10's text (I: it is a tooling default later treated as authority).
- Per-generation duration, from the S8 call timestamps.

**P1 — gate S9 narrowly.**
- Check that the checker diff is confined to the durable-record expectation.
- Check that each negative rejects at its intended predicate.
- Check the continuation entry against what S16 and S15