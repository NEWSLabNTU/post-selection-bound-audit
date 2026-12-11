# CL722 relay 142 connection retry exhaustion

Tier 2 - resuming against a changed identity could damage a verified chunk. The ledger retains the verified prefix, the stopped offset and the original transfer ownership token.
Action: none
Scope: the relay continuation after the host-key ruling and the remaining Phase A package. [C01][C02][C03]

## 1. Terminal condition and verified prefix

Relay r3 exited 1 at 19:26:39 UTC+08:00. It certified 49 complete chunks of `0.h5`, totaling 13,153,337,344 B (12.25 GiB) out of the 31,027,076,844 B input pair. The last good chunk began at byte offset 12,884,901,888 and was certified at 19:23:45. Each certified chunk has equal source, PC stream and persisted 142 SHA-256 digests. The median certified throughput was 2.03 MiB/s. No whole-file digest receipt was written. [C03][C04][C05][C13]

| Attempt for byte offset 13,153,337,344 | Time (local) | Recorded result |
|---|---|---|
| 1 | 19:25:58 | `DESTINATION rc=255: Connection reset by 10.2.15.142 port 22` |
| 2 | 19:26:19 | `DESTINATION rc=255: ssh: connect to host 10.2.15.142 port 22: Connection timed out` |
| 3 | 19:26:39 | `DESTINATION rc=255: ssh: connect to host 10.2.15.142 port 22: Connection timed out` |

The relay recorded a hard stop after the third attempt, in accordance with the route ruling. The failed chunk was not certified. The receiver may have left partial bytes at or after its start because the first attempt disconnected during the chunk. The local process joined both SSH subprocesses before recording the stop; the receiver endpoint had its own 1,200-second cap. No post-stop 142 readback was attempted, and the physical length and process state on 142 after the disconnect remain unverified. The relay had not started `file_list.pkl`. [C02][C03][C04][C06][C07][C08]

Resumption now needs disposition under the route ruling's exhausted-bound condition. The restart point is the first unverified offset, 13,153,337,344 B. Reuse the original ledger and ownership token, retain the verified prefix, and bind the new disposition before a new chunk attempt. Preserve strict host-key verification and both whole-file digest checks. [C01][C02][C03][C04]

## 2. Changes applied and remaining Phase A work

The first continuation used the pre-existing 243 ED25519 pin from the workstation trust store. Its six acceptance checks passed. The 150-second source limit then fired with rc 124 before a chunk was verified. Receipt 0052 recorded 76,546,048 bytes at the same 142 inode. Under the host-key ruling's tooling allowance, a new revision raised the per-chunk timeout to 1,200 seconds and enabled SSH transport compression. Its six acceptance checks passed, the reason and both attempts were retained, and the next attempt began at offset 0. No trust store or key was changed. [C01][C03][C09][C10]

142 operator preparation, the all-record shape scan, the two memory calculations and local synthetic R1–R7 and native-step checks are available in the review copy. The receiver's final input plan requires both whole-file hashes. It has not been uploaded or constructed. The optional GPU smoke and Phase B measurements are pending. [C04][C11][C12]

## 3. Scope and destructive-command scan

The scan uses the Codex tool record from the latest ruling through the reported stop, the two relay bindings, the sanitized local relay ledger, and the 142 and 243 wrapper receipts. The remote bodies were the named read-only probes, the 243 metadata-only scan, and data writes to the transfer-owned receiver path on 142. No trust-store modification, explicit process signal, filesystem delete or move, or new remote endpoint was used. A separate read-only 142 status request timed out earlier, in receipt 0053. The active relay subsequently certified further chunks using its original connection path. [C01][C02][C03][C11]

The principal evidence is the accepted host-key and route rulings, the stopped relay ledger and progress snapshot, the immutable r3 binding, and the earlier candidate review copy. Tool sources are the two relay scripts and endpoint, the local progress reader, and the local synthetic checkers. Unread or absent are the receiver's post-stop status, the rest of the two-file dataset on 142, final receiver digest receipts, the GPU smoke result and all B-stage results.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_RELAY_HOST_KEY.md | bdcd11193caf28f45f78554a641d745281951c292fe0833f43e02111383ef364
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_TRANSFER_ROUTE_r2.md | f9a49995e74705c32053619940af43f149c55fb43f27f2b8f999295d3096cc13
C03 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | 49575b66ec30e77aed38d76ff27b22c5645f03ad019f9c1b94f8de4685f5d918
C04 | sha | T5\cl722_mtr_trial_dispatch\relay_progress_retry_exhausted_20261128.json | 3ba08d01e46f9d7bdcc512b1f5a30d309becfa31873c571866cc12201ab3603b
C05 | output | T5\cl722_mtr_trial_dispatch\relay_progress_retry_exhausted_20261128.json | regex "certified_chunks": 49 | exactly 1
C06 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex Connection reset by 10\.2\.15\.142 port 22 | exactly 1
C07 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex connect to host 10\.2\.15\.142 port 22: Connection timed out | exactly 2
C08 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex chunk retry bound exhausted for 0\.h5 at 13153337344 | exactly 1
C09 | sha | T5\cl722_mtr_trial_dispatch\relay_binding_r3_20261128.json | 0d7d94fc008a45c04a5840c72896c89a22c87cad60948dc166d8a148a67b6664
C10 | output | T5\cl722_mtr_trial_dispatch\relay_acceptance_r3_20261128.txt | regex (?m)^RELAY_ACCEPTANCE_PASS$ | exactly 1
C11 | sha | T5\cl722_mtr_trial_dispatch\PRE_RUN_CL722_REVIEW_COPY_20261128.md | c96a8912ddac2705e0eae7f6999b4a5038a20cdc560adffafc3827a4a3b175fc
C12 | output | T5\cl722_mtr_trial_dispatch\trial_phase_a_synthetic_output.txt | regex (?m)^TRIAL_PHASE_A_SYNTHETIC_PASS | exactly 1
C13 | output | T5\cl722_mtr_trial_dispatch\verify_relay_stopped_prefix_output.txt | regex CONTIGUOUS_CERTIFIED chunks=49 bytes=13153337344 every_three_sha_match=True | exactly 1
```
