# Staging readback: NDPNet WOMD 07 ledger on 243
Tier 0 preparation; the future formal run is tier 2.
Action: none for forward or label access. This is not a launch approval.

| Check | Observed and implication |
|---|---|
| Terminal source | 118 supervisor 07 completed 32 epochs, 387,904 optimizer updates; epoch32.ckpt 131,253,541 bytes; 118 SHA 6bfadb03… and config 0acf72e2…. Private NAS relay and independent 243 local-file SHA both matched. |
| Destination | 243 /home is /dev/nvme1n1p1. The 5,858 frozen compressed non-label input payloads (2,653,450,001 bytes) were copied there and verified against the index's SHA on decompressed input. Index 7ebad77d…; 5,858 windows/3,299,254 documented actions. 380,686,573,568 bytes available after staging. |
| Adapter | #6722 compared c223049d… staged against the live 06 adapter 0c6702b5…. Only change: after the existing successful commit, log cumulative windows/actions and flush. Same model, condition, one action per forward, inputs, table, transaction, writer, verifier and payload computations. New file beside the existing entry; original left untouched. Compiled without execution. |
| Prior live run | #6720 06 still held GPU (PID2166145, 5,104 MiB). Do not start 07 while 06 is still writing without an explicit overlap decision based on measured throughput. Re-read 06 terminal receipt, GPU/disk, unchanged dependency hashes and output absence when presenting launch. |
| Future P7-equivalent scope | Draft RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh is seed 07 only. Use the verified 06 environment; 241 not used. Inputs plus active SQLite on NVMe. Exit-zero and verifier require 5,858/3,299,254, exact seed/checkpoint/action/adapter IDs. Archive only verified result via approved NAS path; no 07 standalone certificate, 08, noise or truth in scope. |

Evidence: source 118 readback 22:17:28 Taipei; 243 SSH #6720 (capacity), #6721 (weights), #6722 (path comparison + complete staging). The unexecuted launcher is a candidate; credit unchanged 06 run evidence, no duplicate benchmark.
