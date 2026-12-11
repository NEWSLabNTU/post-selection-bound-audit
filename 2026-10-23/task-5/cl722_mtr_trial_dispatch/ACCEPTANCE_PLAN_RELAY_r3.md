# CL722 Phase A transfer acceptance plan r3

Governing text is `RULING_CL722_TRANSFER_ROUTE_r2.md` section 2 and the dispatch sections 2 and 4. `check_relay_r3.py` is the common check for each row. Its SHA-256 is `0410ae1a11dc13aed355e6e2ac8dd0cdd77887efcdfce9470b85ab010d005f9d`. The pre-run binding also pins the relay and its remote endpoint. The stand-ins are local and use arbitrary non-trajectory bytes. The two training product digests are loaded from the Stage A build receipt and were confirmed by 243 receipt 3100.

| Property | Expected and source | Passing stand-in | Single-field violation |
|---|---|---|---|
| P1 | 243 sender and 142 receiver, strict host-key checks, no local payload file. Transfer ruling P1. | Generated argv names the two hosts with strict host-key checks. `stream_chunk` connects its source stdout to an in-memory buffer and then the receiver stdin. Ledger content is metadata. | Change the receiver hostname to a third host, or separately change strict host-key verification to `no`. The command guard must fail. |
| P2 | Both receiver destination and hard-link ownership anchor are direct children of the new `/tmp3` task root. Transfer ruling P2. | Canonical test root and an allowed filename return two paths within the root. | Change the root to a path resolving to its parent. The guard must fail before the fixture gains either file. |
| P3 | An existing target requires a same-inode ownership anchor keyed by the transfer identifier committed in the local ledger before any remote write. Transfer ruling P3. | An existing file backed by the matching hard link passes. | Remove the ownership proof from the fixture state while leaving the pre-existing destination in place. The prewrite guard must fail and its original content must remain. |
| P4 | Sender and receiver run under nice 19 and best-effort I/O priority 7. Receiver writes at most 16 MiB/s using a sleep per write block. Settings chosen for the transfer under dispatch section 4.6 and transfer ruling P4. | Receiver command contains the selected rate and required priorities. | Change the receiver rate argument to `0`. The command guard must fail. |
| P5 | Source, in-memory relay and persisted destination match for every chunk, and the whole-file destination hashes match the build receipt. Resume uses the durable `chunk_verified` events. Transfer ruling P5. | Identical stand-in digests pass. The ledger retains a valid committed chunk across a torn trailing append and no other chunk is certified. | Change one digest in a chunk comparison or final comparison. The comparison must fail in each case. |
| P6 | Pre-run script/plan binding, no remove/move/signal command in the generated remote command, three attempts per chunk. The remote commands and endpoints were statically read before this plan was bound. Transfer ruling P6. | Actual bytes match the recorded expected digest, and the retry bound is printed. | Replace the pre-run script digest with a different value. The binding guard must fail. |

P1 additionally checks the offline ED25519 fingerprint from the existing 243 trust store. Changing the expected fingerprint must fail. The r2 ledger records the host-key ruling digest and preserves the initial token and failed chunk attempt.

R3 enables SSH transport compression and checks the 1,200-second endpoint limit. Altering that endpoint limit must fail. See RELAY_R3_REASON.md and receipts 0051 and 0052.

The live ledger records the plan identifier, both hosts, priorities, configured and observed write rate, chunk and readback digests, connection failures, and whole-file receipts. It treats host-key, authentication, path, ownership, and digest failures as hard stops. Link failures within a chunk can consume at most three attempts across restarts. The anchors stay inside the task directory and share each destination inode. The sender has no writing mode.


