# Dispatch CL948 · read-only report on the WOMD evaluation access log: number of entries and what each records

Tier 1 - A read-only listing of a log. If it is wrong we carry a wrong statement about label access into the reader-release decision; recovered by listing again.
Action: read-only
Written 2026-12-05 01:41 by the coordinating session 科研（2）. Recipient: CL298, operator of the AutoBot WOMD reader and of rehearsal A. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, research-core current release, commit gate v5. [N01]

Sending condition: the owner agreed on 2026-12-05 at 01:37 that the coordinator writes this dispatch to the executor. His forwarding this file is his instruction to do it. [N01]

Inputs: the one log file in the access block. Writes: one report in a new folder of your own under T5. Downstream: the reader-release decision and one sentence of the pushed erratum 01 to addendum 05, which says the coordinator did not check the access log [C01]. Spend: none; no server, no label. [N01]

```access
READ   | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

Relation to the rehearsal A release: release CL886 and its supplements list this log as a path you do not open during rehearsal A [C02]. For this one task, by the owner's decision above, you may open it to read. Everything else in those files stays in force, and this dispatch authorizes no connection to 241 and no step of the rehearsal or of the formal read. If you see a contradiction that this paragraph does not resolve, report it and stop. [N01]

## 1 What to report

1. The file's SHA-256, size, line count and modification time at the moment you read it.
2. The number of entries, and how you counted them (what marks one entry).
3. For each entry, in file order: its number or heading as written, its date and time, the session or program named as the reader, the model line and seed it concerns, and its stated purpose, each copied from the entry.
4. For each entry, one classification from the entry's own words: (a) an opening of WOMD evaluation labels for scoring or reading, (b) a build, transport, inventory or bookkeeping step that the entry says is not a read, (c) cannot tell from the entry. Quote the words the classification rests on.
5. Whether any entry of class (a) concerns AutoBot on WOMD, and whether any is dated on or before 2026-12-04 22:09, the freeze time of addendum 05.
6. Anything in the log that looks irregular to you: entries out of time order, unnumbered entries, an entry changed after it was written. Describe; do not repair.

## 2 Constraints

- Read the log and nothing else. Do not write to it, do not append an entry for this reading, do not reformat it. [N01]
- Do not open any label file, ledger of evaluation labels, sealed folder or other protected path, and do not follow paths the log mentions. [N01]
- Do not copy label values, per-scene values or digests of label content into the report, if the log should contain any; say that it does and where. [N01]
- If the log is missing, unreadable, or not at the path above, report that and stop; do not search for it. [N01]
- If anything here is unclear, ask through the owner; do not guess. [N01]

## 3 Deliverable

One report with the six items, commit gate v5 passed. The commit gate does not read paths that look protected, so do not bind the log in the claims block; give its digest in item 1 of the text. Refusals of the gate on your own draft that concern annotation are engineering: add the tag or reword without changing substance, pass the gate again, keep the refused receipt. Name the folder without any of these words: truth, sealed, confirmation, judgement. Then stop. [N01]

```claims
C01 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C02 | line | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 50 | contains "WOMD_EVAL_TRUTH_ACCESS_LOG.md"
N01 | nocode | Scope, constraints and deliverable of a read-only listing; no assertion about code behaviour
```
