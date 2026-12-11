# CL842 independent local validation plan
Tier 1 - An out-of-date draft can identify the wrong source for the next review. Correct the document before future approval.
Action: none

All test operations read documents and source bytes locally. Inputs are limited to the CL842 dispatch, its r2 supplement and adjacent receipts, the explicitly allowed old draft, candidate directories and named governing documents, and new deliverables. A path quoted in a procedure is treated as text. Protected logs, decisions and out-of-scope destinations are never opened. Candidate builder and verifier are hashed, never imported or run. Negative examples are created in memory.

| Property | Positive | Counterexample | Governing origin |
|---|---|---|---|
| P1 | Active candidate identity, snapshot, two release scripts, command paths, output and extraction agree with revision 11. Directly check byte digests and absence of proposed output paths. Report inherited hashes separately from obsolete identifiers. | Restore an old candidate root in an active line. | CL842 §3.1 |
| P2 | Compare the exact sixteen source rows against the new full inventory, actual file bytes, snapshot, historical table and prior reviewed snapshot. Only the truth module changes its member digest. | Alter one hex character in the table. | CL842 §3.2 and Supplement S1 §2 |
| P3 | Recompute every unified diff hunk and check its classification. Compare baseline and candidate at line level, allowing only version-specific identities, an explicitly designated history line, and the declared P4 insertions. Code and commands use the same bytes after the allowed identity substitutions. | Remove or misclassify a hunk in the classification table. Modify a recovery line while retaining the same coarse classification. | CL842 §3.3 |
| P4 | Compare B3 §§1–3 verbatim; verify each additional future action against its original constraint and cited source. Record the exact wording reviewed. | Remove a signal condition or prerequisite. | CL842 §3.4 and its C03/C09–C15 premises |
| P5 | Check the prospective authorization language, preserved future command gates, unchanged placeholders, and local absence of the named new release artifacts in the permitted candidate. Corroborate actual scope with the separate tool audit. | Remove prior approval condition from a command introduction. | CL842 §§2–5 |

The deterministic check will print observed and expected items and preserve the first result. Missing governed inputs or candidate/criterion failures go to HQ. A defect specific to the checking tool is handled under CL842 §4. The local filesystem can establish absence only at the named locations checked. It cannot establish nonexecution elsewhere.
