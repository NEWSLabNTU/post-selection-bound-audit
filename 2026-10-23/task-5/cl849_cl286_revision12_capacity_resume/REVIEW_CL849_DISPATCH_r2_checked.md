# CL849 revision 12 dispatch r2 review

Tier 1 - A mistaken dispatch review could leave capacity recovery or synthetic-test isolation unverified. The candidate implementation and native evidence receive a subsequent review.
Action: read-only

**CONFIRM. Both findings from the r1 dispatch review are closed. No new MUST.** This decision concerns the revised instructions and their acceptance conditions. Candidate behavior, the measured value of B and the native rehearsal remain future deliverables. [C01][C02]

## 1. Synthetic journal isolation

**Closed.** Dispatch r2 line 34 requires a locally generated synthetic baseline with numbered entries followed by unnumbered headings, preserves append/reconciliation/duplicate-access checks, and requires a read/write audit guard with a failing control before execution. The explicit prohibition on the real journal remains at line 78. The NAMED-OK entries identify strings in source inputs and the fixture's configuration rewrite. They grant no opening of the referenced production targets. This resolves the prior contradiction between the driver and the current access scope. [C01]

**SHOULD, implementation detail.** Install the guard before preparation or local_case, and in every driver subprocess that could reach the real path [C03]. The inherited driver copies the journal at line 46 and hashes it at line 51 before installing its existing guard at line 58. That existing guard checks writes. Replacing the copy while retaining an earlier hash read would fail r2's requirement. Keep the positive synthetic run and the deliberately blocked access distinguishable in the audit record. Prove the block before the file is opened, retain the original HDF5 guards, and bind the modified driver/plan and synthetic baseline in the acceptance plan. This implements the stated zero-open property. [C01][C03]

## 2. B and durable accounting

**Closed.** Dispatch r2 line 24 limits B to the child's DATA payload, WORK reference and actual receipt, explicitly permits the subsequent accounting writes, and retains the separate optional NPZ rule. F4b at line 37 requires A2's numbered entry, remote acknowledgement and acknowledged.json to be durable before A3 can open, with no A3 opening evidence at the capacity pause [C01]. These observations cover the missing handover from completed child receipt to a recoverable acknowledged prefix. The inherited parent calls the journal and then persists acknowledged.json before returning the role result. [C01][C04]

**SHOULD, acceptance detail.** Record the exact serialized bytes included in B, the full-scale synthetic measurement used to derive it, and the measured sum for each exercised role. A measurement of the DATA payload alone does not check the required three-file sum. The two-times rule is an empirical budget whose enforcement must stop an over-limit record. The plan should define how measurement precedes freezing B and how the over-limit negative control is evaluated. These are applications of properties 2 and 3. [C01]

**NOTE, real storage failure.** Interpret the instruction to retain stopped behavior as preserving fail-closed accounting and the existing reconciliation rules. It cannot guarantee that a stopped receipt reaches disk when that disk refuses the receipt write. The inherited child's persistence exception sets stopped before attempting actual.json, while the actual write itself is outside that catch. Later journal or heartbeat failures can leave a completed child actual and a failed run, or prevent a terminal record from being saved. Record the observed durable state and disposition without converting it to a successful resumable role merely because the capacity exception was allowed. This limitation already exists and does not reopen the two closed findings. [C04]

## 3. Other changes and review boundary

The full r1-to-r2 diff contains the two substantive corrections, their explanatory provenance, the fixture-path annotations and the reference to the PASS CL847 report. The production code-change scope, F4a/F4c, baseline negative control and production-main witness requirements remain as previously specified. The expected s1_audit omissions are explicitly authorized, so the root-parity tool's exit 1 for those omissions is evaluated against the listed paths [C01][C05]. Additional candidate files still need the requested manifest and complete diff. [C01][C02][C05]

The supplied dispatch hash, matching _2 receipt and all 16 bound sha/exec/line claims passed the saved check. The earlier REFUSE receipt belongs to a different draft digest. The script was saved and hashed before execution, with its post-run digest retained. Numbered dispatches, complete diff, raw comparisons and selected code excerpts are in review_r2. Evidence roles are dispatch/receipt and CL847/CL848 as governing premises, driver and state-machine excerpts as implementation premises, and the checker as tooling. The report credits earlier review of unchanged material. Current server state, protected datasets and journals, future candidate code and rehearsal outputs were outside this review. Review work incurred zero formal accesses and made no server connection. [C02][C06]

```claims
C01 | sha | cl849_cl286_revision12_capacity_resume/DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C02 | output | cl849_cl286_revision12_capacity_resume/review_r2/check_output.txt | regex ^PASS: 16 bound claims | exactly 1
C03 | output | cl849_cl286_revision12_capacity_resume/review_r2/source_excerpts.txt | regex formal.read_bytes | exactly 1
C04 | output | cl849_cl286_revision12_capacity_resume/review_r2/source_excerpts.txt | regex receipt\['log'\] = journal\(receipt\) | exactly 1
C05 | output | cl849_cl286_revision12_capacity_resume/review_r2/source_excerpts.txt | regex raise SystemExit\(1 if missing else 0\) | exactly 1
C06 | sha | cl847_cl286_rev11_release_final_review/REVIEW_CL847_REV11_RELEASE_r2.md | ac67bbc6a3caaefd40b5e4366f3a02da56d9af8fe76d52cc1b59275abbf7c98c
```
