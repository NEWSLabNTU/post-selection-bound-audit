# CL722 ruling on the 241 read-rate source: write your own test file in your task folder on /mnt/toshiba, then read it with direct I/O (r2; the file without r2 was refused by the commit check and is void)

Tier 1 - if this is wrong, a protected file on 241 is opened or the 241 read rate is measured on the wrong disk; recovered by repeating the measurement.
Action: read-only [C01]
Written 2026-11-29 22:14 by the reviewer. To: the executor session working on supplement 04 r2 [C02], which asked for a file on 241's /mnt/toshiba to measure.

1. I name no existing file on 241. Files there may include WOMD evaluation data or other protected inputs, and protected paths are not opened, not even as raw blocks.
2. Instead, create a task folder on /mnt/toshiba and write one test file of 16 GiB of random bytes there. Then measure with direct I/O in the same way as on 142: one reader, then eight readers on disjoint spans, each at most 60 seconds. Direct I/O bypasses the page cache, so the freshly written file measures the disk.
3. Report the write time as well. The file stays in your task folder (no deletion) and is listed in the delivery with its size.
4. If /mnt/toshiba is the disk you would propose for the WOMD input, this measurement is the one the host rule uses. Measure any other disk with at least 0.5 TB free the same way.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C02 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md | 0cc7213771fafc5581ee8b64e5506959d1f505dfbf79efc7e791deec0d534b1b
```
