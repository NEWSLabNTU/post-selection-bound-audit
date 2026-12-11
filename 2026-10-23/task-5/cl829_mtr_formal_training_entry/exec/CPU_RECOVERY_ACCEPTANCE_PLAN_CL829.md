# CL829 CPU recovery acceptance plan

Tier 1 - An incorrect CPU receipt could bind the wrong samples or anchors. Keep the source data and first results and stop at the affected stage.
Action: none

| Property | Check and decision source | Normal and single-field refusal cases |
|---|---|---|
| Current host, prior exit, CPU priority, thread limits and destination freshness | Preflight plus approved durable launcher and the CPU recovery supplement [C01][C02] | Bound host and fresh outputs pass. A nonempty output target or wrong input digest refuses. |
| WOMD reference membership and order | Bound membership builder and order replay, original dispatch and Supplement 04 [C01][C03] | A physical match with different record keys passes. One changed physical ID, duplicate identity, or seed mismatch refuses. |
| Input binding and endpoint integrity | Approved cluster stages [C01][C04][C05] | Match the original completion/spec and seed-20261006 order bytes. Change one order byte or one cached endpoint without rebinding and refuse. Compare each H5 physical identity with the ordered row before using training fields. |
| Independent center reproducibility | Approved fit and comparator. Dispatch binds 64 centers and seed 20261201 [C01][C05][C06] | Identical dtype, shape and center bytes pass. One changed center value fails. Check the produced comparison receipt rather than the wrapper code. Preserve the default pair and use the prescribed explicit seed fallback if required. |
| Scope and original anchors | Bound sources, read-only H5 handles and explicit task-owned output targets under the dispatch [C01][C03][C04][C05][C07][N01] | Exact path and unchanged original anchor bytes pass. A prefix collision, symlink escape or successful side-effect outside a designated path requires refusal or a scope stop. No broad device/proc exception applies. Code and request inspection is not an exhaustive syscall claim [C01][N01]. |

Keep the attached SSH sessions and use the preserved named-job status source for read-only snapshots. Check each stage receipt before continuing that host. Preserve first failures and do not relaunch a timed-out job on the basis of SSH status alone.[C01][C02][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_CPU_RECOVERY.md | d0e09547c8565ae7c51b6e66d3a0390c40fb922a0cbb60dbaa01706bc47159bf
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\run_durable_cpu_job.py | 0bce6f6ab34f1e87437ce7cba9e02fe200493633b367f8ca90e6471ebdd08186
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\extract_cluster_endpoints.py | 7a51b19ab8225ec051e94aebaf7d44e9653ebd2a36e544f90675c24764eff861
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\fit_cluster_from_endpoints.py | 8f585a5aebff7a3e443974596faf5f5170e486e74a9d8da996018f4c75713def
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\compare_cluster_outputs.py | b25b980e9c018ccc00ce18e9d14eda856357843161a2687c0bb5e86dff89f7a3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cpu_recovery_preflight.py | 8d6be48f600579a30e8533564f1946d1162bde063ac641811efc6bcc800d6859
N01 | nocode | Planned criteria and scope of the executable and request review
```
