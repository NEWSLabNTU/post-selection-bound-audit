Review the following experiment implementation for correctness.

You are a reviewer from a different model family than the author, Claude Opus 5.5. You are given files only and cannot run code, so say what you only read. Reply in Chinese.

## Context

This is data-extraction infrastructure for an experiment, not the method itself. It runs a sequential extraction batch from a Windows machine to a shared Linux server, over one SSH process per parent log. Another project ("the other mainline") shares the same account. Its launch tool scans the account's processes three times during a run of about 33 minutes and refuses if a process references its directory or cannot be read, and a refusal burns its one-shot launch. `MATERIAL_A` holds that rule as the other project's session reported it. The project's bottom line is that no action may affect the other mainline. Failures stop the batch, with no retry and no cleanup. The server clock was observed about 240 seconds behind the local clock.

## Experiment Plan and Method Description

`BATCH_EXECUTION_REQUEST_V1` below describes how a calibration batch is prepared, approved, run, accepted and released. It inherits the designs `FULL_EXTRACTION_DESIGN_V12`, `V9` and `V8`, and the isolation basis `ISOLATION_BASIS_V5`, which passed the previous review. The rule that a new parent starts at least 48 minutes before the other project's action stands. The user chose the hold agreement in the isolation basis; do not reopen that choice. This is the first step that reads real data, so check especially the release rules and the path from the approved plan to the real extraction.

## Implementation

Below: new and in scope, policy gate v8, batch runner v1, batch preparation tool v1 and their tests in full, the real batch sources file, a sample bundle built from those real sources (plan, requests, control policy, control upload script with its base64 bodies elided), an offline rehearsal, test output and mutation results. For reference and already passed in the previous review: gate v7 as a diff against v8, light runner v4, driver v11, worker v11, supervisor v9, batch builder v2, parent receipt v3 and the frozen SSH transport with only its host address redacted. Findings in those are still welcome.

Separately, the package holds the records of the three light actions that already ran on the server: tool upload, clock measurement and handshake probe. They are acceptance reports, approvals, gate audits, command records with the host redacted, outcomes, raw stdout and summaries. Their acceptance was by the same model that executed them. For those only, check whether the recorded evidence supports the recorded PASS, and report anything it does not support.

`MATERIAL_A` in the earlier review is a reply from the other project's session, relayed by the user; it is not verified. The other project's tool source is not in this project.

`PREVIOUS_REVIEW` is the review of the previous version under this same checklist, which passed with two non-blocking items, included so you can check whether its findings were fixed. It does not bind you. The author's report states what is assumed rather than enforced; do not take it on trust.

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
