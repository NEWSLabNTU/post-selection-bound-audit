# Event 2026-12-07 21:07 +0800: 241 unreachable again; a0016 poll loop ended (code 20)

Recorded 2026-12-07 21:08 +0800 (clock read 21:07:46 in the preceding call).

- Poll 14 (#6324, 20:36:49 to 20:37:05) and poll 15 (#6328, 21:07) of the a0016 loop (bhxtz6yxh) both ended rc 255,
  stderr "ssh: connect to host 10.4.42.241 port 22: Connection timed out". The loop exited with code 20 after two failed
  polls in a row (POLL_LOG.txt). #6325 to #6327 are other sessions' calls; not opened.
- `rasdial` at 21:07:46: NEWSLAB215 and NEWSLAB442 both connected. The link has not dropped, so no reconnect
  (SESSION_AUTHORITY line 9 allows one only when it drops; NEWSLAB215 is never touched).
- Last good reading: poll 13 (#6319, 20:06:46): a0016 epoch 40, batch 1272, global step 74457, driver and child alive.
  Epoch 40 ends at global step 76040; at the pace seen since 13:50 that is near 21:20, if nothing stops it. Whether 06
  finished and whether the driver started 07 is not known.
- As on the morning of 12-07 (EVENT_20261207_0600_POLL_STOPPED.md) and per the user's rule ("网络还没通就先不要多次
  尝试了吧，以免触发防火墙"): no further polls or reconnects until the user says the network is back. Then one
  read-only poll with poll_s07_a0001.sh (it also shows 06's exit and seed_complete records), and the 07 loop.
- Offline meanwhile: the seed-07/08 recovery path (handoff_20261206/s0708_recovery), as the user asked at 21:0x.
