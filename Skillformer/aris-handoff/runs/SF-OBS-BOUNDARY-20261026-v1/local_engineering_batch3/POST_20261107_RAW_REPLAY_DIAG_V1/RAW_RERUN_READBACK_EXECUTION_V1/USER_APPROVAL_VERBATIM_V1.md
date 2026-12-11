I explicitly approve `a4_raw_readback_20261107_v1` ATTEMPT1 for one readback under final plan SHA-256 `615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489`, bound to registered launch acceptance SHA-256 `1e6b7d3d454821f5172609ee042c3f7c20f3951a38e5839c2ffffb1707a57490`, final launch plan SHA-256 `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b`, launch receipt SHA-256 `59c752e000df186b2c978d2e5bc477828b314dd414e6d56c8a2f8b10a652c0ed`, launch marker `a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b`, and Claude launch approval review SHA-256 `7ba095b1feaae587049631c7a53159d1d591e4d7040435f3023ce4c83ad7f447`. No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect.

read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes

retain only pid, comm, ppid and starttime for unknown processes

read training/gradient_norm_zeroed.jsonl as optional raw evidence within the approved output and readback caps

R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.
