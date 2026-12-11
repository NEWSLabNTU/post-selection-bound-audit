> I explicitly approve `a4_raw_replay_readback_20261107_v2` ATTEMPT1 for one readback under final plan SHA-256 `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511`, bound to launch acceptance SHA-256 `c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551`, launch receipt SHA-256 `e372cbc083d2870090b63ad6e6dd10640aa80976bea83cfd8b067e22626ee4ec`, launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`, and Claude launch review SHA-256 `f048d52dad25963c72b3bafb25f4e11b2e6db582508e0441e21fecd3f56301da`.
>
> read /proc/\<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.
