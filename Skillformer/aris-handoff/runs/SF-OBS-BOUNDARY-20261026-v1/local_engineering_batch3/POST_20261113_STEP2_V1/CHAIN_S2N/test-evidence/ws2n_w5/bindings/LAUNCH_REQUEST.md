# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2n_131e5948_b1
- action: task-launch
- plan SHA-256: 6ddfc3c1a74117a9a3f1689a3054767e8930a04e153710ccbab61037e61f1729
- limits: {"action_seconds": 22260, "gate_overhead_seconds": 60, "output_bytes": 45580288, "return_bytes": 62914560}
- E-nf attempt s2n_k1_enf; targets 36; unevaluable 0; EVALUATE_AS_IS records 1
- targets file 35506225dfde4b91823a7486f3e80dac1e2caff2eb2714cd9c020310b88909f5; prepare manifest 35cf00be5af9eb533b2373dd152afa4556da1d5066dd07635c3d4eee79f3b20e

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the one E-nf run under the task root, at most 45580288 bytes in total: the action's output budget 1048576 bytes (V0 report, provenance, receipt, failure record), per admission two child logs, two GPU observations and the post-load wait log, plus the batch state and result files; checkpoints are only read; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
