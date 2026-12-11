# S9 single offline acceptance

This is local saved-evidence verification, not remote approval. Freeze ACCEPTANCE_PINS.json before invoking acceptance_runner.py once with Python -B. The manifest pins this plan, ACK_CONTRACT_PLAN.md, CONTINUATION_PLAN.md, each participating script and the local continuation record. The two detailed plans define the governing origins and expected values. Syntax is compiled in memory. The offline guard prevents network/process launches and writes outside S9. No candidate module is run; only the explicitly named pure parsing helpers are extracted.

| Property | Script | Positive | Single-field negative / expected rejection | Origin |
|---|---|---|---|---|
| Full original first generation and acknowledgement identity | run_saved_ack_contract.py | Full authentic predicate accepted | Each of the 18 controls in ACK_CONTRACT_PLAN.md rejects at its named predicate | S9 work 1–2, native producers and inherited checks |
| Original prior identity | continuation_controls.py | Original witness and PREPARED agree | Changed bindings digest: prior run identity | S9 work 3 |
| Required first-generation evidence | continuation_controls.py | Complete saved witness | Missing roles: missing first-generation evidence | S9 work 3 |
| Forward-only adoption | continuation_controls.py | F4a generation 2 selects --continue and preserves original baseline 2 and nonce | Generation 1: initial restart or wrong F4a generation | S9 work 3 |
| Later initial semantics | continuation_controls.py | F4b/c/d/e/old generation 1 adds no continuation | The same action is forbidden for adopted F4a above | S9 work 3 |
| Fresh prior state | continuation_controls.py | Unchanged witness accepted | Changed spawn prefix: fresh F4a prior evidence differs | S9 work 3 |
| No owned process | continuation_controls.py | Final exit fields false | PID true: fresh F4a process not quiescent | S9 work 3 |
| Original time window | continuation_controls.py | One microsecond before expiry accepted | Exact expiry: original approval time window | Original approval, S9 work 4 |
| Separate future authority | continuation_controls.py | Current offline testing needs no remote authority | Absent future approval: missing or unbound future authorization | S9 explicit local-only scope |
| Prior byte preservation | closeout.py | Four prior-tree inventories and 41 candidate files unchanged | Any digest mismatch makes preservation_ok false; no deliberate mutation of preserved inputs | S9 preservation constraint |

Store stdout, stderr and the exit code. Any unexpected exception or outcome stops acceptance; do not adjust expected values and retry. The success records are written exclusively after their final checks; the combined result preserves the failing stage if incomplete. Run closeout.py after acceptance without rerunning acceptance. Preserve first failures and report partial evidence accurately. The manifest and detailed output tables provide the script SHA and each expected/observed pair.
