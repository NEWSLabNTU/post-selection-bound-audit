# CL829 write-scope recovery acceptance plan

Tier 1 - An incorrect preparation could hide the first scope failure or propose a scientifically different smoke. Retain history and refuse unresolved coverage before claiming recovery.
Action: none
Prepared 2026-12-01 20:47 under research-core, CL635 check discipline v4 and commit gate v5. This is a local preparation plan; target execution needs a separate ruling under the received recovery supplement.[C01][C02][N01]

## Scope and execution order

Inputs: the recovery ruling, the nine retained GPU invocation records and their original trace bytes, the exact prior native subset-smoke configuration, and the unchanged r2 entry bindings. Local outputs go to fresh `exec/prepared_recovery_v1` and `exec/records` paths. No server staging, new membership scan, clustering or GPU invocation is part of this round.[C01][C03][N01]

After this plan and source digests have been recorded: prepare the PC candidate, render the candidate request without sending it, run synthetic PC checks, then inventory the saved traces. Preserve every first result. Existing CPU work is queried through its bound read-only scripts; do not resend its launch requests.[C01][N01]

## Properties and cases

| Property | Constraint and source | Saved check / positive case / one-field failure |
|---|---|---|
| Cache and home paths exist under a fresh task write root before normal-site initialization; descendants inherit the effective environment | Recovery section 3, row 1 | `test_scope_recovery_local.py`: valid policy and real PC child/grandchild; change HOME or CUDA cache to the old user directory; remove -S. PC process fixtures do not test Linux enforcement.[C04][C05][N01] |
| Kernel enforcement is a prerequisite rather than a graceful fallback | Runtime namespace protection for the same recovery row | Guard backend wiring with ABI 3; ABI 2 or no_new_privs refusal stops before the execution branch. Actual Linux syscalls remain deferred to the target proposal.[C05][N01] |
| Existing external cache directories do not create a false repair PASS | Recovery section 3, row 2 | Synthetic task write passes; a mkdir of the old cache returning EEXIST refuses. The candidate does not examine or remove that external directory.[C04][N01] |
| The retained failure, retry and success list is reconciled with every saved supervisor invocation; missing evidence stays explicit | Recovery section 3, row 3 | `inventory_recovery_traces.py`: all nine expected trace identities and stored child statuses [C06][N01]; omit or duplicate one invocation and refuse [C06][N01]. Old %file traces have incomplete process-tree evidence and retain that limitation.[C06][N01] |
| Fresh traces preserve successful outside writes, unknown calls, unfinished calls and PID/exit coverage as refusal conditions | Recovery section 3, rows 3–4 | `check_recovery_trace.py` via synthetic fixtures: valid parent/child and annotated relative output pass; outside success, missing child exit, missing parent edge, nonzero child, unknown call, unmatched resumed call or traversal refuse.[C04][N01] |
| Scientific configuration and native backward are unchanged; new artifacts have new identities and output paths | Recovery section 3, row 5 | Deep comparison after projecting the explicit bookkeeping fields; change precision or reference_backward and detect the difference. Source, model, sample/order, seed, numerical settings, segment length and old entry hashes remain compared.[C03][C04][N01] |

Expected outcomes above are prescribed from recovery section 3, not selected after observing the new checks [C01][N01]. The old successful external mkdir remains a historical failure; it is never a test case expected to pass the repaired rule.[C01][N01]

## Proposed target validation, not executed here

The candidate client and supervisor will be handed over by exact digest. The proposal is one attended native-backward smoke, the same 512-sample training subset and same one-epoch segment as the bound prior native smoke: microbatch 64, accumulation 4, eight microbatches, two optimizer updates, seed 20261006, strict deterministic mode and native attention v2. No S1 FP32 error or full S2/S3 acceptance is computed.[C03][N01]

Maximum child duration: 400 seconds, then TERM to that child's new process group, 20 seconds for closure, then KILL to the same owned group if necessary, and 10 seconds to reap. A timeout or signal exit is a failure. There is no daemon, polling loop or formal training continuation.[C07][N01]

New task roots: `/home/thsxw/mtr_formal_118/scope_recovery_v1` and `/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v1`. Both must be fresh. Cache directories are fresh children of the first root. No old external directory is touched. Two predetermined denial probes target sibling filenames inside the original authorized task root but outside the narrower kernel allow roots; therefore even a defective guard would not intentionally write to a new external location.[C05][C07][N01]

The outer interpreter uses -I -S -B and receives cache environment assignments before startup. A mandatory Landlock ABI >= 3 guard handles file writes, create/remove, rename/link and truncate for the two roots. Character-device write-open exceptions are explicit paths and checked as character devices. Device IOCTL, general metadata, IPC and inherited descriptor effects are not represented as comprehensively controlled. Trace collection adds process events and descriptor-based metadata/truncate operations; unparsed or incomplete evidence refuses rather than inferring safety.[C05][C07][N01]

The guard precedes normal-site entry launch. Child and grandchild synthetic probes verify inherited environment and denied sibling writes before the GPU-capable entry. The target driver records source/policy/config digests and actual effective cache environment. It has no fallback if the guard is unsupported. A full-process trace plus separate child status and post-query GPU cleanup are required for a target success claim.[C05][C07][N01]

This controller's standard-library preparation is reviewed from its source; the strace envelope starts at the guarded GPU-capable child, before its site/import initialization. The historical files do not acquire process genealogy retrospectively. The proposed cache redirection follows the [NVIDIA environment reference](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html); mandatory inherited enforcement and its limits follow the [Linux Landlock UAPI](https://www.kernel.org/doc/html/v6.12/userspace-api/landlock.html).[N01]

## Source bindings

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\formal_basis_118_r2\base_config.json | c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\test_scope_recovery_local.py | 40768cb9980167d0d791180810d9bae400cfe281177bf2e1ae05b3e99e82bba9
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\recovery_scope_guard.py | cf8ed1f224ea78e874b79c38b5c655b8c4b5a9b32357b2c129eb6e5dbddae97c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\inventory_recovery_traces.py | f3742f5648085b51736ba7cc6e4f39a8b7871d77342d2f986c1cc81deb062776
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\supervise_scope_validation_118.py | 71c855556689296fc1dee4e96688b470039d744d08a79abd6f795288d9e6ccec
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\check_recovery_trace.py | 820a4e0792a76c561b6afc518e5282622138f83e6818c5b584b5041ce6795548
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_scope_recovery.py | 8235f2ea8e3145114dc0a47afdcc033cdfe02c531ee413419e4eb7af03ad19d8
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\run_scope_validation_118_candidate.py | ea854f302109182baaa197b85e20017041d0303371a0ff26b7ebb73f1679b619
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\recovery_env_fixture.py | b2da68332fe65ac9297ebdd65670212d40b889a0813aa47cb3ac624c92f58af2
N01 | nocode | Prescribed candidate properties, test expectations, proposed execution scope and explicit evidence limits, not a claim of unperformed target behavior
```
