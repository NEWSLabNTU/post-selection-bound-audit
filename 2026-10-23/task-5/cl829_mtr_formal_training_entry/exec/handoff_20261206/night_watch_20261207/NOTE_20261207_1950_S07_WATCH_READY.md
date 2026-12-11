# Note 2026-12-07 19:50 +0800: watch tools for seed 07 (then 08) ready

Written 2026-12-07 19:50:06 +0800 (clock read just before writing). Basis: USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md
(recovery16): after 06 completes, keep polling 07 every 30 minutes.

| File | sha256 | What |
|---|---|---|
| poll_s07_a0001.sh | 56a9043a62ab6bd2e5e455bf0cac78424166d9c1b6fe477edf969e7ce6bff4ac | read-only poll of seed 07 attempt a0001 in driver fr16 |
| judge_poll_r3.py | d3c91f08deac2278ca0478df7ba9d1a249033d021309c0a15cb106849614623b | seed-neutral judge; adds 61 (child starting) |
| poll_loop_r3.sh | 1d49874fe59d5e4a4c821ef5af17ccaf6e107f9d8d0b086e7921baf24669ca68 | as r2, plus exit 62 after MAX_WAIT waiting polls in a row |
| selftest_judge_r3.py | 842c743c5ece2b8444f289664736171534d4ba8670c97bd204cc32919f8af4e9 | 11 cases on copies of a real poll |
| SELFTEST_JUDGE_R3_1.txt | 3ce409473b24989263c9fe96b57aac3868915d04e75bf9b6f9cc18206c7ad41d | RESULT PASS 11/11 |

- The poll differs from poll_s06_a0016.sh in: seed-neutral keys (child_*), seed 07 paths in fr16, the previous seed's
  exit and seed_complete records, whether 08 was launched, the last line of the driver's serial_stdout.txt, and the age of
  the 07 launch record. Reads only; one nvidia-smi query; no writes, no signals.
- Base poll #6315 (19:49:37, real, read-only): judge code 60 (07 not launched, driver alive, no serial exit); driver's last
  line "CL829_NAS_SEED_STARTED 20261006 323250"; GPU1 20936 MiB used, 11215 MiB free.
- Plan: when the a0016 loop (bhxtz6yxh) exits with 40, start
  `bash poll_loop_r3.sh <abs>/poll_s07_a0001.sh 1800 300 120 4`.

## Deviation

- #6315 was sent about 2 min 40 s after #6314 (19:46:56), closer than the ~5 min spacing the user asked for on 12-06.
  Both were single read-only calls.
