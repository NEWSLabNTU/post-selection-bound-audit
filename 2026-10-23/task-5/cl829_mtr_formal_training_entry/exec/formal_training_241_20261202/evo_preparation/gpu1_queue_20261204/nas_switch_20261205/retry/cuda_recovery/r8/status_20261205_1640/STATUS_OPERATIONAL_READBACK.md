# Training and archival operational readback — 2026-12-05 16:48

Tier 0 - Read-only observations and a performance disposition; a mistaken snapshot is recoverable by another bounded read.
Action: none

Seed 20261006 attempt a0008 is advancing on GPU1. The latest production timing read at 16:44:57 Taipei contains 4380/7602 microbatches in epoch 6. The earlier two samples advanced by 31 microbatches in about 20 seconds, with no child or serial exit and a final step age of 0.225 seconds [C01][C02]. Completed epochs are 1..5; the fourth epoch passed the previous failure location and completed publication [C01][C02].

Native archival events record full successful fourth- and fifth-epoch NAS publications in 33.536 and 40.397 seconds, each on its first attempt. The native completion rows and continued epoch-6 updates establish the subsequent publication path, and 241 originals remain present [C02][C03]. No new exception, run failure or NAS retry/wait appears in the observed log [C02]. The per-tensor and full-file checks in the bound publisher remain the success conditions; an actual disconnect/reopen recovery has not been observed [C03][N01].

GPU1 was 57 C, with 11215 MiB free, no active thermal-slowdown flag and recovery action None. Host available memory was 74.776 GiB. The concurrent shared-host CPU user/system/idle/I/O-wait sample was 50/21/8/20 percent; block input/output was 85044/45528 KiB/s [C01]. These are timestamped shared-host readings, not attribution of the earlier CUDA failure [N01].

There is a performance degradation. For matched first-4380 microbatches in the frozen order, epoch 5 and epoch 6 ran at 1.94495 and 1.49477 microbatches/s, a 23.146 percent throughput reduction. For the same latest 512 positions, the reduction was 32.872 percent. Batch spans and between-batch spans both increased [C01]. Shared I/O waiting is contemporaneous; these readings alone do not identify the cause or predict another CUDA timeout [N01].

Disposition: continue the authorized run unchanged. There is no observed failure requiring interruption, restart, scientific-parameter changes or shared-host tuning. Retain the throughput change and mark the previous ETA as stale rather than treating it as a fixed finish time [C01][N01]. The original CUDA-timeout cause remains unresolved because system kernel logs are unavailable to this account; a working checkpoint/archive path does not establish that GPU timeouts cannot recur [N01].

Closed: live native/serial process identity, two-sample updates, errors, completed lineage rows, actual production archive events, current temperature/capacity, shared CPU/I/O and matched-position timing [C01][C02]. No S1, new benchmark, failure simulation, monitor or training change was introduced [N01]. Unavailable: system kernel failure evidence. Future GPU stability and actual network-failure recovery remain unobserved [N01].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\status_20261205_1640\STATUS_AND_DISPOSITION.json | e50ad962a7e985ecbf41d6e825c1c23b6558600023ebed8569ad9883b83a0f6b
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\status_20261205_1640\STATUS_SAMPLES.json | cacf744d695465cb3481675c59c248fc3c59fe1788dd2f803942f3012ecd47e7
C03 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\mtr_runtime.py | 248 | contains "def _mounted_replica_attempt"
N01 | nocode | Explicit operational disposition, diagnostic limits and credited scientific scope; no new experiment or claim of guaranteed future stability.
```
