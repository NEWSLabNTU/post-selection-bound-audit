# Network back; 07 still training; its batch rate (record, 2026-12-07 22:2x)

- User 22:1x "看看现在通了吗？" → one read-only poll #6341, 22:19:44, rc 0 (request_sha256 56a9043a… = poll_s07_a0001.sh).
  (#6339 and #6340 are other sessions' calls; not opened.)
- 07 a0001 at 22:19:48: child alive, driver alive, epoch 1 batch 3129, global_step 782, step age 2 s, lineage only
  run_start (no checkpoint yet), serial_exit absent, 08 not launched. GPU1 23803 MiB used / 8347 free / 98 %;
  GPU0 12253 used / 100 %.
- No interruption during the 21:39–22:19 gap (same child, step count advanced).
- Rate from the two polls: (3129 − 286) batches / (14:19:48.713 − 13:20:08.878 UTC = 3579.8 s) = 0.794 batch/s;
  (782 − 71) steps / 3579.8 s = 0.199 optimizer steps/s (4 batches per step).
- For comparison, seed 06 a0016 between #6319 (20:06:46, step 74457) and its end at step 76040 (exit 21:14:03,
  including the last epoch's publication): 1583 steps in about 4037 s = 0.39 steps/s. 07 is running at about half that.
  Symptom only. Plausible explanation, not established: the other account's GPU1 job (3178547, started 21:15:29,
  #6337) shares the card from 07's start (GPU1 utilisation 98–100 % in every reading since).
- Epoch length: about 7602–7604 batches (06: 1901 steps per epoch, 4 batches per step). At 0.794 batch/s the rest of
  epoch 1 (~4475 batches) takes ~94 min → epoch 1 training ends around 23:5x, then publication and NAS archive.
  Estimate; holds only if the rate stays as measured.
- Poll loop r3 restarted as bootecte4 (`… 1800 1800 120 4`, first poll about 22:50).
