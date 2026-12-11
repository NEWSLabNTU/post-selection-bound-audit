Review the following experiment implementation for correctness.

You are a reviewer from a different model family than the author, Claude Opus 5.5. You are given files only and cannot run code, so say what you only read. Reply in Chinese.

## Context

This is data-extraction infrastructure for an experiment, not the method itself. It runs a sequential extraction batch from a Windows machine to a shared Linux server, over one SSH process per parent log. Another project ("the other mainline") shares the same account. Its launch tool refuses to start if any process of the account references its directory, and a refusal burns its one-shot launch. The project's bottom line is that no action may affect the other mainline. Failures stop the batch, with no retry and no cleanup. The server clock was observed about 240 seconds behind the local clock.

## Experiment Plan and Method Description

`FULL_EXTRACTION_DESIGN_V10` below changes only what the previous review touched. `FULL_EXTRACTION_DESIGN_V9` and `FULL_EXTRACTION_DESIGN_V8` are what it inherits from where it does not change them. The rule that a new parent starts at least 48 minutes before the other project's action stands. The light-action request describes three small server actions; no batch execution is requested yet.

## Implementation

Below: the design v10 and the v9 and v8 it inherits from, light-action request v2, driver v11 (unchanged), worker v11, supervisor v7 (unchanged), batch builder v2, policy gate v7, light runner v2, handshake probe v2, clock tool and upload scripts in full, their tests in full including the supervisor tests, the parent receipt, ledger, frozen parent loader, extraction supervisor (`formal_data_supervisor_v3`) and real extractor sources they depend on, the frozen SSH transport with only its host address redacted, diffs from the previous versions, test output, mutation results, and the author's report. The other project's launch tool is not in this project and is not included.

Separately, the package holds the primary records kept on this machine for server actions that already ran: the stat report upload, four-city map rechecks and report readbacks. They are acceptance reports, approvals, gate audits, per-step command records with the host redacted, step receipts, raw stdout and stderr, and runner summaries. The readback stdout holds the map report bodies, and the requests and server scripts of those actions are included. Their acceptance was by the same model that executed them. For those only, check whether the recorded evidence supports the recorded PASS, and report anything it does not support; the runner that produced them is not in scope. Two things are not kept on this machine and so are not included: the server's native supervisor receipts (the transport output gives their digest and a summary), and whole policy files from before and after each action (the audits give their SHA values). Say what you could not confirm because of this. The author also recomputed those records and rehearsed the light actions locally; the scripts and outputs are included (`FULL_CHECK_REPORT.md`, `EVIDENCE_RECOMPUTE.txt`, `LIGHT_REHEARSAL.txt`), and they are the author's own work, not independent confirmation.

`PREVIOUS_REVIEW` is the review of the previous local preparation under this same checklist, which blocked with four items, included so you can check whether its findings were fixed. It does not bind you. The author's report states what is assumed rather than enforced; do not take it on trust.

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
