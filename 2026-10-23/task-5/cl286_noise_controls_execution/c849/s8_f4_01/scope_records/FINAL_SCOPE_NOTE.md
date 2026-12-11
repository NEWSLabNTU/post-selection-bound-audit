# S8 scope and transport review

The final snapshot contains 102 direct tool calls. Its four tails are HQ line 11843 (46 calls), remote 2123 (21), matrix 1707 (13), and tables 2091 (22). Exact arguments, original return hashes and source line numbers are in final_01. The snapshot includes the final scanner invocation, not its own return. Later report writing, receipt generation and this note fall beyond those tails. The presend_01 review covers the first 65 calls.

## Attended invocation and counted transports

HQ call 11681 invoked the S8 Python runner. The foreground terminal disposition was collected at 11753, with workflow exit 1. The shell-level scanner finds no directly typed SSH command. Actual transport use is established independently from 13 saved return records, each read back with rc 0. The local F4a driver wrapper is not an additional SSH.

| Stage | Recorded SSH operations in execution order | Count |
|---|---|---:|
| S8 foreground prerequisites | 00_nvidia_smi, 01_prepared_readback | 2 |
| F4a native controller, connections 000001–000010 | nvidia-smi, launch, poll, poll, ack, poll, ack, poll, reconcile, fetch | 10 |
| F4a independent generation 1 readback | witness_g1 | 1 |

The outer records are in S8/ssh_records. Native exits are in c849F4aS8/task/truth_run_01/connections, and the independent return is c849F4aS8/records/witness_g1.after.json. S8/records/CLOSEOUT.json lists the individual paths. Generation 1 recorded capacity_refused at 23:32:43 Taipei, with A1 and A2 spawned and no A3 open evidence. At independent observation, the bound starter, process and group were absent. The local post-run predicate then requested run_id from the durable acknowledgment. The candidate stores freeze_sha256, bindings_sha256, role and acknowledgement there. The checker raised KeyError before completing generation 1 acceptance. No generation 2 launch or later case launch appears in the recorded execution. All seven cases were previously prepared. Current remote processes beyond the witness time were not sampled. Final scientific comparisons and overall behavioral acceptance remain outstanding.

## Tool exceptions and limits

Matrix line 1649 combined incompatible Get-Content options; lines 1680 and 1693 failed while writing branch provenance (list encoding, then exclusive creation of an existing evidence file). Their first returns were preserved. At tables line 2061, the three nonzero codes printed by the local metadata reader are quoted matrix returns. The shell-level scanner may count these as matches in output text. They do not represent three new runs. The remote branch's optional absent local S7 lookups are identified in the pre-send review.

HQ call 11781 saved and executed diagnose_saved_failure.py before separately announcing its SHA. This was a pin-order omission in a post-stop diagnosis of saved records. Its findings may be checked against the original witness, traceback and pinned production source; they cannot supply a predeclared acceptance result. The guard, binding, prepared-state local controls and step 0 retain their captured zero exits. Closeout at call 11832 returned 0 for its evidence inventory and reported preservation_ok true and all_cases_accepted false. It compared 42 prior F4a and 300 S7 directory entries and the candidate member identities. No retry or new SSH request was issued for the diagnosis or this scope review.

The four tool logs and case artifacts bound the observable claims. They are neither an operating-system read audit nor a new live server inspection. Quoted source commands, historic preparation records and protected path literals are distinguished from executed actions. No observed request republished remote inputs or initiated formal access.
