# Real-window acceptance plan
Tier 1 - A wrong identity-to-history binding would invalidate replacement comparisons; recover by correcting the producer before using predictions.
Action: none

Local checkpoint-independent work under CL635; preserve the previous delivery. The scope is the dispatched real-window property, not a new test suite. [N01]

| Property | Check and criterion origin | Positive / single-field failure | Limit |
|---|---|---|---|
| Genuine named cache member | Script C01 verifies the index digest and member digest from that index before retrieving history fields | Bound member passes; changed member bytes fail | A complete member does not authenticate the incomplete whole archive |
| Named replacement retains the candidate's own four coupled fields | C01 compares persisted replacement with the identified candidate row and compact native remainder, by action key | Correct row passes; substituting a different candidate's history under the same ID fails | Cache row provenance, not reconstruction of the lost original roster |
| Native, deletion, target and available map data persist | C01 compares saved arrays with S0, compact deletion and fixed maps | Unchanged target passes; changed target fails the equality predicate | Missing MTR map/coordinate fields are not invented |
| Actual model-boundary digest joins to prediction action | C01 contains the forward continuation using the previous writer and reader | Complete independently bound MTR input can enter; missing schema fields fail load_input before forward | NOT executable on this incomplete cache; leave acceptance open |

The equality properties come from the dispatch. No scientific outputs are specified. The pre-run copy retains the plan whose digest was recorded before execution; this copy corrects gate formatting after execution. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/real_window.py | 3f5757ad7ac7d86400280eb14687d4e4244e0509140d62c52868cc5a6d2cae19
N01 | nocode | Executor acceptance scope and prospective properties, not a claim of completed end-to-end acceptance.
```
