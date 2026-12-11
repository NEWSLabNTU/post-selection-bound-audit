# CL722 gate of supplement 04, and the decisions by the pre-stated rules: MTR map scheme 乙 stored lzf; WOMD built on 241; WOMD training host held for one measurement

Tier 1 - if this is wrong, MTR inputs are built in the wrong scheme or place; recovered before any training, at the cost of a rebuild.
Action: none
Written 2026-11-29 22:35 by the reviewer. Delivery [C01]. Rules: the schedule's map-scheme threshold [C02] and the owner's host rule of 21:52 [C03]. Estimates below come from my script.

## 1 Gate

Read whole (body). Checked against the delivery's own figures:
- 768 lzf: 430,971 B per record, 431,518 B with the manifest, ratio 4.54.
- 256 lzf: 208,177 B per record.
- Eight-worker decode on 142: 357.5 samples/s, 2.80 ms per sample.
- PC relay with four streams: 15.08 MB/s, with no change in the formal run's step time (0.393 s before and during).
- Direct routes 243→142 and 241→142: TCP timeout.
- 241 eight-reader rates: /home 108.47 MB/s, toshiba 184.28 MB/s.
- One WOMD shard built on 241: 42.97 s, 4,728 records against 4,722 manifest rows.
- WOMD noise controls: 36,420,498 forwards per seed, equal to my count [C04].

Open, as the delivery says: 241 training step time (both cards were occupied by other processes at 22:28-22:30), and a decode measurement through direct I/O.

Two incidents:
- The toshiba test file was written into `/mnt/toshiba/allen0814`, another user's group-writable folder. The relayed instruction asked for a folder thsxw can write, with a thsxw-owned folder as the example. Taking another user's folder was not intended. The 16 GiB file is still there. Whether to tell that user or ask for its removal is the owner's call. Toshiba is not used for our inputs unless an admin gives us a folder of our own.
- A thsxw process holds 4,408 MiB on 241 GPU 1 (PID 793103 at 21:57, PID 3236535 at 22:22). This file does not say which line it belongs to; I did not check.

## 2 Map scheme: 乙, stored lzf (rule met)

Rule: 乙 if its compressed size is at most 0.87 MB per sample and decoding keeps up with 10.6 ms per sample [C02]. Measured: 0.432 MB with the manifest, and 2.80 ms per sample with eight workers.

Disk side with page cache bypassed, from supplement 03: two concurrent 乙 trainings need about 82 MB/s, under the 165 MB/s of eight readers on /tmp3.

So 乙: 768 polylines, micro-batch 64 with accumulation 4, expandable segments, inputs stored lzf by the Wayformer repack method.

Consequences (estimates):
- nuPlan input about 305 GB, about 5.6 h through the relay at 15 MB/s.
- Training is no longer bound by the disk: per seed about 83 h on nuPlan and 57 h on WOMD (A100 instance, compute-bound), 420 card-hours for 3 seeds x 2 datasets.

The decode figure was taken with the subset in the page cache. A direct-I/O decode is not possible through h5py, so the disk side rests on the supplement 03 rates.

## 3 WOMD: build on 241; training host held for the 241 step time

Owner's rule: the option whose build-plus-training completion date is earlier [C03].

- **Build side, decided: 241.**
  - 241 holds the converted scenes, and the one-shard build took 43 s. 100 shards take about 72 min in one process; the lzf repack takes about 5 h in one worker, parallelisable.
  - The 243 option first needs the training shards copied out and then a build at the 243 pilot rate (about 27 h in one process).
  - The evaluation input on WOMD is built on 241 in any case [C03].
  - Write target: our own folder on 241 /home (4.33 TB free, eight readers 108 MB/s). Each 乙 training needs about 41 MB/s.
- **Training side, open.**
  - The 241 option's date needs the 5090 step time, which was not measured, and a free 241 card. Both cards were held at 22:30, one of them by another user's processes.
  - The 142 option is computable: compressed WOMD moves to 142 in about 4 h through the relay, and trains on 142 after or beside nuPlan.
  - Next step: run the staged 241 short measurement (already built and bound) as soon as a 241 card is free. I then compute both dates by the rule.
  - If no 241 card is free by the time the WOMD input is complete, WOMD trains on 142.

## 4 What follows (no dispatch in this file)

1. nuPlan MTR build on 243, 20 batches, 乙, then lzf, then relay to 142.
2. WOMD MTR build on 241 (training and evaluation inputs), 乙, then lzf.
3. The 241 short measurement when a card is free.
4. Before the formal MTR training: the training dispatch, the LambdaLR adapter disclosure, and the pre-launch WALK and EVIDENCE.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C02 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 5 | contains "WOMD 放哪台机器，按“建好加训完的日期哪边早”来定"
C04 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_02_WOMD_NOISE_CONTROLS.md | 2d17a0b3e2d82a9926f1128e8d6eeeb8016c65bb2f9416a5b9c349c895cc7b35
```
