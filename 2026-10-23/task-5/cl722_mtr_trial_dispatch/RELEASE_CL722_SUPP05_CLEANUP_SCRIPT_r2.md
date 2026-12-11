# CL722 supplement 05: release of the deletion script, and gate of the partial delivery (r2; the file without r2 was refused by the commit check and is void)

Tier 3 - if this is wrong, a file other than the two 16 GiB test files (and the emptied Toshiba task folder) is deleted on 241, which cannot be undone; recovered by nothing, so the script below was read line by line.
Action: delete [C01]
Written 2026-11-29 23:14 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_05_20261129.md` [C02]. Owner's approval of the deletion: 22:51 [C03].

## 1 Reviewer's error

Supplement 05 [C04] bound `trial_data.py`, the dataset reader, as its executable. The commit check requires an executable for a delete action, and I named one that does not delete anything. That is a release naming the wrong executable. The executor was right to stop and ask for the binding. This file binds the real script.

## 2 Script read (whole, 184 lines) [C01]

What it deletes:
- `/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin`, then that folder once it is empty;
- `/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin`.
The `/home` folder is kept.

Guards before each deletion, each of which refuses on failure:
- the account is UID 1000090 named thsxw, on host address 10.4.42.241;
- paths are opened component by component without following symlinks;
- the folder is owned by thsxw with mode 0700 and lies on the mount named in the script;
- the file is regular, owned by thsxw, has one link, 17,179,869,184 bytes and the nanosecond modification time of its creation receipt;
- the Toshiba folder holds that file alone;
- everything is re-stated immediately before unlink and before rmdir.

Eight staged items in `/home` are checked before and after, and a change refuses. Free space is reported before and after.

## 3 Released

Run `cleanup_apply_241.sh` with SHA-256 d8d346e735a2f19959f412cd1b8f55f40479493f5d284c5b9d7d095e398d1ad9 [C01] once on 241 through the pinned wrapper. Report its full output, then list both folders and the free space. A refusal is reported, not worked around.

## 4 Gate of the partial delivery

- Accepted: the deletion scope matches the creation receipts.
- Accepted: the 241 GPU 1 check at 22:55 and 23:02 found no thsxw compute process. PID 3236535 (4,408 MiB, started about 22:15 by its elapsed time) had exited by 22:56. Its command line was not captured before it exited, so the T5 line cannot be attributed. No further search is ordered.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\cleanup_apply_241.sh | d8d346e735a2f19959f412cd1b8f55f40479493f5d284c5b9d7d095e398d1ad9
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_05_20261129.md | 272c22a50d6ecf42418d86da829d965edd3eb00214621842ad4f789e0b9acc79
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2251_accept_delete_testfiles_gpu1_process.md | 3 | contains "批准执行方删除它在"
C04 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_05_CLEANUP_AND_GPU1_PROCESS.md | 79b11648da5832ee8ac9762d5e4f5b27abf8d67308ac4136b1c0771aa5b9d9a8
```
