# Local monitoring handover acceptance plan

Evidence acquisition used the exact bound files, current chat excerpts and the immediate record directory named in the dispatch. The check below replays stored evidence and changes individual fixture fields in memory. It imports neither watcher, makes no server connection, and runs no workload.

Checker `check_coverage.py` SHA-256 `d67decd10147d8059665c3f73389df886d132a083bd6ccedeffda99a2b410b19`. Local snapshot `records/local_snapshot.json` SHA-256 `97fc9d91439a8d7a0f1c3e51fce376cef2a8143cd7c3add01bb3c72d764703df`. Own-chat excerpts `records/chat_scope.json` SHA-256 `c0d3a30f09077f4401bf9a1d5ab4d66ddc7bb9fd064ed0cc6a8720d75ff2a750`.

| Property | Expected and source | Stored case that passes | Single change that must fail |
| --- | --- | --- | --- |
| Correct production watcher | The installation and launch evidence named by dispatch C07 bind v5r3, `ctl/watch5` and one PID/birth. | #2926, #2936, #2937 agree for the watcher. | Change only the #2937 watcher executable to the watch4 path. |
| Correct production run | Dispatch C07/C08 and the C09 reader bind the M_X v3 name and native ID. | The paired observations match run identity, and their steps advance. | Change only the run name to v2. |
| Transport status is separate from wrapper result | The C03 classifier distinguishes a wrapper return from a recorded SSH trailer. | Stored event 3 records wrapper `0` and SSH `255`. | Remove only the SSH status. The actual latest closed attempt provides the missing-status observation. |
| Routed notice is separate from a saved event | The dispatch requires an actionable human route. The current chat alert binds channel, recipient and message item. | The saved own-chat alert for events 3–4 is addressed to the owner. Human acknowledgement is absent. | Remove only the recipient. A saved event alone still lacks the route. |
| Local staleness is separate from process or remote state | C03 and C05 give `3 × 300 + 180 = 1,080 s`; the mark describes local completion. | The historical event and last mark pairs close to the named run and hashes. | A mark without its paired tick provides no closed observation. No PID or remote-health judgment is inferred from its age. |
| Legacy and production duties remain distinct | C02, C03, C04, C07–C09 define the named paths and timers. | Static source checks and the historical waiter trace bind watch4, watch5, cursor, and the distinct alert records. | A watch4 record cannot satisfy the watcher check. A completed waiter receipt cannot prove an active consumer. |
