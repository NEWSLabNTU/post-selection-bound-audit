# CL447: ruling on build lanes, and what the relay watch reports from now on

Written 2026-11-22 20:22 (UTC+08:00, clock checked). For the session that delivered `REPORT_CL447_WATCH_20261122_2017.md` (`aa68439d5f2d2e255c775b4477a33f176af340407ac9fc1a212c6a2b7215b039`).

The user sending this note constitutes his approval of sections 1 and 2. No workflow skills, no subagents, no multi-agent orchestration. Check discipline v2 (`T5\cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`, `56103a646fba23d003cac63cf7b83ce38842512e66d43eca26b70478ae8b9c7d`) continues to apply.

What this serves: the 20 training batches must be complete and identity-checked before the three Wayformer seeds start. The build is on the critical path; the relay is not, unless it falls behind the build.

## 0 Gate result

Your report is accepted. The reviewer recomputed the relay table from `cl471_wayformer_training\raw\pipeline_local.log` with its own script: all nine medians and percentages match yours (0012 +48.5%, 0013 +93.1%). Receipts of 0013 and 0014 were read directly: status PASS, receipt SHA equal to the progress line, the four exit codes as you list them, 33,947 = 33,946 + 1 class I and 35,426 with no difference. Not checked by the reviewer: the content of the XCHECK receipts on 243 (only exit code 0 and the `xcheck` step are in the fetched files).

You did not change the lane file and asked instead. That was the right call under rule 9.

## 1 Ruling: keep two lanes

`LANES_V3G` stays at 2. Do not write to it.

Reason. One lane delays batch 0020 by hours. The slower relay costs about 12 minutes per batch (0013: 27.8 min against 15.7 min for 0005), and a relay only delays training if it has not caught up when 0020 passes. Your own data also show the slowdown with one CL447 process running (0012).

Rejected alternative: one lane. It would be justified only if the relay could not keep up with the build, which section 2 now watches for.

## 2 The 30% line no longer triggers a report or a lane change

The 30% line was a promise about a remedy (fewer lanes) that the evidence does not support. Relay speed alone does not change any decision, and at the present pace every batch would cross it: at 20:20 the first 8 full chunks of 0014's relay had a median of 23.45 s (+89%, reviewer's count from the same log).

From now on the watch reports on the relay only in these cases:

1. A batch whose PASS is more than 2 hours old has no `verified` line in the CL471 log. Derivation: with two lanes a batch passes on average about every 2.1 hours (4.2 hours per batch, two lanes); a relay slower than that grows a queue without bound, and only then does the relay delay training.
2. A relay chunk line is not `ok`.

Everything else about the watch is unchanged. Implement this as a new watch file under a new name; keep v5 as it is. This is engineering inside your authority; record it afterwards.

Keep computing the per-batch relay table. It goes into the 20-batch report as a description, with no reading attached.

## 3 On the cause

Your report infers the network path. Your own column `rho_c` (rank correlation between a chunk's seconds and its compressed size) is 0.07 for 0012 and 0.15 for 0013, about the same as for the fast batches; by the script's own header a link-bound relay would follow the compressed size. So the cause is not established. Do not investigate it further: it is not on the critical path unless case 1 of section 2 occurs. In the 20-batch report write "cause not established" and list what was observed.

## 4 Boundaries

- The relay belongs to the session doing CL471. Do not touch its processes or files; read its log only.
- No change to drivers, checkers, configs or thresholds of the build.
- If case 1 or 2 occurs: report it. The build keeps running; do not change lanes on your own.
- Report as before when 0015 and 0016 pass, and deliver the 20-batch report after 0020.
