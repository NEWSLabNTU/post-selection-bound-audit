# CL722 relay r4 continuation reason

The bound ledger stopped after three destination connection failures at byte 13,153,337,344. The new drop ruling permits repeated transport reconnections within a recorded total wall limit. The continuation keeps the same two endpoints, ownership token, complete 256 MiB chunk records, pinned SSH keys, SSH compression, receiver pacing, and per-chunk and whole-file digest rules. It uses the earlier r3 endpoint command generator and receiver code unchanged.

The preflight readback is repeated before every reconnection can write. It binds the Wayformer run to `formal-s20261008-v1`, PID 1040823, `running` on GPU 1, and binds the original 142 destination and anchor to inode 67174762. The physical file must contain at least its certified prefix, and only the first uncertified chunk can be rewritten.

The continuation budget is five hours from its recorded controller start. The previous observed 2.03 MiB/s leaves about 2 hours 20 minutes of stream time. The balance covers whole-file readback, variability and connectivity interruptions. Transient SSH errors use 10-, 20-, 40- and then 60-second backoff. A fixed absolute deadline applies to every active call and survives a local restart. A host identity error, invalid readback, digest mismatch, or elapsed deadline remains terminal.
