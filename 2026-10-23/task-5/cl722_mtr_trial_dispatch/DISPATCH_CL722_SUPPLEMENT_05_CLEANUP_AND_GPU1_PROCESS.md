# CL722 supplement 05: delete the two 16 GiB test files on 241, read-only identification of the thsxw process on 241 GPU 1

Tier 3 - if this is wrong, a file other than our own test files is deleted on 241, which cannot be undone; recovered by nothing, so the scope below is exact and checked before each deletion.
Action: delete [C01]
Written 2026-11-29 22:52 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_04_20261129.md` [C02]. Ordered by the owner at 22:51 [C03].

## 1 Deletion, exact scope

1. Delete `/mnt/toshiba/allen0814/cl722_supp04_20261129/` with everything in it. It holds your private child and the 16 GiB test file, and nothing of ours is needed there. Nothing else under `/mnt/toshiba/allen0814/` is touched.
2. In `/home/thsxw/cl722_supp04_20261129/`, delete the file `direct_io_random16g.bin` alone.
   - Keep `sample1024/`, the built CUDA operators and the staged short-measurement requests: the owner's approval covers the test files, and these are needed for the pending 241 training-speed measurement.
   - I read "只删这两个自建目录" as limiting the scope to these two folders; the owner may say otherwise.
3. Before each deletion, list the exact paths with owner, size and modification time, and confirm the following. Delete by exact path, with no wildcard outside these folders.
   - Every path lies inside one of the two folders above.
   - Every path was created by you in supplement 04, matched against your supplement 04 receipts.
   - Any path that fails either check is not deleted and is reported.
4. After deletion, list both folders again and report free space on both disks.

## 2 Read-only: the thsxw process on 241 GPU 1

For every thsxw process with a compute context on 241 GPU 1, report its PID, start time (`ps -o lstart`), elapsed time, full command line, working directory and parent chain, and the GPU memory it holds. Then name the T5 line it belongs to by matching its paths or script names against task folders on the PC; report the match and its evidence. No signal, no change.

## 3 Recorded for later

If WOMD trains on 241, the short determinism acceptance segment for WOMD runs on 241 [C03].

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2251_accept_delete_testfiles_gpu1_process.md | 3 | contains "批准执行方删除它在"
```
