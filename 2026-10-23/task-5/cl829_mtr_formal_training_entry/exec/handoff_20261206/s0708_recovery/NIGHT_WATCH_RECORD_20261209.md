# MTR WOMD 07 overnight monitor | 2026-12-09 Taipei

- #6650 at 21:49:44: started read-only polling inside 241 tmux, no change to the a0005 training process.
- #6651 at 21:54:51: real prior timeout evidence and archived epoch 28 checkpoint, step 53228, reproduced the stage and launch rendering with no launch.
- Owner authorized one CUDA launch-timeout-only continuation for seed 07 tonight and extended cutoff to 10:00 Taipei.
- #6652 at 21:59:53: tmux session mtr07_night_1209, window until10, live pane %1 only; 600-second polling and once gate active through Dec 10 10:00 Taipei. First live read: a0005 epoch 29 batch 2736, step 53912; driver and child alive, no 08 and no once.claim. No training modified. New survey logs: night_until10.log, resume_once.log (on qualifying stop), watch.log (old window).
- The launch is from the latest fully verified prior checkpoint only, matching seed and scientific binding, with one exclusive claim, original GPU1 admission, and no seed 08. Independent of the user's VPN; remote readback requires 241 connectivity.

## 23:12 Taipei readback (#6655)
- a0005 exited 23:03:47 at epoch 30 batch 1983, step 55625. Latest completed checkpoint was epoch 29 step 55129.
- Active server-side watcher detected the failure at 23:09:53 and claimed its one attempt. a0006 submitted at 23:10:02 from the complete checkpoint. Driver 3651970 and child 3652291 were alive at 23:12:18. No step log yet, no seed 08; no manual intervention.
- Tonight’s launch authorization is consumed; future checks are read-only. First-batch recheck scheduled 23:24:30 Taipei, with morning readback unchanged.

## Additional owner-approved one-shot, verified 23:22 Taipei (#6657)
- a0006 first step epoch 30 batch 0 step 55129; binding and epoch-29 RNG restoration verified, latest step 55243 batch 457. Neither training nor seed 08 was changed.
- New tmux window extra10, pane %2 PID 4120793 alive. First poll reported ACTIVE/untouched. Extra claim absent. Original claim remains consumed; previous watcher cannot submit again.
- Extra watch polls every 600 seconds through 2026-12-10 10:00 Taipei. A future a0007 is limited to the same CUDA-launch-timeout case, verified checkpoint, GPU1 with at least 22528 MiB free, and an exclusive extra claim. No 08 and no further overnight automatic launch. New watcher writes night_extra_until10.log, resume_extra_once.log and once_extra.claim. Morning readback updated.
