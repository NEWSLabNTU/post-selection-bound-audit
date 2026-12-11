# CL825 static review plan

Run check_inputs.py against the dispatch receipt and pinned claims, then compare both package trees by exact relative path and digest. Any unexpected set difference stops the review. Retain the whole diff and numbered input evidence before making the seven decisions.

| Item | Property and source | Passing case | Single change that must fail |
|---|---|---|---|
| 1 | CL822 §2, completed receipt remains valid only under the specified condition | Pipe and durable completion agree | Change a field in the durable receipt |
| 2 | CL822 properties and S3, each negative case exercises its decision | A recorded stopped attempt cannot reopen | Substitute a rejection unrelated to eligibility and claim coverage of that eligibility guard |
| 3 | CL819 and N acceptance, credit only unaffected paths | Unchanged registered reducer fed same ordered scalars | Attribute the new exit branch to a run with old bytes |
| 4 | CL821 and r3, exclusion and bounded escalation with complete disposition | Current attempt ends after verified publication and reconciliation | Permit a pre-admitted writer to open during exclusivity |
| 5 | CL822 B, all A conversions must work for bound tables | All required scalar conversions pass in three seeds | Accept a string that fails the production conversion |
| 6 | CL821 against CL819, distinguish empirical risk from failure semantics | Evidence and reasoning support the claimed scope | Infer impossibility of a language exception from one low RSS |
| 7 | Dispatch §§2–5, keep unknowns explicit | Separate source, archived result and future state | Assert live remote facts from a local copy |

Checks are local readings and static comparisons. Use retained unit and end-to-end outputs with their actual failure branches. No production entry or remote run.
