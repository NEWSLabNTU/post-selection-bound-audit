# CL722 relay revision 2 reason

The first relay stopped on the 243 host-key check because its explicit per-wrapper trust path was absent. The approved offline diagnostic found the pre-existing 243 ED25519 pin in the standard user trust store. The new script reads that store, checks the pinned fingerprint, uses ED25519 with strict host verification, and disables trust-store updates. It retains the original two hosts, receiver build, paths, pacing, I/O priority, chunk checks and retry count.

The appended authorization record must bind the host-key ruling, the new relay script, the unchanged endpoint and acceptance plan, and the exact stopped ledger. The existing token and empty hard-link-owned destination remain the proof of ownership. An additional stop after this authorization is never lifted by this revision.
