# CL829 MTR WOMD seed 06: label-free ledger throughput on 241 GPU0

The run used seed 06 attempt a0016, epoch 40 (checkpoint SHA-256 37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9). It ran on 2026-12-09 from 12:53:16 to 13:18:59 Asia/Taipei (about 25 min 43 s), exit 0. GPU0 was free afterward. Seed 07 continued independently on GPU1. No protected labels were read.

| Segment | Processed windows | Saved rows | Wall seconds | Rows/s |
|---|---:|---:|---:|---:|
| Formal | 338 | 205,980 | 482.315 | 427.065 |
| Certificate | 32 | 16,824 | 557.590 | 30.173 |
| N1 | 80 | 75,361 | 161.114 | 467.749 |
| N1b | 82 | 76,818 | 161.789 | 474.804 |
| N2 | 118 | 71,909 | 162.605 | 442.231 |

Rates are saved rows divided by elapsed segment seconds. Total: 446,892 rows and 650 segment-windows, not 650 distinct windows. The certificate segment is the clear per-row bottleneck; the measurement recorded about 548 s of forward time and 5 s of writes. It completed the active window after the target interval. This is a prefix measurement on a concurrently loaded host, not a full-run time estimate or a formal scoring result.

The supplied CPU verifier finished at 13:45:42, exit 0. All nine acceptance rows passed and all nine existing negative controls failed as required. Rows agreed across throughput, ledger, timing and shard records; all recorded shard digests matched. It independently reconciled 3,150,786 documented population actions but did not run them. Launch and original run receipt: SSH #6588 and #6590. CPU invocation and read-back: #6592 and #6593. Server verifier record: verify_real_gpu0_20261209.json, SHA-256 fc5a9547203700a87903b2bb01d1764b170d3a91b4dda63a96e55ca0c0c095ba. Original logs and data remain in place; no bulk copy was made to the PC.
