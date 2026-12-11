# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2n_131e5948_b1
- action: task-launch
- plan SHA-256: d91bd85a499e3c977a809c55f0740d9909dde98a77ad5d7470494f7fbaf621bd
- limits: {"action_seconds": 22260, "gate_overhead_seconds": 60, "output_bytes": 45580288, "return_bytes": 62914560}
- E-nf attempt s2n_k1_enf; targets 36; unevaluable 0; EVALUATE_AS_IS records 1
- targets file 35506225dfde4b91823a7486f3e80dac1e2caff2eb2714cd9c020310b88909f5; prepare manifest c30feae36ef3f3614bb2def9405d0990f0d8719e8a93dbd1a82350a35d0e7441

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the one E-nf run under the task root, at most 45580288 bytes in total: the action's output budget 1048576 bytes (V0 report, provenance, receipt, failure record), per admission two child logs, two GPU observations and the post-load wait log, plus the batch state and result files; checkpoints are only read; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
