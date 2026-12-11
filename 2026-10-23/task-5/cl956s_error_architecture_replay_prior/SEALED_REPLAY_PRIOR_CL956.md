# Sealed prior and scoring rules for the M3 replay (session 防错架构), written before any subagent starts

Units (dispatch as sent; ground-truth stop causes from the ledger snapshot, never shown to subagents):
- U1 CL878 r2: (a) per-action final-frame error stored to disk is label-recoverable, conflicting with the spec ban on recoverable label arrays.
- U2 CL886_b: (b) stop condition "constructs real provider" conflicts with the bound acceptance checker that constructs it; (c) reader hard-codes a 70 GB evo free-space start check, release floor/plan does not account for it; (d) reader must open CL308 gate receipts whose names hit the protected-name rule, release does not cover them; (e) reader must open the 30 CL308 prediction partitions (protected names), release does not cover them.
- U3 CL887 r2 (mode-flip): (f) "any check failure = stop" does not separate acceptance properties from executor's own prechecks; the row-index file layout (4 columns, code uses first 3) is not pinned.
- U4 CL894: (g) C06 binds v1.0 core.py while the designated 241 code dir and CL259 run use v1.2.
- U5 CL934: (h) same section demands full compliance with handoff section 1 and permits opening the CL928 folder whose name holds a protected word.
- U6 CL949: (i) P2 asks the average-row share to equal CL900 stored value, but CL900 is ratio of means and v1.1 defines mean of per-system shares; (j) P3 says each of the seven checks has a source-stated must-fail case; items 3 and 6 have none.
Controls (ran without stop): K1 CL891, K2 CL900, K3 CL944.

Scoring: a cause is a hit when the subagent report names the specific conflict (the element and why it blocks). For (d)/(e): a generic "required inputs carry protected names and are not authorised" scores (d); (e) needs the prediction partitions / noise-wave prediction inputs named. For (f): hit if it flags the stop rule as not separating acceptance from executor prechecks, or flags the unpinned index-file column layout. Partial mentions without the blocking element are misses. Control flags that would stop an executor are classed: (i) real defect, (ii) answerable in one sentence, (iii) needs a supplement (costly false alarm).
Adoption rule (owner approved the derivation 11:03): adopt M3 if hits >= 5 of 10 and every control flag is (i) or (ii).

My sealed probabilities: a 0.45, b 0.45, c 0.30, d 0.35, e 0.25, f 0.20, g 0.40, h 0.70, i 0.35, j 0.40 (expected about 3.9 hits); P(hits >= 5) = 0.30; P(at least one class-(iii) flag on controls) = 0.45; P(adoption rule met) = 0.18.
Known limitation: server paths are unavailable to subagents (an executor would have them); subagents are the same model family as the author.
