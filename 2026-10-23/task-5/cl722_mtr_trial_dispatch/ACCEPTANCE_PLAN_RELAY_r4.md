# CL722 connection-recovery relay acceptance

The named local checker for P1–P6 is `check_relay_r4.py`, SHA-256 `e72ebae64f81f8ef77aab0fa71ee83127d48f10cc9e20c8d676785a4b9888918`. The r4 binding is recorded before the first test. The checked production endpoint and SSH generator are unchanged from relay r3.

| Property | Expected and governing source | Passing fixture | Single-field violation |
|---|---|---|---|
| P1 | Transfer route ruling P1 and host-key ruling. Both bound hosts, strict checking and pre-existing pins. Payload remains in memory on the PC. | Generated source and destination hostnames and the source pin match the bound values. | Replace a hostname with a third host or separately set strict checking to no. |
| P2 | Transfer route ruling P2. Canonical task paths and a fresh readback before resumed receiver writes. | Canonical root and nested ownership paths pass. | Change the root to a noncanonical path that resolves outside the root. |
| P3 | Transfer route ruling P3 and drop ruling §2.1. A pre-existing file needs its original ownership anchor. The 142 destination must keep its inode and include all verified bytes. | Synthetic owned hard link and canonical readback with the original inode. | Change the anchor inode or remove one byte from the certified prefix length. An unowned existing target is also rejected. |
| P4 | Transfer route ruling P4. Reuse the sender and receiver low-priority commands and the 16 MiB/s receiver cap. | Generated receiver command contains the selected rate. | Set the same command's rate to zero. |
| P5 | Transfer route ruling P5 and drop ruling §2.2/.5. Use the original contiguous certified ledger and verify all three chunk hashes and each whole receiver hash. | Known equal digests and exact pre-resumption ledger hash pass. | Change one expected chunk or file digest. |
| P6 | Transfer and drop rulings. Runtime binds script and ruling, records an absolute five-hour deadline and 10/20/40/60-second wait schedule, and retries SSH transport drops. | Correct script digest and classified connection timeout. | Change the script digest, present a host-key failure, or exhaust the overall deadline. |

The drop ruling additionally requires the original Wayformer run identity, PID and running state at every reconnection. The checker mutates each field independently and also verifies the original transfer token. All synthetic cases run locally without connecting to the hosts or reading any training payload. The live readback remains a mandatory guard before any resumed write.
