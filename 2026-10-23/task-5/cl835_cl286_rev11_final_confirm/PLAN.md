# CL835 independent review plan
Tier 1. Local read-only review. Save input hashes and receipt, compare both whole trees, verify all manifest members, inspect original F3 witnesses and producer, and read both signal rules. No server or production entry.
| Question | Expected case and source | Single violation that breaks the conclusion |
|---|---|---|
| 1 | CL827 r2 properties 1–4, trace raw child bytes, replaced actual, journal and restart | Interrupt before replace when the exit status exists only in the parent |
| 2 | Same run with two generations, one A1 spawn, equal independent receipt digests and actual journal acceptance | Substitute a cached published digest for a measurement of the second-generation input |
| 3 | Active attempt stays exclusive until evidence justifies completed or terminated | Leave a remote opened role with no published receipt when terminating |
| 4 | CL826 dispositions agree with the evidence and explicit accepted residual risk | Infer pipe delivery from an atomically written child record |
| 5 | Distinguish measured state and unexercised cases | Attribute formal access to a synthetic fixture |
Step 0 script verify_inputs.py compares the dispatch pins and two package trees. Record its digest and this plan before running. Evidence checks are offline and only read named sources.
