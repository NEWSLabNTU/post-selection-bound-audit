# If the a0013 poll loop exits with judge code 10 (seed 06 stopped again): resume as a0014

Written 2026-12-07 ~04:10 +0800 for the night watch (user 01:45: "如果06停下来了你就赶快让它续泡"). Same steps as
a0013 (LAUNCH_RECORD_20261207_0351_A0013.md); all commands from handoff_20261206 unless noted; ssh via
`PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script FILE --timeout S`
from T5, then read the printed `[ssh_log] #N` before opening N_*.

1. Send probe_a0013_exit_readback.sh (timeout 180) -> #P.
2. `python -B facts13_from_probe.py --probe-call P --attempt 13 --pids 3796517,3796522 --resume-epoch 30 --out night_watch_20261207/FACTS14_P.json`
   - If it fails because completed epoch is still 30 (a0013 died inside epoch 31), stop: that case is not covered by
     these generators (the resume point would stay a0012 epoch 30). Report and ask.
3. `python -B make_recovery_next.py prepare 13 6214 night_watch_20261207/FACTS14_P.json` -> recovery14; read PREPARE_DIFF.txt.
4. Check GPU1 free memory >= 22528 MiB in the probe (co-tenants allowed, SESSION_AUTHORITY line 18; GPU0 if GPU1 lacks memory
   needs the driver GPU line changed - stop and think).
5. Send recovery14/stage_and_prepare14.sh (timeout 600) -> #G.
6. `python -B check_prepared_next.py files 14 6214 G > recovery14/CHECK_PREPARED14_1.txt` and
   `python -B check_prepared_next.py roots 14 6214 G > recovery14/CHECK_PREPARED14_ROOTS_1.txt`.
7. `python -B make_recovery_next.py launch 13 6214 recovery14/observed/G/TARGET_NAS_PARSE_RECEIPT.json recovery14/observed/G/MTR_WOMD_S20261006_NAS.json`
8. WALK_RESUME14.md from recovery13/WALK_RESUME13.md ({{NOW}} title, "seventh", a0013 facts, new digests); hash, then
   gate_all.py with --expect-sha in a separate call.
9. Send recovery14/launch_verify14.sh (timeout 1500) -> #L. `python -B read_readback_next.py 14 L > recovery14/READBACK14_1.txt`.
10. LAUNCH_RECORD in recovery14; pointer NOT updated without the user's yes.
11. `python -I -S -B night_watch_20261207/make_poll_script.py 14`, restart poll_loop.sh in the background (1800 1800 N).

Tests behind these tools: SELFTEST_RECOVERY_NEXT_1.txt (reproduces production recovery13 byte for byte, PASS 2/2),
DRYTEST_RECOVERY_NEXT14_1.txt (13 -> 14 with synthetic epoch-33 facts, PASS), SELFTEST_CHECK_TOOLS_NEXT_1.txt (PASS 4/4).
