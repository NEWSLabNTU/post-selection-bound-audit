VERDICT: PASS

## BLOCKING

None. On the four points you asked about:

- **Derivation scope:** the diff for the three shown files matches the derive script exactly: header line, transport block, base path, probe import, WARMERS source. `test_warm_stop_v7.py` is not included, so I could not check it.
- **`load_warmers`:** it cannot widen what may be signalled. The folder and role root must be one of two exact pairs built from the label. The PID and starttime are free values, but the remote side still requires `warm.pid` to match, the exact `timeout … <dir>/warm.sh` cmdline, starttime, uid, and pgrp = session = PID. Malformed JSON fails closed.
- **Leftover 243 assumptions in warm_stop_v7:** two, listed as items 1 and 2 below. Neither affects signalling.
- **Plan safety:** the warmers only read and never signal. The stop tool only touches the verified warmer process group. The 241 selftest pass also confirms UID, `SERVER_PY`, pidfd and the `setsid`/`$!` leader shape on 241.

## NON-BLOCKING

1. **Probe records still come from the 243 folder.** `PROBE_DIR` in warm_stop_v7 and the hard-coded path in d0/v0 `start` both point at `POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES`. The selftest found `w241st_p2` there with the 241 `REMOTE`, so check/stop work. But `start` only checks `verdict == CLEAR`, so any old or 243 label in that folder passes. "Fresh 241 probe" is enforced by the operator, not the code.

2. **Usage text still says `{w0658|w0728}`.** It is printed when a label is unknown or `WARMERS241.json` is missing, which will mislead.

3. **D0 and V0 need different labels.** `WARMERS241.json` and the stop record folder are keyed by label alone. If both warmers share a label, JSON keeps only the last row and the other cannot be stopped by v7. The plan's "`v0 … start ...`" does not say this.

4. **Do not use the legacy `stop` mode of d0/v0_cache_warm.** As I read the quoting, grep receives the literal pattern `d0warm|agents.npy|timeout` in basic-regex mode, so it never matches and `kill` never runs. If it did match, it would send the TERM that v6 removed. warm_stop_v7 is the only stop path.

5. **d0/v0 scripts always exit 0.** `main(*sys.argv[1:])` discards the return code. An autonomous caller must read the printed `exit_code` and the `ps` line.

6. **The plan has no success or abort criterion for the warming itself.** After one or two passes, `passes.log` durations should drop from minutes to seconds and qraw1002's rate should rise. If passes stay long, the warmers are re-reading about 23 GB from a saturated HDD every cycle and are hurting both mainlines; stop them.

7. **The first pass will compete with qraw1002 for the disk.** `ionice` only helps under BFQ/CFQ. Start D0 first, and start V0 after D0's first pass is logged.

8. **Readback sequencing.** Each check and each stop consumes its own probe, at most 15 minutes old and showing the warmer line. That is two probes per readback. If the chain's readback fires automatically at run end, the stops must be done before then or the executor will halt.

9. **Note inaccuracies.**
   - "19 种情况": the selftest code has 35 expectations and the log has 55 steps.
   - "约第 16000 步": 810 steps/h over 16 h is about 13,000 by the note's own figures. The conclusion is unchanged.
   - The label `w241st2`/`_p2` implies an earlier attempt; say what happened to it.

10. **The new code has no test evidence.** The selftest does not exercise `load_warmers` or the probe-line match for a real 241 warmer, and no local `test_warm_stop_v7.py` run is shown.

## Suggested checks

- **Before start:** confirm that `/proc/3901997/maps` references the 241 D0 inputs path, so the warmer warms the files the run actually reads.
- **Before start:** run the derived `test_warm_stop_v7.py` locally.
- **After start:** confirm `passes.log` shows a first pass that is not zero seconds. A zero-second pass would mean `find` matched nothing, for example because of a symlinked root.
- **After start:** run `check` on each warmer and require `IDENTITY_VERIFIED`, as planned. This is the first real test of the probe-line format on 241.