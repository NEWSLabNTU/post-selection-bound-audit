Review the following experiment implementation for correctness.

You are a reviewer from a different model family than the author, Claude Opus 5.5. You are given files only and cannot run code, so say what you only read. Reply in Chinese.

## Context

This is data-extraction infrastructure for an experiment, not the method itself. It runs a sequential extraction batch from a Windows machine to a shared Linux server, over one SSH process per parent log. Another project ("the other mainline") shares the same account. Its launch tool scans the account's processes three times during a run of about 33 minutes and refuses if a process references its directory or cannot be read, and a refusal burns its one-shot launch. `MATERIAL_A` holds that rule as the other project's session reported it. The project's bottom line is that no action may affect the other mainline. Failures stop the batch, with no retry and no cleanup. The server clock was observed about 240 seconds behind the local clock.

## Experiment Plan and Method Description

`FULL_EXTRACTION_DESIGN_V12` below changes only what the previous review touched. `FULL_EXTRACTION_DESIGN_V11`, `V10`, `V9` and `V8` are what it inherits from where it does not change them. The rule that a new parent starts at least 48 minutes before the other project's action stands. The light-action request describes three small server actions; no batch execution is requested yet. `ISOLATION_BASIS_V4` is the author's argument that those actions do not affect the other project, built on `MATERIAL_A`, `MATERIAL_B` and `MATERIAL_C`.

## Implementation

Below: the designs, light-action request v4, the isolation basis and its three materials, driver v11 (unchanged), worker v11 (unchanged), supervisor v9, batch builder v2 (unchanged), policy gate v7 (unchanged), light runner v4, handshake probe v2 (unchanged), clock tool and the upload script in full, their tests in full, the parent receipt, ledger, frozen parent loader, extraction supervisor and real extractor sources they depend on, the frozen SSH transport with only its host address redacted, diffs from the previous versions, test output, mutation results, a stress run, a local rehearsal and the author's report. In the upload script the base64 file bodies are elided and each is replaced by its length; a listed test checks that they decode to the manifest files.

`MATERIAL_A` is a reply from the other project's session, relayed by the user; its tool source is not in this project. Treat it as the best available statement of the rule, not as verified. `MATERIAL_B` and `MATERIAL_C` are outputs of read-only commands the user ran; in `MATERIAL_C` the long session ID lists are shortened. The author's new finding about an abnormally ended connection is in section 5 of the isolation basis; it has no code fix and relies on a human rule, so judge whether that is adequate. Check supervisor v9 closely against the path the previous review described. The earlier server action records were covered by an earlier review and are not repeated.

`PREVIOUS_REVIEW` is the review of the previous version under this same checklist, which blocked with two items, included so you can check whether its findings were fixed. It does not bind you. The author's report states what is assumed rather than enforced; do not take it on trust.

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
