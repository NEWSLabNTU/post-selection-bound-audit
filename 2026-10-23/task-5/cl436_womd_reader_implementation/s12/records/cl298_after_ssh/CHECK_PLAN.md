# CL298 pre-read check plan

| Property | Check and expected source | Passing case | Single-field failure |
|---|---|---|---|
| Scope and input identity | Dispatch and its adjacent PASS, C01–C11, CL620 section 3 and T20. Rehash exact bytes. Use C05's foreground invocation and 200 s local timeout with C07's 100 s wrapper timeout. | All pins match. | r20 SHA differs. |
| Complete status receipt | C05 and C06 define the remote timestamp, four marker observations, step log, process table, end delimiter and wrapper status. Require complete output and wrapper SSH rc 0. | C01's complete read. | End delimiter removed. |
| Original dev33 part 3 | Match host, project path, markers, log and exact formal_run start to r22 receipt #2713 and C01. If live, require the matching master and child lineage. | Original start and matching live lineage. | formal_run start changed by one digit. |
| Terminal branch | C03 and CL298 dispatch table. DONE requires the original log, successful completion and no conflicting STOP. STOP retains the last completed step. If both markers are absent and the original master is gone, allow one recheck after 60 s. Incomplete or contradictory evidence is UNKNOWN. | DONE, complete original log and no STOP. | STOP also present. |
| Report 12 materials | C08–C11 and the original authorized read-only retrieval manifest, pins and destinations. Reuse verified receipts, then apply the bound local checks. | Each transfer source and destination is bound. | One source path lacks authorization. |

Historical observations to reconcile before the read: #2713 launch; #2799 last successful w03; #2803, #2807 and #2811 connection failures. dev32's t11/DONE remains a separate boundary. Keep receipt bytes and timestamps, and omit unrelated process rows from the status note. No connectivity preflight, polling loop, launch or truth access.
