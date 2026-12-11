> I explicitly approve `a4_raw_replay_readback_20261107_v2` ATTEMPT2 for one readback under final plan SHA-256 `1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f`, bound to ATTEMPT1 final plan SHA-256 `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511`, ATTEMPT1 failure acceptance SHA-256 `efaedef7e54f08a166c7a161bbe888d8a3ad148fce770d7ec4e9a90cddea41f8`, and registered launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`.
>
> read /proc/\<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.
