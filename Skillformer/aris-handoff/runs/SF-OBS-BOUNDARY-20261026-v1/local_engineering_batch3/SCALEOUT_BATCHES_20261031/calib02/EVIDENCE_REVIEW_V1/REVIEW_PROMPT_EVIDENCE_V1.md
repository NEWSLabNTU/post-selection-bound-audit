Review the following experiment implementation for correctness.

You are a reviewer from a different model family than the author, Claude Opus 5.5. You are given files only and cannot run code, so say what you only read. Reply in Chinese.

## Context

This is data-extraction infrastructure for an experiment, not the method itself. It runs an extraction from a Windows machine on a shared Linux server, over one SSH process per parent log. Another project ("the other mainline") shares the same account and its files were read, read-only. The project's bottom line is that no action may affect the other mainline. Failures stop the batch, with no retry and no cleanup.

## Experiment Plan and Method Description

`BATCH_EXECUTION_REQUEST_V4` below says how a calibration batch is approved, run, accepted and released. It passed the previous review, which read the tools statically.

## Implementation

The second calibration batch has now run for real, with the same tools as the first. It was accepted by the same model that executed it. It has two parent logs, both role V0: the first batch with more than one parent, and the first in Las Vegas and Singapore. Below are the records of its two server actions: acceptance reports, approvals, gate audits, command records with the host redacted, raw stdout and stderr, the plan, the worker and extraction requests, the driver summary, handshake timings, receipts, ledger revisions and transitions.

Judge these points in particular:

1. The hold was not confirmed by the other mainline this time. The user guaranteed it personally, which differs from section 2 of the request. `HOLD_TEXT.txt` records this. Say whether the records handle this honestly and whether it undermines the release decision.
2. One upload was approved together with the extraction by one user reply, and the executor then ran both without asking again, as the question stated.
3. The executor's own cross-check failed for one parent: 44 records + 1 exclusion against 44 `grid_points`. The report says the check's rule was wrong, because the extractor's grid and the timeline probe's grid differ, and it infers from timestamps and code that the exclusion is the tail anchor. It did not read the exclusion file on the server. `GRID_RECHECK.txt` and its script, `formal_data_extract_v3.py` and `lab_timeline_probe_v2.py` are included. Check this reasoning, and whether a difference of definition here is a defect for later steps.
4. Server load was higher than in the first batch and its source was not checked. Say whether the report states this correctly.
5. The driver keeps no separate record of timeout or transport error for the extraction connections, so the release relies on the code path to `ENGINEERING_ACCEPTED`.

`EVIDENCE_RECHECK.txt` is the executing model's own work. It has the corrected check; its first run failed on the wrong rule, as the report says. `PREVIOUS_REVIEW` is the review of the first batch's records, which passed with non-blocking items. Numeric arrays and the server's exclusion files are not available to you or to the executor. Say what you could not see.

Check for:
1. Does the code correctly implement the method described in the design?
2. Are all parameters from the design reflected in the code?
3. Are there logic bugs: wrong limit, wrong cutoff, wrong role or data split, missing check, identity mismatch?
4. Does each acceptance decision check real evidence rather than another tool's claim?
5. Are result paths, logging, and failure handling sufficient for reproducible runs?

Output:
- BLOCKING issues that must be fixed before deployment
- NON-BLOCKING issues that can wait
- Suggested patches or checks

Start with one line: `唯一总判定：BLOCK` if there is any BLOCKING issue, otherwise `唯一总判定：PASS`. Do not authorize any execution; that is the user's decision.

=== SCOPE LIMITS (these bound what you PROPOSE, never what you look for) ===
Report anything that is actually wrong here — including a rare-looking case, if
this repo actually produces it. Then keep the fix in scope:
1. This is a RESEARCH-WORKFLOW tool, not a security paper. Verification is
   welcome; over-defense is not. Assume a cooperating operator on their own
   machine — a malicious local user is NOT in the threat model.
2. Do NOT propose SHA / hash / content-fingerprint / digest-binding schemes.
   Reporting a real defect in hashing code that already exists is fine.
3. NO speculative machinery: do not add feature flags, migration frameworks,
   compat layers, wrappers, pins, or similar mechanisms unless evidence shows
   a current repo defect they fix or an explicit existing invariant they must
   preserve. "Load-bearing", "compatibility", and "not scaffolding" are labels,
   not evidence. Point to the failing path/artifact or invariant, and check the
   proposal's factual premises, such as whether a named package version exists.
4. NO corner-case obsession: exotic encodings, symlink races, RTL text and
   millisecond races are out of scope unless you can show the case arises here.
5. Where a rubric or checklist is genuinely needed, do not over-mechanize
   judgement. A clear sentence a human reads beats a scored table nobody
   maintains.
Exception: code that runs remote commands, starts a network service, or installs
an MCP server runs on the user's machine with their credentials — trust-boundary
findings there are in scope and the default is strict.
Say plainly when something is correct. Do not manufacture findings.
