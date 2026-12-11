#!/usr/bin/env python3
"""CL992-S3 phase B: stand-in rehearsal of plan r4 with its supplement A (ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md) on the PC.

r4a: a copy of rehearse_s3_r4.py (023a777b..., which stays as delivered) for the reviewer's record 033e4d7f (prep 04
review 02) on the owner's ruling of 2026-12-06: during phase B the CL807 commit rate is recorded and does not act.  It
reruns every r4 case against the amended files (s3_throttle_r4a.py, s3_controller_wf_r4a.py, s3checks_r4a.py for P12;
P10 stays on s3checks_r3.py, which deploy 2 sends for s3_read_all_r2.sh), with the satisfying outcomes that the ruling
changes (listed in the supplement before the run, and marked 'r4a:' below), and adds the cases of the review's
section 2 (RO-*, P12-RO-*) and of the deploy-2 form without a here-document (DEPLOY2-*).  Cases named '-r4files' run
the r4 files on the same stand-in: they show that the check of the case before them fails on code that acts on the
CL807 rate.  Each case is written below before the run with its row, its kind, the injected field / fault category
for a must-fail, and the outcome that satisfies it.  Stand-ins under phase_b/rehearsal_r4a/ (must not exist yet);
outputs under phase_b/records/rehearsal_r4a_out/; summary phase_b/records/REHEARSAL_S3_r4a.txt.
Run:  python -I -B rehearse_s3_r4a.py <phase_b dir>
"""
import hashlib, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

PB = Path(sys.argv[1]).resolve()
S = PB / 'scripts'
SC, TH, CTL = S / 's3checks_r4a.py', S / 's3_throttle_r4a.py', S / 's3_controller_wf_r4a.py'
SC3, TH4, CTL4 = S / 's3checks_r3.py', S / 's3_throttle_r4.py', S / 's3_controller_wf_r4.py'
TH3 = S / 's3_throttle_r3.py'
DEPLOY_BUILDER = S / 'make_deploy_142_r4a.py'
BASH = Path(r'C:\Program Files\Git\usr\bin\bash.exe')
RH, OUTD = PB / 'rehearsal_r4a', PB / 'records' / 'rehearsal_r4a_out'
RH.mkdir(exist_ok=False)
OUTD.mkdir(exist_ok=False)
PY = sys.executable
LINES = dict(tmp3_line=510000000000, mem_reserve=90000000000)
OK_RES = dict(tmp3_avail=2600000000000, mem_avail=450000000000)
R2_PATTERN = r'(s0?7|20261007|s0?8|20261008)'
P07, P08 = 'production_s20261007_r1', 'production_s20261008_r1'
SHARD_ARGV = ['/home/thsxw/cl464/venv310/bin/python', 'run_cl807_s07_r1.py', 'cpu-shard', '--shard', '3', '--of', '8']
MINC = 10  # stand-in min_commits; the 142 value is set in the plan r4 supplement A (it decides only whether a rate is recorded)
results = []

# id, row, kind, injected field / category, satisfied when   (written before the run)
CASES = [
    ('S1-mtr-pass', 'P12/S1', 'must-pass', '-', 'action CONTINUE'),
    ('S1-mtr-fail-supply20', 'P12/S1', 'must-fail', 'supply wait raised so the step interval is +20%, batch_s unchanged / MTR slowdown', 'action REDUCE and median batch_s within 1% of the baseline hour'),
    ('S1-mtr-lapse', 'P12/S1', 'info', 'run_end_record.json present / MTR ended', 'active false, action CONTINUE'),
    ('S1-mtr-nobase', 'P12/S1', 'must-fail', 'MTR active, no baseline / missing baseline', 'action STOP_NO_BASELINE'),
    ('S1-cl807-pass', 'P12/S1', 'must-pass', 'share N1_a0_R 90 min old at 100/h, baseline 100', 'rate 100 (+-0.5), action CONTINUE'),
    ('S1-cl807-fail-rate20', 'P12/S1, RO1', 'must-pass (r4a; r4: must-fail)', 'share 90 min old at 80/h, baseline 100, nothing else breaching', 'r4a: rate 80 (+-0.5), baseline 100, action CONTINUE'),
    ('S1-cl807-hold', 'P12/S1, RO1, RO2', 'must-pass (r4a; r4: must-fail)', 'committed windows under production_s20261007_r1, no baseline file, nothing else breaching', 'r4a: active true, rate and baseline fields present, baseline null, action CONTINUE'),
    ('S1-cl807-absent', 'P12/S1', 'info', 'no seed-07/08 production root / object absent', 'active false, action CONTINUE'),
    ('S1-name-rule-r4', 'P12/S1', 'must-pass and must-fail', 'share N2_a1_S (must be entered), share N3_a0_s and a *truth* window pair (must not be)', 'N2_a1_S 5 windows, N3_a0_s absent (share folders hidden 1), N1_a0_R 10 windows, no truth in the output'),
    ('S1-s06-baseline', 'P12/S1', 'must-pass', 'one resumed share in the stand-in / resumed share left out', 'kind N1|v2 rows/s = 2.0 and pooled windows/hour = 60.0, both from the non-resumed share only'),
    ('S1-pattern-gate-roots', 'P12/S2-02', 'must-pass', '-', 'gate, shard-test and prep roots of seeds 07/08 present: seed folders empty, active false, action CONTINUE'),
    ('S1-pattern-r2-defect', 'P12/S2-02', 'info', 'the r2 default pattern on the same tree / gate roots taken for production', 'seed folders not empty; r4 F1: active false and action CONTINUE (r3 gave HOLD)'),
    ('F1-root-empty', 'F1', 'must-fail', 'production root with an empty share folder and an unpaired .json, no baseline / production root without a committed window', 'active false, action CONTINUE (not HOLD)'),
    ('F1-first-commit', 'F1, RO1', 'must-pass', 'the same tree plus one committed window pair', 'r4a: active true, baseline null, action CONTINUE'),
    ('F2-ended', 'F2', 'must-fail', 'launch.json and exit.txt present, exit.txt newer than the last commit (74 min ago), baseline set / production ended', 'ended true, active false, action CONTINUE (not REDUCE)'),
    ('F2-ended-ems', 'F2', 'must-fail', 'as F2-ended with manifest/EXECUTION_COMPLETED.json only', 'ended true, active false, action CONTINUE'),
    ('F2-resumed', 'F2/X5, RO1', 'must-pass', 'exit.txt older than later commits of a resumed attempt, current share at 80/h', 'r4a: ended false, active true, rate 80 (+-0.5), action CONTINUE'),
    ('F2-other-seed', 'F2/X4, RO1', 'must-pass', 'seed 07 ended with a baseline; seed 08 commits, no seed-08 baseline file', 'r4a: active seeds = [08], baseline null, action CONTINUE'),
    ('F2-r3-defect', 'F2', 'info', 'the r3 reader on the F2-ended tree', 'r3: active true (launch.json), trailing count 0, action REDUCE (the defect r4 removes)'),
    ('F5-young-pace', 'F5', 'must-fail', 'share whose first commit was 30 min before the reading, at 100/h, baseline 100 / share start', 'rate 100 (+-0.5), action CONTINUE (not REDUCE)'),
    ('F5-boundary', 'F5', 'must-fail', 'reading 10 min after the last commit of a share that ran 80 min at 100/h, next share not started / between shares', 'rate 100 (+-0.5), action CONTINUE (not REDUCE)'),
    ('F5-young-slow', 'F5, RO1', 'must-pass', 'share 30 min old at 80/h, baseline 100', 'r4a: rate 80 (+-0.5), action CONTINUE'),
    ('F5-few', 'F5', 'must-pass', 'share with 4 commits, min_commits 10', 'rate None, commits_in_window 4, action CONTINUE'),
    ('F5-next-share', 'F5', 'must-pass', 'F5-boundary plus the next share with one commit 5 s ago', 'current share N1_a1_R, rate None, action CONTINUE'),
    ('F5-r3-defect', 'F5', 'info', 'the r3 reader on the F5-young-pace tree', 'r3: trailing count 50 < 90, action REDUCE (the defect r4 removes)'),
]
GATE_MTRB = [
    ('GATE-none', 'G1', 'must-pass', '-', 'running false'),
    ('GATE-shard', 'G1', 'must-fail', 'one python process with the cpu-shard operation / gate shard running', 'running true, its pid listed'),
    ('GATE-shard-opt', 'G1', 'must-fail', 'one python process with --op=cpu-shard / gate shard running', 'running true'),
    ('GATE-single', 'G2', 'must-pass', 'single-process gate (operation cpu) / supplement 02 section 1 item 3', 'running false'),
    ('GATE-grep', 'G1', 'must-pass', 'grep, awk and bash -c processes naming cpu-shard / not a shard', 'running false'),
    ('MTRB-after', 'G3', 'must-pass', '-', 'exit 0, hour ends at the last end_s, use_b0 false, median 0.84, six prior hours'),
    ('MTRB-b0', 'G3', 'must-fail', 'the seed-07 gate ended 20 min before / no clean hour after the gate', 'exit 0, hour ends at the gate start, use_b0 true, median 0.83'),
    ('MTRB-running', 'G3', 'must-fail', 'a shard without end / gate running', 'exit 3, status GATE_RUNNING'),
    ('MTRB-two', 'G3', 'must-pass', 'seed-08 gate after a 1.5 h gap / later clean hour', 'exit 0, hour ends at the seed-08 gate start, use_b0 false, median 0.84'),
    ('MTRB-iso', 'G3', 'must-pass', 'the MTRB-after times given as ISO 8601 with +08:00', 'exit 0, same hour end as MTRB-after'),
    ('MTRB-naive', 'G3', 'must-fail', 'a time without offset / ambiguous clock', 'exit not 0, no hour chosen'),
]
CTL_CASES = [
    ('CTL-pass', 'P12/step 6', 'must-pass', '-', 'exit 0, 6 of 6 DONE, 00008 alone first, determinism gate PASS before the second start'),
    ('CTL-fail-reduce', 'P12/step 6', 'must-fail', 'MTR interval +20% at every check, no gate / breach windows', 'stop PAUSED_AT_ZERO, REDUCE logged, fewer than 6 DONE'),
    ('P12-audit-pass', 'P12', 'must-pass', '-', 'exit 0 on the r4 throttle log of CTL-fail-reduce with its gate scan log (rows carry mtr_exempt, gate_window, mtr_compare)'),
    ('P12-audit-fail-action', 'P12', 'must-fail', 'one REDUCE row of that log rewritten as CONTINUE / action not taken', 'exit 3'),
    ('CTL-fail-shard', 'P6/step 6', 'must-fail', 'writer run of the third shard exits 1 / writer failure', 'stop STOP_SHARD, no start after the failure'),
    ('CTL-fail-partial', 'X3/step 6', 'must-fail', 'run directory without pilot_result.json / partial root', 'stop STOP_PARTIAL_ROOT, no start'),
    ('CTL-recover', 'X3/step 6', 'must-pass', 'finished run without DONE.json / controller gone', 'recovered_done logged, exit 0'),
    ('CTL-fail-determinism', 'P7/step 6', 'must-fail', 'one byte of copy a 0.h5 differs / write determinism', 'stop STOP_DETERMINISM_FULL, only 00008 started'),
    ('CTL-fail-space', 'P12/step 6', 'must-fail', '/tmp3 avail below the line / disk line', 'stop STOP_PAUSE_NOT_RESTORED, no start'),
    ('CTL-fail-nobase', 'P12/step 6', 'must-fail', 'baselines file without MTR / missing baseline', 'stop STOP_NO_BASELINE, no start'),
    ('CTL-hold-cl807', 'P12/step 6, RO1, RO2', 'must-pass (r4a; r4: must-fail then pass)', 'committed windows under production_s20261007_r1, no baseline file written at any time', 'r4a: exit 0, 6 DONE, n_final 2, no HOLD_CL807_BASELINE logged; every row action CONTINUE with cl807 active true, baseline null'),
    ('CTL-gate-roots', 'P12/S2-02', 'must-pass', 'seed-07/08 gate, shard-test and prep roots present, no gate process', 'exit 0, 6 DONE, no HOLD_CL807_BASELINE logged'),
    ('CTL-F1-root-empty', 'F1/step 6', 'must-fail', 'production root without a committed window, no baseline / production root alone', 'exit 0, 6 DONE, no HOLD_CL807_BASELINE logged'),
    ('CTL-F2-ended', 'F2/step 6', 'must-fail', 'production ended (exit.txt newer than the last commit 74 min ago), baseline set / ended production', 'exit 0, 6 DONE, no REDUCE logged'),
    ('CTL-F5-young', 'F5/step 6', 'must-fail', 'share 30 min old at the baseline pace, baseline set / share start', 'exit 0, 6 DONE, no REDUCE logged, every row compares a rate'),
    ('CTL-hold-gate', 'G1/step 6', 'must-fail then pass', 'a gate shard process at start, removed after 4 s / gate shard running', 'no start while it runs, HOLD_CL807_GATE then CL807_GATE_CLEAR logged; exit 0 with 6 DONE'),
    ('CTL-gate-midrun', 'G1/step 6', 'must-fail then pass', 'a gate shard appears while two roots run, removed after 5 s / gate shard running', 'no start while it runs, the running roots finish during it; exit 0 with 6 DONE'),
    ('CTL-gate-once-pass', 'P12/step 8', 'must-pass', '-', 'exit 0'),
    ('CTL-gate-once-fail', 'P12/step 8', 'must-fail', 'MTR interval +20%, no gate in the scan log / breach before an lzf root', 'exit 7'),
    ('CTL-gate-once-hold', 'G1/step 8', 'must-fail', 'a gate shard process, readings otherwise clear / gate shard running', 'exit 8'),
    ('CTL-gate-shards-pass', 'G1/step 8', 'must-pass', '-', 'exit 0, scan in the shared gate scan log'),
    ('CTL-gate-shards-fail', 'G1/step 8', 'must-fail', 'a gate shard process / gate shard running', 'exit 8'),
    ('EX-30', 'EX/step 8', 'must-fail', 'MTR +20%, scan log: shard at -2 h, first clear scan 30 min before the reading / exempt hour', 'exit 0 (not 7), row mtr_exempt true, mtr_compare breach true, action CONTINUE'),
    ('EX-70', 'EX/step 8', 'must-pass', 'the same breach with the first clear scan 70 min before', 'exit 7, row mtr_exempt false, action REDUCE'),
    ('EX-gate-pause', 'EX/step 8', 'must-pass', 'gate shard running and /tmp3 below the line', 'exit 7, row mtr_exempt true, action PAUSE'),
    ('EX-seed', 'EX/step 8', 'must-pass and must-fail', '--gate-seed-clear on an empty log, then again (must be refused), then a breach reading 30 min after the seed', 'first exit 0, second exit 2, reading exit 0 with mtr_exempt true'),
    ('CTL-EX-window', 'EX/step 6', 'must-fail then pass', 'MTR +20% throughout; a gate shard at start, removed after 3 s; gate_exempt_s 5 / exempt window', 'no exempt row is REDUCE, an exempt row has breach true; the first REDUCE row is not exempt and >= 5 s after the first clear scan; stop PAUSED_AT_ZERO'),
    ('P12-EX-pass', 'EX/P12', 'must-pass', '-', 'exit 0 on the CTL-EX-window log with its gate scan log and --exempt-s 5'),
    ('P12-EX-fail-action', 'EX/P12', 'must-fail', 'an exempt breach row rewritten as REDUCE / exempt row acted on', 'exit 3'),
    ('P12-EX-fail-mark', 'EX/P12', 'must-fail', 'the first non-exempt REDUCE row rewritten as exempt and CONTINUE / false exemption', 'exit 3'),
    ('P12-EX-fail-noscans', 'EX/P12', 'must-fail', 'the audit run without the gate scan log / exemption not derivable', 'exit 3'),
    ('DECIDE-identical', 'P12', 'must-pass', '-', 'r4a: decide() source text in s3_throttle_r4a.py equals s3_throttle_r3.py'),
    ('P10-r3-pass', 'P10', 'must-pass', '-', 'exit 0'),
    ('P10-r3-fail-digest', 'P10', 'must-fail', 'one root with root_digests equal false / lzf digest differs from DONE_LZF.json', 'exit 3'),
    ('P10-r3-fail-status', 'P10', 'must-fail', 'reader status FAIL / reader verdict ignored', 'exit 3'),
    ('P10-r3-fail-seed', 'P10', 'must-fail', 'shuffle_seed 1 / wrong seed', 'exit 3'),
    ('P10-r3-fail-r1-receipt', 'P10', 'must-fail', 'an r1 reader receipt (no root_digests, no seeds) / old reader', 'exit 3'),
    ('P10-r3-dos-pass', 'P10', 'must-pass', 'config data_order_seed 7 differs from seed; receipt shuffle_seed 7', 'exit 0'),
    ('P10-r3-fail-dos-ignored', 'P10', 'must-fail', 'config data_order_seed 7 differs from seed; receipt shuffle_seed = seed / reseed skipped', 'exit 3'),
    ('P10-r3-fail-membership', 'P10', 'must-fail', 'one membership problem / membership', 'exit 3'),
    ('P10-r3-fail-raw', 'P10', 'must-fail', 'one h5 path under the raw cache / raw root read', 'exit 3'),
    ('P10-r3-fail-omit', 'P10', 'must-fail', 'last root missing from roots_in_order / omitted root', 'exit 3'),
]
# r4a: the cases of review 033e4d7f section 2 (RO1-RO5 = its items 1-5) and of the deploy-2 form (O2)
SLOW = {P07: dict(shares={'N1_a0_R': (1800, 40, 45.0)})}  # share 30 min old, 40 commits 45 s apart: 80/h against a baseline of 100
RO_CASES = [
    ('RO-go-rate80', 'RO1/step 8', 'must-pass', 'producing seed 07 at 80% of its baseline (share 30 min old, 40 commits 45 s apart, baseline 100); MTR, disk and gate clear', 'exit 0; row action CONTINUE, cl807 active true, rate 80 (+-0.5), baseline 100'),
    ('RO-go-rate80-r4files', 'RO1/step 8', 'must-fail', 'the same stand-in under the r4 files / CL807 rate acting', 'exit 7 and row action REDUCE: the check of RO-go-rate80 fails on r4'),
    ('RO-go-nobase', 'RO1, RO2/step 8', 'must-pass', 'producing seed 07 without a baseline file; MTR, disk and gate clear', 'exit 0; row action CONTINUE, cl807 active true, baseline null, rate 100 (+-0.5)'),
    ('RO-go-nobase-r4files', 'RO1/step 8', 'must-fail', 'the same stand-in under the r4 files / missing baseline holding', 'exit 8 and row action HOLD_CL807_BASELINE: the check of RO-go-nobase fails on r4'),
    ('RO-ctl-rate80', 'RO1, RO2/step 6', 'must-pass', 'step 6 with seed 07 at 80% of its baseline throughout', 'exit 0, 6 DONE, n_final 2, no REDUCE logged; every row action CONTINUE, its cl807 object has the r4 keys, active true, rate 80 (+-0.5), baseline 100'),
    ('RO-ctl-rate80-r4files', 'RO1/step 6', 'must-fail', 'the same stand-in under the r4 controller / CL807 rate acting', 'REDUCE logged, stop PAUSED_AT_ZERO, fewer than 6 DONE: the check of RO-ctl-rate80 fails on r4'),
    ('RO-mtr-rate80', 'RO3/step 8', 'must-pass', 'MTR interval +20% outside the exemption (no earlier gate scan) and seed 07 at 80% of its baseline', 'exit 7; row action REDUCE, mtr_exempt false, mtr_compare breach true, cl807 rate 80 (+-0.5)'),
    ('RO-mtr-rate80-cause', 'RO3', 'must-pass', 'the RO-mtr-rate80 row through decide --r4a with the MTR median set to its baseline', 'action CONTINUE: the REDUCE of RO-mtr-rate80 comes from MTR'),
    ('RO-minc', 'RO5', 'must-pass', 'the F5-young-slow tree read with min_commits 10 and with min_commits 1000', 'both actions CONTINUE; commits_in_window 40 in both; rate 80 (+-0.5) with 10, rate None with 1000'),
    ('P12-RO-pass-rate80', 'RO4/P12', 'must-pass', '-', 'exit 0 on the RO-ctl-rate80 log with its gate scan log'),
    ('P12-RO-pass-nobase', 'RO4/P12', 'must-pass', '-', 'exit 0 on the CTL-hold-cl807 log with its gate scan log'),
    ('P12-RO-fail-reduce', 'RO4/P12', 'must-fail', 'one CONTINUE row of the RO-ctl-rate80 log rewritten as REDUCE / action from the CL807 rate', 'exit 3'),
    ('P12-RO-fail-hold', 'RO4/P12', 'must-fail', 'one CONTINUE row of the CTL-hold-cl807 log rewritten as HOLD_CL807_BASELINE / hold from a missing baseline file', 'exit 3'),
    ('P12-RO-fail-rate-field', 'RO2/P12', 'must-fail', 'the rate field removed from the active cl807 object of one row of the RO-ctl-rate80 log / rate not recorded', 'exit 3'),
    ('P12-RO-fail-baseline-field', 'RO2/P12', 'must-fail', 'the baseline field removed from the active cl807 object of one row of the CTL-hold-cl807 log / baseline not recorded', 'exit 3'),
    ('P12-RO-fail-no-cl807', 'RO2/P12', 'must-fail', 'the cl807 object removed from one row of the RO-ctl-rate80 log / CL807 reading not recorded', 'exit 3'),
    ('P12-RO-r3-audit', 'RO4/P12', 'info', 'the r3 audit (s3checks_r3.py p12) on the unaltered RO-ctl-rate80 log', 'exit 3: the r3 audit wants REDUCE from the CL807 rate (the rule r4a removes)'),
    ('DEPLOY2-form-pass', 'O2/deploy 2', 'must-pass', 'the deploy-2 script from make_deploy_142_r4a.py on the deploy-2 file list (a stand-in controller_142.json), stand-in W, mount and line, run by bash -s with shims for nvidia-smi and free', 'exit 0, DEPLOY_OK, every file OK in sha256sum -c, deployed bytes equal the PC files, no << in the script'),
    ('DEPLOY2-form-rerun', 'O2/deploy 2', 'must-fail', 'the same script run again on the same stand-in / a name already under code/', 'exit 6 with STOP: code/<name> exists'),
    ('DEPLOY2-form-text', 'O2/deploy 2', 'must-pass', 'the 142 script and the stand-in script built from the same manifest', 'the texts differ only in the four lines that carry W, the mount and the line'),
]
CASES = CASES + GATE_MTRB + CTL_CASES + RO_CASES
CASE_IDS = [c[0] for c in CASES]
assert len(set(CASE_IDS)) == len(CASE_IDS)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def wjson(p, o):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, indent=2), encoding='utf-8')


def call(cid, cmd, env=None, timeout=120):
    r = subprocess.run([str(x) for x in cmd], capture_output=True, text=True, env=env, timeout=timeout)
    (OUTD / (cid + '.txt')).write_text('$ %s\n--- rc %d\n%s\n--- stderr\n%s' % (' '.join(map(str, cmd)), r.returncode, r.stdout, r.stderr), encoding='utf-8')
    return r


def record(cid, ok, rc, note):
    c = CASES[CASE_IDS.index(cid)]
    results.append((cid, c[1], c[2], rc, c[4], 'SATISFIED' if ok else 'NOT SATISFIED', note))


def proc_entry(procdir, pid, argv):
    d = Path(procdir) / str(pid)
    d.mkdir(parents=True)
    (d / 'cmdline').write_bytes(b'\0'.join(a.encode() for a in argv) + b'\0')


def near(x, v, tol=0.5):
    return x is not None and abs(x - v) <= tol


# ------------------------------------------------------------------------------------------------ stand-in builders
def mtr_files(d, breach=False, ended=False):
    """2 hours of steps, one epoch, interval 0.83 s (batch 0.765 + supply 0.065); breach: last hour supply 0.231."""
    d.mkdir(parents=True)
    rows, t = [], 1000.0
    n = int(7200 / 0.83)
    for i in range(n):
        before = 0.231 if (breach and t > 1000.0 + 3600) else 0.065
        t += 0.765 + before
        rows.append(dict(epoch=1, batch_idx=i, batch_s=0.765, before_batch_s=before, end_s=t, samples=64))
    (d / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
    (d / 'RUN_LINEAGE.jsonl').write_text(json.dumps(dict(kind='run_start')) + '\n', encoding='utf-8')
    if ended:
        wjson(d / 'run_end_record.json', dict(end=True))
    return d


def put_pair(share, stem, t, npz=True):
    for ext in (('json', 'npz') if npz else ('json',)):
        p = share / ('%s.%s' % (stem, ext))
        p.write_bytes(b'x')
        os.utime(p, (t, t))


def cl807_r4(d, now, seeds=None, gate_roots=False, baselines=(), wph=100.0):
    """CL807 base with the seed-06 folders; optionally the seed-07/08 gate, shard-test and prep roots; and production
    roots.  seeds: {seed folder: dict(shares={name: (first_age_s, commits, spacing_s)}, exit=[(rel, age_s)],
    unpaired=[share])}.  Commit i of a share is at now - first_age + i * spacing.  Attempt dirs at <base>/att_<seed>
    with launch.json.  baselines: seed folders that get a baseline file (windows/hour wph for N1|R, N1|S, N2|R, N2|S)
    in <base>_baselines/.  Returns (base, baseline dir, {seed: attempt dir})."""
    (d / 'production_s20261006_r1').mkdir(parents=True)
    (d / 's06_production_r4').mkdir()
    if gate_roots:
        for g in ('s07_gates_r1', 's07_shard_test_r1', 's07_production_prep_r1', 's08_gates_r1', 's08_shard_test_r1'):
            (d / g).mkdir()
    bdir = d.parent / (d.name + '_baselines')
    bdir.mkdir()
    atts = {}
    for sf, spec in (seeds or {}).items():
        dp = d / sf / 'data_production'
        dp.mkdir(parents=True)
        for name, (age, n, sp) in spec.get('shares', {}).items():
            sh = dp / name
            sh.mkdir()
            for i in range(n):
                put_pair(sh, 'w%05d' % i, now - age + i * sp)
            wjson(sh / 'HEADER.json', {})
        for name in spec.get('unpaired', []):
            put_pair(dp / name, 'u00000', now - 100, npz=False)
        att = d / ('att_' + sf)
        att.mkdir()
        wjson(att / 'launch.json', dict(seed_folder=sf))
        (att / 'stdout.txt').write_text('', encoding='utf-8')
        for rel, age in spec.get('exit', []):
            p = att / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('exit', encoding='utf-8')
            os.utime(p, (now - age, now - age))
        atts[sf] = att
        if sf in baselines:
            wjson(bdir / (sf + '.json'), dict(seed_folder=sf, attempt=str(att), windows_per_hour={k: wph for k in ('N1|R', 'N1|S', 'N2|R', 'N2|S')}))
    return d, bdir, atts


def reading_row(mtr_out, base_med, cl=None):
    w = mtr_out.get('window') or {}
    row = dict(OK_RES, mtr=dict(active=mtr_out.get('active'), baseline=base_med, median=w.get('median_interval_s')))
    row['cl807'] = cl or dict(active=False)
    return row


def decide_cli(cid, row, th=TH, r4=True):
    """r4a: TH is s3_throttle_r4a.py with --r4a; TH4 (r4) with --r4; r4=False: no flag (the r3 reader's decide)."""
    lf = RH / 'lines.json'
    if not lf.exists():
        wjson(lf, LINES)
    flag = (['--r4a'] if th == TH else ['--r4']) if r4 else []
    r = call(cid + '.decide', [PY, '-I', '-B', th, 'decide', '--row', json.dumps(row), '--lines', lf] + flag)
    m = re.search(r'S3_DECIDE (\S+)', r.stdout)
    return m.group(1) if m else None


def throttle_json(r):
    m = re.search(r'S3_THROTTLE (.*)', r.stdout)
    return json.loads(m.group(1)) if m else {}


# ------------------------------------------------------------------------------------------------ S1 MTR reader cases
base = mtr_files(RH / 'mtr_steady')
r = call('S1-mtr-pass', [PY, '-I', '-B', TH, 'mtr', '--timing', base / 'timing_rank0.jsonl', '--end-record', base / 'run_end_record.json', '--alive-override', 'yes', '--hours', '1'])
mo = throttle_json(r)
BASE_MED = mo['window']['median_interval_s']
BASE_BATCH = mo['window']['median_batch_s']
act = decide_cli('S1-mtr-pass', reading_row(mo, BASE_MED))
record('S1-mtr-pass', act == 'CONTINUE', r.returncode, 'baseline median %.4f action %s' % (BASE_MED, act))

br = mtr_files(RH / 'mtr_breach', breach=True)
r = call('S1-mtr-fail-supply20', [PY, '-I', '-B', TH, 'mtr', '--timing', br / 'timing_rank0.jsonl', '--end-record', br / 'run_end_record.json', '--alive-override', 'yes', '--hours', '1'])
mb = throttle_json(r)
act = decide_cli('S1-mtr-fail-supply20', reading_row(mb, BASE_MED))
bb = mb['window']['median_batch_s']
record('S1-mtr-fail-supply20', act == 'REDUCE' and abs(bb - BASE_BATCH) <= 0.01 * BASE_BATCH, r.returncode,
       'median interval %.4f vs baseline %.4f, batch_s %.4f vs %.4f, action %s' % (mb['window']['median_interval_s'], BASE_MED, bb, BASE_BATCH, act))

en = mtr_files(RH / 'mtr_ended', breach=True, ended=True)
r = call('S1-mtr-lapse', [PY, '-I', '-B', TH, 'mtr', '--timing', en / 'timing_rank0.jsonl', '--end-record', en / 'run_end_record.json', '--alive-override', 'yes'])
me = throttle_json(r)
act = decide_cli('S1-mtr-lapse', reading_row(me, BASE_MED))
record('S1-mtr-lapse', me.get('active') is False and act == 'CONTINUE', r.returncode, 'active %s action %s' % (me.get('active'), act))

act = decide_cli('S1-mtr-nobase', reading_row(mo, None))
record('S1-mtr-nobase', act == 'STOP_NO_BASELINE', 0, 'action %s' % act)


# ------------------------------------------------------------------------------------------------ CL807 reader cases (r4)
def cl4(cid, name, seeds=None, baselines=(), gate_roots=False, extra=(), now=None):
    now = time.time() if now is None else now
    d, bdir, atts = cl807_r4(RH / name, now, seeds, gate_roots, baselines)
    r = call(cid, [PY, '-I', '-B', TH, 'cl807', '--base', d, '--baseline-dir', bdir, '--now', repr(now), '--min-commits', str(MINC)] + list(extra))
    c = throttle_json(r)
    act = decide_cli(cid, reading_row(mo, BASE_MED, c.get('row')))
    return r, c, act, d, atts


def cur(c):
    return c.get('current') or {}


r, c, act, _, _ = cl4('S1-cl807-pass', 'cl_pass', {P07: dict(shares={'N1_a0_R': (5400, 150, 36.0)})}, [P07])
record('S1-cl807-pass', near(cur(c).get('rate'), 100) and act == 'CONTINUE', r.returncode, 'rate %s commits %s action %s' % (cur(c).get('rate'), cur(c).get('commits_in_window'), act))
r, c, act, _, _ = cl4('S1-cl807-fail-rate20', 'cl_slow', {P07: dict(shares={'N1_a0_R': (5400, 120, 45.0)})}, [P07])
record('S1-cl807-fail-rate20', near(cur(c).get('rate'), 80) and (c.get('row') or {}).get('baseline') == 100.0 and act == 'CONTINUE', r.returncode,
       'rate %s baseline %s action %s' % (cur(c).get('rate'), (c.get('row') or {}).get('baseline'), act))
r, c, act, _, _ = cl4('S1-cl807-hold', 'cl_hold', {P07: dict(shares={'N1_a0_R': (5400, 150, 36.0)})}, [])
row_ = c.get('row') or {}
record('S1-cl807-hold', c.get('active') is True and 'rate' in row_ and 'baseline' in row_ and row_['baseline'] is None and act == 'CONTINUE', r.returncode,
       'active %s rate %s baseline %s action %s' % (c.get('active'), row_.get('rate'), row_.get('baseline', 'ABSENT'), act))
r, c, act, _, _ = cl4('S1-cl807-absent', 'cl_absent')
record('S1-cl807-absent', c.get('active') is False and act == 'CONTINUE', r.returncode, 'active %s action %s' % (c.get('active'), act))

now = time.time()
d, bdir, atts = cl807_r4(RH / 'cl_names', now, {P07: dict(shares={'N1_a0_R': (600, 10, 36.0), 'N2_a1_S': (600, 5, 36.0), 'N3_a0_s': (600, 5, 36.0)})}, False, [P07])
put_pair(d / P07 / 'data_production' / 'N1_a0_R', 'zz_truth', now - 30)
r = call('S1-name-rule-r4', [PY, '-I', '-B', TH, 'cl807', '--base', d, '--baseline-dir', bdir, '--now', repr(now), '--min-commits', str(MINC)])
c = throttle_json(r)
sd = c.get('seeds', {}).get(P07, {})
sh = sd.get('shares', {})
record('S1-name-rule-r4', sd.get('share_folders_hidden') == 1 and sh.get('N2_a1_S', {}).get('windows') == 5 and 'N3_a0_s' not in sh
       and sh.get('N1_a0_R', {}).get('windows') == 10 and 'truth' not in r.stdout,
       r.returncode, 'hidden %s shares %s' % (sd.get('share_folders_hidden'), {k: v['windows'] for k, v in sh.items()}))

s06 = RH / 'cl807_s06'
(s06 / 'data_production' / 'N1_a0_v2').mkdir(parents=True)
(s06 / 'data_production' / 'N1_a1_v2').mkdir(parents=True)
t0 = time.time() - 7200
for i in range(11):
    put_pair(s06 / 'data_production' / 'N1_a0_v2', 'w%02d' % i, t0 + 60.0 * i)
for i in range(5):
    put_pair(s06 / 'data_production' / 'N1_a1_v2', 'w%02d' % i, t0 + 10.0 * i)
(s06 / 'stdout.txt').write_text('CL807_SHARE ' + json.dumps(dict(share='N1_a0_v2', rows=200, seconds=100.0, resumed_windows=0)) + '\n'
                                + 'CL807_SHARE ' + json.dumps(dict(share='N1_a1_v2', rows=900, seconds=100.0, resumed_windows=3)) + '\n', encoding='utf-8')
r = call('S1-s06-baseline', [PY, '-I', '-B', TH, 'cl807-s06', '--stdout', s06 / 'stdout.txt', '--data', s06 / 'data_production'])
c = throttle_json(r)
k = c.get('share_kinds', {}).get('N1|v2', {})
kp = c.get('kind_windows_per_hour', {}).get('N1|v2', {})
record('S1-s06-baseline', k.get('rows_per_s') == 2.0 and k.get('shares') == ['N1_a0_v2'] and near(kp.get('windows_per_hour'), 60.0, 1e-6) and kp.get('shares') == ['N1_a0_v2'],
       r.returncode, 'kinds %s pooled %s' % (c.get('share_kinds'), kp))

r, c, act, d, _ = cl4('S1-pattern-gate-roots', 'cl_gate_roots', gate_roots=True)
record('S1-pattern-gate-roots', c.get('seed_folders') == [] and act == 'CONTINUE', r.returncode, 'folders %s seed folders %s action %s' % (c.get('folders'), c.get('seed_folders'), act))
r = call('S1-pattern-r2-defect', [PY, '-I', '-B', TH, 'cl807', '--base', d, '--seed-pattern', R2_PATTERN, '--min-commits', str(MINC)])
c = throttle_json(r)
act = decide_cli('S1-pattern-r2-defect', reading_row(mo, BASE_MED, c.get('row')))
record('S1-pattern-r2-defect', bool(c.get('seed_folders')) and c.get('active') is False and act == 'CONTINUE', r.returncode, 'seed folders %s active %s action %s' % (c.get('seed_folders'), c.get('active'), act))

# F1
r, c, act, _, _ = cl4('F1-root-empty', 'f1_empty', {P07: dict(shares={'N1_a0_R': (0, 0, 0.0)}, unpaired=['N1_a0_R'])})
record('F1-root-empty', c.get('active') is False and act == 'CONTINUE', r.returncode, 'seed folders %s committed %s active %s action %s' % (c.get('seed_folders'), c.get('seeds', {}).get(P07, {}).get('committed'), c.get('active'), act))
r, c, act, _, _ = cl4('F1-first-commit', 'f1_first', {P07: dict(shares={'N1_a0_R': (100, 1, 0.0)}, unpaired=['N1_a0_R'])})
record('F1-first-commit', c.get('active') is True and (c.get('row') or {}).get('baseline', 'ABSENT') is None and act == 'CONTINUE', r.returncode,
       'committed %s active %s baseline %s action %s' % (c.get('seeds', {}).get(P07, {}).get('committed'), c.get('active'), (c.get('row') or {}).get('baseline', 'ABSENT'), act))

# F2
ENDED = {P07: dict(shares={'N1_a0_R': (8000, 100, 36.0)}, exit=[('exit.txt', 4000)])}
r, c, act, d_end, atts_end = cl4('F2-ended', 'f2_ended', ENDED, [P07])
s7 = c.get('seeds', {}).get(P07, {})
record('F2-ended', s7.get('ended') is True and c.get('active') is False and act == 'CONTINUE' and (atts_end[P07] / 'launch.json').exists(), r.returncode,
       'exit records %s ended %s active %s action %s' % ([x['record'] for x in s7.get('exit_records_found', [])], s7.get('ended'), c.get('active'), act))
r, c, act, _, _ = cl4('F2-ended-ems', 'f2_ems', {P07: dict(shares={'N1_a0_R': (8000, 100, 36.0)}, exit=[('manifest/EXECUTION_COMPLETED.json', 4000)])}, [P07])
s7 = c.get('seeds', {}).get(P07, {})
record('F2-ended-ems', s7.get('ended') is True and c.get('active') is False and act == 'CONTINUE', r.returncode, 'exit records %s action %s' % ([x['record'] for x in s7.get('exit_records_found', [])], act))
r, c, act, _, _ = cl4('F2-resumed', 'f2_resumed', {P07: dict(shares={'N1_a0_R': (8000, 100, 36.0), 'N1_a1_R': (3500, 70, 45.0)}, exit=[('exit.txt', 4000)])}, [P07])
s7 = c.get('seeds', {}).get(P07, {})
record('F2-resumed', s7.get('ended') is False and c.get('active') is True and near(cur(c).get('rate'), 80) and act == 'CONTINUE', r.returncode,
       'ended %s share %s rate %s action %s' % (s7.get('ended'), cur(c).get('share'), cur(c).get('rate'), act))
r, c, act, _, _ = cl4('F2-other-seed', 'f2_other', dict(ENDED, **{P08: dict(shares={'N1_a0_R': (1800, 50, 36.0)})}), [P07])
record('F2-other-seed', c.get('active_seeds') == [P08] and (c.get('row') or {}).get('baseline', 'ABSENT') is None and act == 'CONTINUE', r.returncode,
       'active seeds %s baseline %s action %s' % (c.get('active_seeds'), (c.get('row') or {}).get('baseline', 'ABSENT'), act))
r = call('F2-r3-defect', [PY, '-I', '-B', TH3, 'cl807', '--base', d_end, '--attempt', atts_end[P07], '--data', d_end / P07 / 'data_production'])
c3 = throttle_json(r)
rate3 = (c3.get('shares', {}).get('N1_a0_R') or {}).get('trailing_hour')
act = decide_cli('F2-r3-defect', reading_row(mo, BASE_MED, dict(active=c3.get('active'), baseline=100.0, rate=rate3)), TH3, False)
record('F2-r3-defect', c3.get('active') is True and rate3 == 0 and act == 'REDUCE', r.returncode, 'r3 active %s trailing %s action %s' % (c3.get('active'), rate3, act))

# F5
r, c, act, d_young, atts_young = cl4('F5-young-pace', 'f5_young', {P07: dict(shares={'N1_a0_R': (1800, 50, 36.0)})}, [P07])
record('F5-young-pace', near(cur(c).get('rate'), 100) and act == 'CONTINUE', r.returncode, 'rate %s commits %s committing_s %s action %s' % (cur(c).get('rate'), cur(c).get('commits_in_window'), cur(c).get('committing_s'), act))
BOUND = {P07: dict(shares={'N1_a0_R': (600 + 116 * 36.0, 117, 36.0)})}
r, c, act, _, _ = cl4('F5-boundary', 'f5_boundary', BOUND, [P07])
record('F5-boundary', near(cur(c).get('rate'), 100) and act == 'CONTINUE', r.returncode, 'rate %s last %s action %s' % (cur(c).get('rate'), cur(c).get('last_in_window'), act))
r, c, act, _, _ = cl4('F5-young-slow', 'f5_slow', {P07: dict(shares={'N1_a0_R': (1800, 40, 45.0)})}, [P07])
record('F5-young-slow', near(cur(c).get('rate'), 80) and act == 'CONTINUE', r.returncode, 'rate %s commits %s action %s' % (cur(c).get('rate'), cur(c).get('commits_in_window'), act))
r, c, act, _, _ = cl4('F5-few', 'f5_few', {P07: dict(shares={'N1_a0_R': (300, 4, 60.0)})}, [P07])
record('F5-few', cur(c).get('rate') is None and cur(c).get('commits_in_window') == 4 and act == 'CONTINUE', r.returncode, 'rate %s commits %s action %s' % (cur(c).get('rate'), cur(c).get('commits_in_window'), act))
r, c, act, _, _ = cl4('F5-next-share', 'f5_next', {P07: dict(shares={'N1_a0_R': (600 + 116 * 36.0, 117, 36.0), 'N1_a1_R': (5, 1, 36.0)})}, [P07])
record('F5-next-share', cur(c).get('share') == 'N1_a1_R' and cur(c).get('rate') is None and act == 'CONTINUE', r.returncode, 'share %s rate %s action %s' % (cur(c).get('share'), cur(c).get('rate'), act))
r = call('F5-r3-defect', [PY, '-I', '-B', TH3, 'cl807', '--base', d_young, '--attempt', atts_young[P07], '--data', d_young / P07 / 'data_production'])
c3 = throttle_json(r)
rate3 = (c3.get('shares', {}).get('N1_a0_R') or {}).get('trailing_hour')
act = decide_cli('F5-r3-defect', reading_row(mo, BASE_MED, dict(active=c3.get('active'), baseline=100.0, rate=rate3)), TH3, False)
record('F5-r3-defect', rate3 == 50 and act == 'REDUCE', r.returncode, 'r3 trailing %s action %s' % (rate3, act))


# ------------------------------------------------------------------------------------------------ gate reader cases (r3 cases, r4 file)
def gate_case(cid, entries):
    pd = RH / ('proc_' + cid)
    pd.mkdir()
    (pd / 'self').mkdir()  # a non-numeric entry, as in /proc
    for pid, argv in entries:
        proc_entry(pd, pid, argv)
    r = call(cid, [PY, '-I', '-B', TH, 'gate', '--proc', pd])
    return r, throttle_json(r)


BASE_PROCS = [(101, ['/usr/bin/python3', '/x/train.py', '--cfg', 'a.yaml']), (102, ['/bin/bash', '-c', 'sleep 100']),
              (103, ['/home/thsxw/cl464/venv310/bin/python', 'train_entry.py', '--mode', 'train'])]
r, g = gate_case('GATE-none', BASE_PROCS)
record('GATE-none', g.get('running') is False, r.returncode, 'running %s' % g.get('running'))
r, g = gate_case('GATE-shard', BASE_PROCS + [(204, SHARD_ARGV)])
record('GATE-shard', g.get('running') is True and [x['pid'] for x in g.get('shards', [])] == [204], r.returncode, 'running %s pids %s' % (g.get('running'), [x['pid'] for x in g.get('shards', [])]))
r, g = gate_case('GATE-shard-opt', BASE_PROCS + [(205, ['python3.10', 'cl807_s08.py', '--op=cpu-shard', '--shard=1'])])
record('GATE-shard-opt', g.get('running') is True, r.returncode, 'running %s' % g.get('running'))
r, g = gate_case('GATE-single', BASE_PROCS + [(206, ['/home/thsxw/cl464/venv310/bin/python', 'run_cl807_s07_r1.py', 'cpu'])])
record('GATE-single', g.get('running') is False, r.returncode, 'running %s' % g.get('running'))
r, g = gate_case('GATE-grep', BASE_PROCS + [(207, ['grep', 'cpu-shard']), (208, ['awk', '/cpu-shard/']), (209, ['bash', '-c', 'python x.py cpu-shard'])])
record('GATE-grep', g.get('running') is False, r.returncode, 'running %s' % g.get('running'))

# ------------------------------------------------------------------------------------------------ clean-hour baseline (r3 cases, r4 file)
NOW_WALL = 1765036800.0  # 2026-12-07 00:00:00 +08:00, stand-in server clock
H = 3600.0


def mtrb_timing(name, gates_rel):
    """8.5 h of steps ending at mono 1,000,000 + 30,600; interval 0.95 s inside a gate, 0.83 s before the first gate,
    0.84 s after it.  gates_rel: [(start, end)] in seconds before the last row."""
    d = RH / name
    d.mkdir()
    t0, span = 1000000.0, 8.5 * H
    last = t0 + span
    gm = [(last - a, last - b) for a, b in gates_rel]
    rows, t, i = [], t0, 0
    while t < last:
        if any(s < t <= e for s, e in gm):
            iv = 0.95
        elif gm and t <= min(s for s, _ in gm):
            iv = 0.83
        else:
            iv = 0.84 if gm else 0.83
        t += iv
        rows.append(dict(epoch=1, batch_idx=i, batch_s=iv - 0.06, before_batch_s=0.06, end_s=t, samples=64)); i += 1
    (d / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
    return d / 'timing_rank0.jsonl', rows[-1]['end_s']


def mtrb(cid, gates_rel, s07_end_rel=None, running=False, iso=False, naive=False):
    tf, last = mtrb_timing('mtrb_' + cid, [g for g in gates_rel if g[1] is not None])
    def w(rel):
        x = NOW_WALL - rel
        if naive:
            return time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(x + 8 * H))
        return time.strftime('%Y-%m-%dT%H:%M:%S+08:00', time.gmtime(x + 8 * H)) if iso else repr(x)
    busy = ['%s/%s' % (w(a), 'running' if b is None else w(b)) for a, b in gates_rel]
    cmd = [PY, '-I', '-B', TH, 'mtr-clean-hour', '--timing', tf, '--now-wall', repr(NOW_WALL), '--now-mono', repr(last), '--busy'] + busy
    if s07_end_rel is not None:
        cmd += ['--s07-gate-end', w(s07_end_rel)]
    r = call(cid, cmd)
    return r, throttle_json(r), last


r, m, last = mtrb('MTRB-after', [(5 * H, 2 * H)], 2 * H)
med = (m.get('window') or {}).get('median_interval_s')
record('MTRB-after', r.returncode == 0 and m.get('hour_end_s') == last and m.get('use_b0') is False and med is not None and abs(med - 0.84) < 1e-6 and len(m.get('prior_hours', [])) == 6,
       r.returncode, 'hour %s..%s use_b0 %s median %s prior %d' % (m.get('hour_start_wall'), m.get('hour_end_wall'), m.get('use_b0'), med, len(m.get('prior_hours', []))))
AFTER_END = m.get('hour_end_wall')
r, m, last = mtrb('MTRB-b0', [(3 * H, 1200.0)], 1200.0)
med = (m.get('window') or {}).get('median_interval_s')
record('MTRB-b0', r.returncode == 0 and abs(m.get('hour_end_s', 0) - (last - 3 * H)) < 1e-6 and m.get('use_b0') is True and med is not None and abs(med - 0.83) < 1e-6,
       r.returncode, 'hour %s..%s use_b0 %s median %s' % (m.get('hour_start_wall'), m.get('hour_end_wall'), m.get('use_b0'), med))
r, m, last = mtrb('MTRB-running', [(H, None)], None)
record('MTRB-running', r.returncode == 3 and m.get('status') == 'GATE_RUNNING', r.returncode, 'status %s' % m.get('status'))
r, m, last = mtrb('MTRB-two', [(7 * H, 4.5 * H), (3 * H, 900.0)], 4.5 * H)
med = (m.get('window') or {}).get('median_interval_s')
record('MTRB-two', r.returncode == 0 and abs(m.get('hour_end_s', 0) - (last - 3 * H)) < 1e-6 and m.get('use_b0') is False and med is not None and abs(med - 0.84) < 1e-6,
       r.returncode, 'hour %s..%s use_b0 %s median %s' % (m.get('hour_start_wall'), m.get('hour_end_wall'), m.get('use_b0'), med))
r, m, last = mtrb('MTRB-iso', [(5 * H, 2 * H)], 2 * H, iso=True)
record('MTRB-iso', r.returncode == 0 and m.get('hour_end_wall') == AFTER_END and m.get('use_b0') is False, r.returncode, 'hour end %s (MTRB-after %s)' % (m.get('hour_end_wall'), AFTER_END))
r, m, last = mtrb('MTRB-naive', [(5 * H, 2 * H)], 2 * H, naive=True)
record('MTRB-naive', r.returncode != 0 and 'hour_end_s' not in m, r.returncode, 'rc %d, %s' % (r.returncode, (r.stderr.strip().splitlines() or [''])[-1][:120]))

# ------------------------------------------------------------------------------------------------ controller cases
FAKE = RH / 'fake_run_shard.py'
FAKE.write_text('''import json, os, pickle, sys, time
from pathlib import Path
W = Path(os.environ['S3_FAKE_W']); s = os.environ['S3_SHARD']; assert os.environ['S3_RUN'] == 'full'
fail = (W / 'fail_shards.txt').read_text().split() if (W / 'fail_shards.txt').exists() else []
run = W / 'logs' / 'full' / s; run.mkdir(parents=True)
time.sleep(float(os.environ.get('S3_FAKE_SLEEP', '0.5')))
if s in fail:
    (run / 'pipeline_exit.json').write_text(json.dumps(dict(exit_code=1))); sys.exit(1)
root = W / 'cache_raw' / ('training-' + s); root.mkdir(parents=True)
(root / '0.h5').write_bytes(('h5-' + s).encode())
fl = {('k%d' % i): dict(h5_path=str(root / '0.h5')) for i in (2, 0, 1)}
(root / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
import hashlib
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
(run / 'pilot_result.json').write_text(json.dumps(dict(status='PASS', samples=3, h5_sha256=h(root / '0.h5'), file_list_sha256=h(root / 'file_list.pkl'), preprocess_skipped=0, converted=3)))
(run / 'pipeline_exit.json').write_text(json.dumps(dict(exit_code=0)))
''', encoding='utf-8')
SHARDS6 = ['00008', '00020', '00024', '00031', '00034', '00036']


def copy_root(w, side, mutate=False):
    import pickle
    root = w / 'p7' / side / 'cache_raw' / 'training-00008'
    root.mkdir(parents=True)
    (root / '0.h5').write_bytes(b'h5-00008' + (b'!' if mutate else b''))
    fl = {('k%d' % i): dict(h5_path=str(root / '0.h5')) for i in (2, 0, 1)}
    (root / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
    return str(root)


def ctl_setup(name, mtr_breach=False, baselines=None, res=None, cl_seeds=None, cl_baselines=(), mutate_copy=False, fail=None, pre=None,
              gate_roots=False, shard=False, exempt_s=3600, scans=None):
    w = RH / name
    w.mkdir()
    (w / 'code').mkdir()
    sl = w / 'code' / 'shards.txt'
    sl.write_text('# stand-in list\n' + '\n'.join(SHARDS6) + '\n', encoding='utf-8')
    m = mtr_files(w / 'mtr', breach=mtr_breach)
    cbase, bdir, atts = cl807_r4(w / 'cl807', time.time(), cl_seeds, gate_roots, cl_baselines)
    wjson(w / 'code' / 'baselines.json', {'mtr': {'median_interval_s': BASE_MED}} if baselines is None else baselines)
    wjson(w / 'res.json', res or OK_RES)
    (w / 'proc').mkdir()
    for pid, argv in BASE_PROCS:
        proc_entry(w / 'proc', pid, argv)
    if shard:
        proc_entry(w / 'proc', 204, SHARD_ARGV)
    if fail:
        (w / 'fail_shards.txt').write_text(' '.join(fail))
    if scans:
        (w / 'logs').mkdir(parents=True, exist_ok=True)
        (w / 'logs' / 'gate_scans.jsonl').write_text(''.join(json.dumps(s) + '\n' for s in scans), encoding='utf-8')
    copies = [copy_root(w, 'a', mutate_copy), copy_root(w, 'b')]
    cfg = dict(wroot=str(w), controller_dir=str(w / 'logs' / 'full_controller'), gate_dir=str(w / 'logs' / 'lzf' / 'gate'), shard_list=str(sl),
               shard_list_sha256=sha(sl), expect_n=6, lines=LINES, initial_processes=2, root_cap=40000000000, check_s=1, poll_s=0.2,
               tmp3_mount='/tmp3', baselines=str(w / 'code' / 'baselines.json'), cl807_baseline_dir=str(bdir),
               gate_scans_log=str(w / 'logs' / 'gate_scans.jsonl'), gate_exempt_s=exempt_s,
               run_cmd=[PY, '-I', '-B', str(FAKE)], p7_check_cmd=[PY, '-I', '-B', str(SC), 'p7'], p7_copies=copies,
               mtr=dict(timing=str(m / 'timing_rank0.jsonl'), end_record=str(m / 'run_end_record.json'), lineage=str(m / 'RUN_LINEAGE.jsonl'),
                        alive_override='yes', hours=1.0),
               cl807=dict(base=str(cbase), seed_pattern=r'^production_s2026100[78]_r\d+$', folder_case='sensitive', min_commits=MINC, hours=1.0),
               cl807_gate=dict(proc=str(w / 'proc'), markers=['cpu-shard']),
               resource_override=str(w / 'res.json'))
    if pre:
        pre(w)
    wjson(w / 'controller.json', cfg)
    SETUP[name] = (atts, bdir)
    return w


SETUP = {}


def ctl_env(w, sleep=None):
    e = dict(os.environ, S3_FAKE_W=str(w), PYTHONIOENCODING='utf-8')
    if sleep is not None:
        e['S3_FAKE_SLEEP'] = str(sleep)
    return e


def jl(p):
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def ctl_result(w):
    d = w / 'logs' / 'full_controller'
    ex = json.loads((d / 'exit.json').read_text()) if (d / 'exit.json').exists() else {}
    return ex, jl(d / 'status.jsonl'), jl(d / 'throttle.jsonl')


def run_ctl(cid, w, timeout=90, sleep=None, ctl=None):
    r = call(cid, [PY, '-B', ctl or CTL, w / 'controller.json'], env=ctl_env(w, sleep), timeout=timeout)
    return (r.returncode,) + ctl_result(w)


def gl(w):
    return jl(w / 'logs' / 'gate_scans.jsonl')


w = ctl_setup('ctl_pass')
rc, ex, st, th = run_ctl('CTL-pass', w)
starts = [e for e in st if e.get('event') == 'start']
order_ok = bool(starts) and starts[0]['shard'] == '00008' and len(starts) == 6
second_after_gate = False
if len(starts) > 1:
    i2 = st.index(starts[1])
    second_after_gate = any(e.get('event') == 'done' and e.get('shard') == '00008' for e in st[:i2]) and \
        sum(1 for e in st[:i2] if e.get('event') == 'p7_full_vs_copy' and e.get('exit_code') == 0) == 2
record('CTL-pass', rc == 0 and ex.get('done') == 6 and ex.get('stop') is None and order_ok and second_after_gate and (w / 'logs' / 'full_controller' / 'determinism_00008.json').exists(),
       rc, 'done %s stop %s first %s gate-before-second %s' % (ex.get('done'), ex.get('stop'), starts[0]['shard'] if starts else None, second_after_gate))

w = ctl_setup('ctl_reduce', mtr_breach=True)
rc, ex, st, th = run_ctl('CTL-fail-reduce', w)
record('CTL-fail-reduce', ex.get('stop') == 'PAUSED_AT_ZERO' and any(t['action'] == 'REDUCE' for t in th) and ex.get('done', 6) < 6 and rc == 4,
       rc, 'stop %s done %s actions %s' % (ex.get('stop'), ex.get('done'), [t['action'] for t in th][:6]))

tl = w / 'logs' / 'full_controller' / 'throttle.jsonl'
gsl = w / 'logs' / 'gate_scans.jsonl'
r = call('P12-audit-pass', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', tl, '--gate-scans', gsl, '--exempt-s', '3600'])
rows = jl(tl)
record('P12-audit-pass', r.returncode == 0 and bool(rows) and all('mtr_exempt' in x and 'gate_window' in x and 'mtr_compare' in x for x in rows), r.returncode,
       'rc %d, rows %d with r4 fields' % (r.returncode, len(rows)))
k = next(i for i, x in enumerate(rows) if x['action'] == 'REDUCE')
rows[k]['action'] = 'CONTINUE'
(RH / 'throttle_altered.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in rows), encoding='utf-8')
r = call('P12-audit-fail-action', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', RH / 'throttle_altered.jsonl', '--gate-scans', gsl])
record('P12-audit-fail-action', r.returncode == 3, r.returncode, 'rc %d (row %d altered)' % (r.returncode, k))

w = ctl_setup('ctl_shard', fail=['00024'])
rc, ex, st, th = run_ctl('CTL-fail-shard', w)
fi = next((i for i, e in enumerate(st) if e.get('event') == 'fail'), None)
record('CTL-fail-shard', str(ex.get('stop', '')).startswith('STOP_SHARD 00024') and fi is not None and not any(e.get('event') == 'start' for e in st[fi + 1:]) and rc == 4,
       rc, 'stop %s done %s' % (ex.get('stop'), ex.get('done')))


def mk_partial(w):
    (w / 'logs' / 'full' / '00031').mkdir(parents=True)


w = ctl_setup('ctl_partial', pre=mk_partial)
rc, ex, st, th = run_ctl('CTL-fail-partial', w)
record('CTL-fail-partial', str(ex.get('stop', '')).startswith('STOP_PARTIAL_ROOT') and not any(e.get('event') == 'start' for e in st) and rc == 4,
       rc, 'stop %s' % ex.get('stop'))


def mk_finished(w):
    env = dict(os.environ, S3_FAKE_W=str(w), S3_SHARD='00034', S3_RUN='full', S3_FAKE_SLEEP='0')
    subprocess.run([PY, '-I', '-B', str(FAKE)], env=env, check=True)


w = ctl_setup('ctl_recover', pre=mk_finished)
rc, ex, st, th = run_ctl('CTL-recover', w)
record('CTL-recover', rc == 0 and ex.get('done') == 6 and any(e.get('event') == 'recovered_done' and e.get('shard') == '00034' for e in st)
       and not any(e.get('event') == 'start' and e.get('shard') == '00034' for e in st), rc, 'done %s stop %s' % (ex.get('done'), ex.get('stop')))

w = ctl_setup('ctl_determinism', mutate_copy=True)
rc, ex, st, th = run_ctl('CTL-fail-determinism', w)
record('CTL-fail-determinism', ex.get('stop') == 'STOP_DETERMINISM_FULL' and [e['shard'] for e in st if e.get('event') == 'start'] == ['00008'] and rc == 4,
       rc, 'stop %s starts %s' % (ex.get('stop'), [e['shard'] for e in st if e.get('event') == 'start']))

w = ctl_setup('ctl_space', res=dict(tmp3_avail=500000000000, mem_avail=450000000000))
rc, ex, st, th = run_ctl('CTL-fail-space', w)
record('CTL-fail-space', ex.get('stop') == 'STOP_PAUSE_NOT_RESTORED' and not any(e.get('event') == 'start' for e in st) and rc == 4, rc, 'stop %s' % ex.get('stop'))

w = ctl_setup('ctl_nobase', baselines={})
rc, ex, st, th = run_ctl('CTL-fail-nobase', w)
record('CTL-fail-nobase', ex.get('stop') == 'STOP_NO_BASELINE' and not any(e.get('event') == 'start' for e in st) and rc == 4, rc, 'stop %s' % ex.get('stop'))

w = ctl_setup('ctl_hold', cl_seeds={P07: dict(shares={'N1_a0_R': (1800, 50, 36.0)})})
W_HOLD = w  # r4a: no baseline file is written; the log feeds P12-RO-pass-nobase and the P12-RO-fail-* cases
rc, ex, st, th = run_ctl('CTL-hold-cl807', w)
record('CTL-hold-cl807', rc == 0 and ex.get('done') == 6 and ex.get('n_final') == 2 and bool(th) and not any(t['action'] == 'HOLD_CL807_BASELINE' for t in th)
       and all(t['action'] == 'CONTINUE' and t['cl807'].get('active') is True and 'baseline' in t['cl807'] and t['cl807']['baseline'] is None for t in th), rc,
       'done %s n_final %s actions %s rows %d active %s baselines %s' % (ex.get('done'), ex.get('n_final'), sorted({t['action'] for t in th}), len(th),
                                                                       sorted({str(t['cl807'].get('active')) for t in th}), sorted({str(t['cl807'].get('baseline', 'ABSENT')) for t in th})))

w = ctl_setup('ctl_gate_roots', gate_roots=True)
rc, ex, st, th = run_ctl('CTL-gate-roots', w)
record('CTL-gate-roots', rc == 0 and ex.get('done') == 6 and not any(t['action'] == 'HOLD_CL807_BASELINE' for t in th), rc,
       'done %s actions %s' % (ex.get('done'), sorted({t['action'] for t in th})))

w = ctl_setup('ctl_f1_empty', cl_seeds={P07: dict(shares={'N1_a0_R': (0, 0, 0.0)}, unpaired=['N1_a0_R'])})
rc, ex, st, th = run_ctl('CTL-F1-root-empty', w)
record('CTL-F1-root-empty', rc == 0 and ex.get('done') == 6 and not any(t['action'] == 'HOLD_CL807_BASELINE' for t in th) and all(t['cl807']['seed_folders'] == [P07] for t in th), rc,
       'done %s actions %s' % (ex.get('done'), sorted({t['action'] for t in th})))

w = ctl_setup('ctl_f2_ended', cl_seeds=ENDED, cl_baselines=[P07])
rc, ex, st, th = run_ctl('CTL-F2-ended', w)
record('CTL-F2-ended', rc == 0 and ex.get('done') == 6 and not any(t['action'] == 'REDUCE' for t in th) and all(t['cl807']['ended_seeds'] == [P07] for t in th), rc,
       'done %s actions %s ended %s' % (ex.get('done'), sorted({t['action'] for t in th}), th[0]['cl807'].get('ended_seeds') if th else None))

w = ctl_setup('ctl_f5_young', cl_seeds={P07: dict(shares={'N1_a0_R': (1800, 50, 36.0)})}, cl_baselines=[P07])
rc, ex, st, th = run_ctl('CTL-F5-young', w)
record('CTL-F5-young', rc == 0 and ex.get('done') == 6 and not any(t['action'] == 'REDUCE' for t in th) and bool(th) and all(near(t['cl807'].get('rate'), 100) for t in th), rc,
       'done %s actions %s rates %s' % (ex.get('done'), sorted({t['action'] for t in th}), sorted({round(t['cl807'].get('rate') or -1, 2) for t in th})))

w = ctl_setup('ctl_hold_gate', shard=True)
p = subprocess.Popen([PY, '-B', str(CTL), str(w / 'controller.json')], env=ctl_env(w), stdout=open(OUTD / 'CTL-hold-gate.txt', 'w'), stderr=subprocess.STDOUT)
time.sleep(4)
ex0, st0, th0 = ctl_result(w)
sc0 = jl(w / 'logs' / 'full_controller' / 'start_checks.jsonl')
held = not any(e.get('event') == 'start' for e in st0) and any(x.get('action') == 'HOLD_CL807_GATE' for x in sc0)
shutil.rmtree(w / 'proc' / '204')
try:
    rc = p.wait(timeout=90)
except subprocess.TimeoutExpired:
    p.kill(); rc = -9
ex, st, th = ctl_result(w)
sc = jl(w / 'logs' / 'full_controller' / 'start_checks.jsonl')
record('CTL-hold-gate', held and rc == 0 and ex.get('done') == 6 and any(x.get('action') == 'CL807_GATE_CLEAR' for x in sc), rc,
       'held %s then done %s, start checks %s' % (held, ex.get('done'), [x.get('action') for x in sc]))

w = ctl_setup('ctl_gate_midrun')
p = subprocess.Popen([PY, '-B', str(CTL), str(w / 'controller.json')], env=ctl_env(w, sleep=2.0), stdout=open(OUTD / 'CTL-gate-midrun.txt', 'w'), stderr=subprocess.STDOUT)
t_end = time.time() + 60
while time.time() < t_end:
    st0 = jl(w / 'logs' / 'full_controller' / 'status.jsonl')
    if sum(1 for e in st0 if e.get('event') == 'start') >= 3:
        break
    time.sleep(0.05)
proc_entry(w / 'proc', 204, SHARD_ARGV)
st_a = jl(w / 'logs' / 'full_controller' / 'status.jsonl')
n_start_a = sum(1 for e in st_a if e.get('event') == 'start')
n_done_a = sum(1 for e in st_a if e.get('event') == 'done')
time.sleep(5)
st_b = jl(w / 'logs' / 'full_controller' / 'status.jsonl')
n_start_b = sum(1 for e in st_b if e.get('event') == 'start')
n_done_b = sum(1 for e in st_b if e.get('event') == 'done')
shutil.rmtree(w / 'proc' / '204')
try:
    rc = p.wait(timeout=90)
except subprocess.TimeoutExpired:
    p.kill(); rc = -9
ex, st, th = ctl_result(w)
record('CTL-gate-midrun', n_start_a >= 3 and n_start_b == n_start_a and n_done_b > n_done_a and rc == 0 and ex.get('done') == 6, rc,
       'starts at add %d, 5 s later %d; done %d -> %d; final done %s' % (n_start_a, n_start_b, n_done_a, n_done_b, ex.get('done')))

w = ctl_setup('ctl_gate_pass')
r = call('CTL-gate-once-pass', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
record('CTL-gate-once-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
w = ctl_setup('ctl_gate_fail', mtr_breach=True)
r = call('CTL-gate-once-fail', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
record('CTL-gate-once-fail', r.returncode == 7, r.returncode, 'rc %d' % r.returncode)
w = ctl_setup('ctl_gate_hold', shard=True)
r = call('CTL-gate-once-hold', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
record('CTL-gate-once-hold', r.returncode == 8, r.returncode, 'rc %d' % r.returncode)
w = ctl_setup('ctl_shards_pass')
r = call('CTL-gate-shards-pass', [PY, '-B', CTL, w / 'controller.json', '--gate-shards-once'], env=ctl_env(w))
record('CTL-gate-shards-pass', r.returncode == 0 and len(gl(w)) == 1 and gl(w)[0]['where'] == 'gate-shards-once', r.returncode, 'rc %d scans %s' % (r.returncode, [x.get('where') for x in gl(w)]))
w = ctl_setup('ctl_shards_fail', shard=True)
r = call('CTL-gate-shards-fail', [PY, '-B', CTL, w / 'controller.json', '--gate-shards-once'], env=ctl_env(w))
record('CTL-gate-shards-fail', r.returncode == 8, r.returncode, 'rc %d' % r.returncode)


# ------------------------------------------------------------------------------------------------ 4.2 exemption
def last_row(w):
    rows = jl(w / 'logs' / 'lzf' / 'gate' / 'throttle.jsonl')
    return rows[-1] if rows else {}


T0 = time.time()
w = ctl_setup('ex_30', mtr_breach=True, scans=[dict(epoch=T0 - 7200, running=True, where='hand'), dict(epoch=T0 - 1800, running=False, where='hand'),
                                                dict(epoch=T0 - 1200, running=False, where='hand')])
r = call('EX-30', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('EX-30', r.returncode == 0 and x.get('mtr_exempt') is True and (x.get('mtr_compare') or {}).get('breach') is True and x.get('action') == 'CONTINUE', r.returncode,
       'rc %d exempt %s compare %s action %s since %s' % (r.returncode, x.get('mtr_exempt'), x.get('mtr_compare'), x.get('action'), (x.get('gate_window') or {}).get('since_first_clear_s')))
w = ctl_setup('ex_70', mtr_breach=True, scans=[dict(epoch=T0 - 9000, running=True, where='hand'), dict(epoch=T0 - 4200, running=False, where='hand')])
r = call('EX-70', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('EX-70', r.returncode == 7 and x.get('mtr_exempt') is False and x.get('action') == 'REDUCE', r.returncode,
       'rc %d exempt %s action %s since %s' % (r.returncode, x.get('mtr_exempt'), x.get('action'), (x.get('gate_window') or {}).get('since_first_clear_s')))
w = ctl_setup('ex_pause', shard=True, res=dict(tmp3_avail=500000000000, mem_avail=450000000000))
r = call('EX-gate-pause', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('EX-gate-pause', r.returncode == 7 and x.get('mtr_exempt') is True and x.get('action') == 'PAUSE', r.returncode, 'rc %d exempt %s action %s' % (r.returncode, x.get('mtr_exempt'), x.get('action')))
w = ctl_setup('ex_seed', mtr_breach=True)
r1 = call('EX-seed', [PY, '-B', CTL, w / 'controller.json', '--gate-seed-clear', repr(time.time() - 1800), 'hand scans record'], env=ctl_env(w))
r2 = call('EX-seed.again', [PY, '-B', CTL, w / 'controller.json', '--gate-seed-clear', repr(time.time() - 1700), 'second'], env=ctl_env(w))
r3 = call('EX-seed.read', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('EX-seed', r1.returncode == 0 and r2.returncode == 2 and r3.returncode == 0 and x.get('mtr_exempt') is True, r3.returncode,
       'seed rc %d, again rc %d, reading rc %d exempt %s' % (r1.returncode, r2.returncode, r3.returncode, x.get('mtr_exempt')))

w = ctl_setup('ctl_ex_window', mtr_breach=True, shard=True, exempt_s=5)
p = subprocess.Popen([PY, '-B', str(CTL), str(w / 'controller.json')], env=ctl_env(w, sleep=2.0), stdout=open(OUTD / 'CTL-EX-window.txt', 'w'), stderr=subprocess.STDOUT)
time.sleep(3)
shutil.rmtree(w / 'proc' / '204')
try:
    rc = p.wait(timeout=120)
except subprocess.TimeoutExpired:
    p.kill(); rc = -9
ex, st, th = ctl_result(w)
exempt_rows = [t for t in th if t.get('mtr_exempt')]
reduce_rows = [t for t in th if t['action'] == 'REDUCE']
first_red = reduce_rows[0] if reduce_rows else {}
record('CTL-EX-window', bool(exempt_rows) and not any(t['action'] == 'REDUCE' for t in exempt_rows) and any((t.get('mtr_compare') or {}).get('breach') for t in exempt_rows)
       and first_red.get('mtr_exempt') is False and ((first_red.get('gate_window') or {}).get('since_first_clear_s') or 0) >= 5 and ex.get('stop') == 'PAUSED_AT_ZERO', rc,
       'exempt rows %d (REDUCE among them %d), first REDUCE since clear %s, stop %s done %s' % (len(exempt_rows), sum(1 for t in exempt_rows if t['action'] == 'REDUCE'),
                                                                                         (first_red.get('gate_window') or {}).get('since_first_clear_s'), ex.get('stop'), ex.get('done')))
tl = w / 'logs' / 'full_controller' / 'throttle.jsonl'
gsl = w / 'logs' / 'gate_scans.jsonl'
r = call('P12-EX-pass', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', tl, '--gate-scans', gsl, '--exempt-s', '5'])
record('P12-EX-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
rows = jl(tl)
i = next((j for j, t in enumerate(rows) if t.get('mtr_exempt') and (t.get('mtr_compare') or {}).get('breach')), None)
if i is not None:
    alt = [dict(t) for t in rows]
    alt[i]['action'] = 'REDUCE'
    (RH / 'ex_alt_action.jsonl').write_text(''.join(json.dumps(t) + '\n' for t in alt), encoding='utf-8')
    r = call('P12-EX-fail-action', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', RH / 'ex_alt_action.jsonl', '--gate-scans', gsl, '--exempt-s', '5'])
    record('P12-EX-fail-action', r.returncode == 3, r.returncode, 'rc %d (row %d)' % (r.returncode, i))
i = next((j for j, t in enumerate(rows) if t['action'] == 'REDUCE' and not t.get('mtr_exempt')), None)
if i is not None:
    alt = [dict(t) for t in rows]
    alt[i]['mtr_exempt'] = True
    alt[i]['action'] = 'CONTINUE'
    (RH / 'ex_alt_mark.jsonl').write_text(''.join(json.dumps(t) + '\n' for t in alt), encoding='utf-8')
    r = call('P12-EX-fail-mark', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', RH / 'ex_alt_mark.jsonl', '--gate-scans', gsl, '--exempt-s', '5'])
    record('P12-EX-fail-mark', r.returncode == 3, r.returncode, 'rc %d (row %d)' % (r.returncode, i))
r = call('P12-EX-fail-noscans', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', tl, '--exempt-s', '5'])
record('P12-EX-fail-noscans', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)


# ------------------------------------------------------------------------------------------------ r4a: review 033e4d7f section 2
R4_KEYS = {'active', 'active_seeds', 'baseline', 'rate', 'seed_folder', 'share', 'kind', 'commits_in_window', 'committing_s', 'ended_seeds',
           'seed_folders', 'hidden', 'committed'}


def xc_(x):
    return x.get('cl807') or {}


# RO1 at step 8 (--gate-once), r4a and the r4 files on twin stand-ins
w = ctl_setup('ro_go_rate80', cl_seeds=SLOW, cl_baselines=[P07])
r = call('RO-go-rate80', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('RO-go-rate80', r.returncode == 0 and x.get('action') == 'CONTINUE' and xc_(x).get('active') is True and near(xc_(x).get('rate'), 80) and xc_(x).get('baseline') == 100.0,
       r.returncode, 'rc %d action %s active %s rate %s baseline %s' % (r.returncode, x.get('action'), xc_(x).get('active'), xc_(x).get('rate'), xc_(x).get('baseline')))
w = ctl_setup('ro_go_rate80_r4', cl_seeds=SLOW, cl_baselines=[P07])
r = call('RO-go-rate80-r4files', [PY, '-B', CTL4, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('RO-go-rate80-r4files', r.returncode == 7 and x.get('action') == 'REDUCE', r.returncode, 'rc %d action %s rate %s' % (r.returncode, x.get('action'), xc_(x).get('rate')))
NOBASE = {P07: dict(shares={'N1_a0_R': (1800, 50, 36.0)})}
w = ctl_setup('ro_go_nobase', cl_seeds=NOBASE)
r = call('RO-go-nobase', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('RO-go-nobase', r.returncode == 0 and x.get('action') == 'CONTINUE' and xc_(x).get('active') is True and 'baseline' in xc_(x) and xc_(x)['baseline'] is None
       and near(xc_(x).get('rate'), 100), r.returncode,
       'rc %d action %s active %s baseline %s rate %s' % (r.returncode, x.get('action'), xc_(x).get('active'), xc_(x).get('baseline', 'ABSENT'), xc_(x).get('rate')))
w = ctl_setup('ro_go_nobase_r4', cl_seeds=NOBASE)
r = call('RO-go-nobase-r4files', [PY, '-B', CTL4, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('RO-go-nobase-r4files', r.returncode == 8 and x.get('action') == 'HOLD_CL807_BASELINE', r.returncode, 'rc %d action %s' % (r.returncode, x.get('action')))

# RO1, RO2 at step 6
w = ctl_setup('ro_ctl_rate80', cl_seeds=SLOW, cl_baselines=[P07])
W_RATE80 = w
rc, ex, st, th = run_ctl('RO-ctl-rate80', w)
record('RO-ctl-rate80', rc == 0 and ex.get('done') == 6 and ex.get('n_final') == 2 and bool(th) and all(t['action'] == 'CONTINUE' for t in th)
       and all(R4_KEYS <= set(t['cl807']) and t['cl807']['active'] is True and near(t['cl807']['rate'], 80) and t['cl807']['baseline'] == 100.0 for t in th), rc,
       'done %s n_final %s rows %d actions %s rates %s baselines %s missing keys %s' % (
           ex.get('done'), ex.get('n_final'), len(th), sorted({t['action'] for t in th}), sorted({round(t['cl807'].get('rate') or -1, 2) for t in th}),
           sorted({str(t['cl807'].get('baseline')) for t in th}), sorted(set().union(*[R4_KEYS - set(t['cl807']) for t in th])) if th else None))
w = ctl_setup('ro_ctl_rate80_r4', cl_seeds=SLOW, cl_baselines=[P07])
rc, ex, st, th = run_ctl('RO-ctl-rate80-r4files', w, ctl=CTL4)
record('RO-ctl-rate80-r4files', any(t['action'] == 'REDUCE' for t in th) and ex.get('stop') == 'PAUSED_AT_ZERO' and ex.get('done', 6) < 6, rc,
       'stop %s done %s actions %s' % (ex.get('stop'), ex.get('done'), [t['action'] for t in th][:6]))

# RO3: MTR still acts, with a CL807 rate at 80% beside it
w = ctl_setup('ro_mtr_rate80', mtr_breach=True, cl_seeds=SLOW, cl_baselines=[P07])
r = call('RO-mtr-rate80', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
x = last_row(w)
record('RO-mtr-rate80', r.returncode == 7 and x.get('action') == 'REDUCE' and x.get('mtr_exempt') is False and (x.get('mtr_compare') or {}).get('breach') is True
       and near(xc_(x).get('rate'), 80), r.returncode,
       'rc %d action %s exempt %s compare %s rate %s' % (r.returncode, x.get('action'), x.get('mtr_exempt'), x.get('mtr_compare'), xc_(x).get('rate')))
y = dict(x)
y['mtr'] = dict(x.get('mtr') or {}, median=(x.get('mtr') or {}).get('baseline'))
act = decide_cli('RO-mtr-rate80-cause', y)
record('RO-mtr-rate80-cause', act == 'CONTINUE', 0, 'action %s with the MTR median at its baseline, cl807 rate %s' % (act, xc_(y).get('rate')))

# RO5: min_commits decides only whether a rate is recorded
now = time.time()
d, bdir, _ = cl807_r4(RH / 'ro_minc', now, SLOW, False, [P07])
outs = []
for mc in (10, 1000):
    r = call('RO-minc.%d' % mc, [PY, '-I', '-B', TH, 'cl807', '--base', d, '--baseline-dir', bdir, '--now', repr(now), '--min-commits', str(mc)])
    c = throttle_json(r)
    outs.append((cur(c).get('rate'), cur(c).get('commits_in_window'), decide_cli('RO-minc.%d' % mc, reading_row(mo, BASE_MED, c.get('row')))))
record('RO-minc', near(outs[0][0], 80) and outs[1][0] is None and outs[0][1] == 40 and outs[1][1] == 40 and outs[0][2] == 'CONTINUE' and outs[1][2] == 'CONTINUE', 0,
       'min_commits 10: rate %s commits %s action %s; 1000: rate %s commits %s action %s' % (outs[0] + outs[1]))


# RO4, RO2: the P12 audit
def p12(cid, log, gsl, sc=SC):
    return call(cid, [PY, '-I', '-B', sc, 'p12', '--lines', RH / 'lines.json', '--log', log, '--gate-scans', gsl, '--exempt-s', '3600'])


def altered(name, rows, i, fn):
    alt = [json.loads(json.dumps(t)) for t in rows]
    fn(alt[i])
    p = RH / name
    p.write_text(''.join(json.dumps(t) + '\n' for t in alt), encoding='utf-8')
    return p


tl8, gs8 = W_RATE80 / 'logs' / 'full_controller' / 'throttle.jsonl', W_RATE80 / 'logs' / 'gate_scans.jsonl'
tlh, gsh = W_HOLD / 'logs' / 'full_controller' / 'throttle.jsonl', W_HOLD / 'logs' / 'gate_scans.jsonl'
r = p12('P12-RO-pass-rate80', tl8, gs8)
record('P12-RO-pass-rate80', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
r = p12('P12-RO-pass-nobase', tlh, gsh)
record('P12-RO-pass-nobase', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
rows8, rowsh = jl(tl8), jl(tlh)
i8 = next(i for i, t in enumerate(rows8) if t['action'] == 'CONTINUE')
ih = next(i for i, t in enumerate(rowsh) if t['action'] == 'CONTINUE')
for cid, src, i, gsl, fn in [('P12-RO-fail-reduce', rows8, i8, gs8, lambda t: t.update(action='REDUCE')),
                             ('P12-RO-fail-hold', rowsh, ih, gsh, lambda t: t.update(action='HOLD_CL807_BASELINE')),
                             ('P12-RO-fail-rate-field', rows8, i8, gs8, lambda t: t['cl807'].pop('rate')),
                             ('P12-RO-fail-baseline-field', rowsh, ih, gsh, lambda t: t['cl807'].pop('baseline')),
                             ('P12-RO-fail-no-cl807', rows8, i8, gs8, lambda t: t.pop('cl807'))]:
    r = p12(cid, altered(cid + '.jsonl', src, i, fn), gsl)
    record(cid, r.returncode == 3, r.returncode, 'rc %d (row %d altered)' % (r.returncode, i))
r = p12('P12-RO-r3-audit', tl8, gs8, SC3)
record('P12-RO-r3-audit', r.returncode == 3, r.returncode, 'rc %d (s3checks_r3.py on the unaltered RO-ctl-rate80 log)' % r.returncode)


# ------------------------------------------------------------------------------------------------ r4a: deploy-2 form without a here-document (O2)
def posix(p):
    s = str(p).replace('\\', '/')
    return '/' + s[0].lower() + s[2:] if len(s) > 1 and s[1] == ':' else s


def bash_s(cid, script, env):
    b = Path(script).read_bytes()
    r = subprocess.run([str(BASH), '--noprofile', '--norc', '-s'], input=b, capture_output=True, env=env, timeout=180)
    out, err = r.stdout.decode('utf-8', 'backslashreplace'), r.stderr.decode('utf-8', 'backslashreplace')
    (OUTD / (cid + '.txt')).write_text('$ bash --noprofile --norc -s < %s\n--- rc %d\n%s\n--- stderr\n%s' % (script, r.returncode, out, err), encoding='utf-8')
    return r.returncode, out


DEP = RH / 'deploy2'
DEP.mkdir()
wjson(DEP / 'controller_142.json', dict(note='stand-in for the deploy-form rehearsal; the 142 file is built after step 5 (plan r4 supplement A)'))
CL465 = PB.parents[2] / 'cl465_a100_repack' / 'remote'
DITEMS = [(n, S / n) for n in ('s3_throttle_r4a.py', 's3_controller_wf_r4a.py', 's3_repack_all_r4a.sh', 's3checks_r4a.py', 's3checks_r3.py',
                               's3_read_all_wf_r2.py', 's3_read_all_r2.sh', 's3_relist.py')]
DITEMS += [('repack_h5.py', CL465 / 'repack_h5.py'), ('verify_repack.py', CL465 / 'verify_repack.py'), ('controller_142.json', DEP / 'controller_142.json')]
wjson(DEP / 'manifest_standin.json', dict(first=False, items=[dict(name=n, src=str(p), sha256=sha(p)) for n, p in DITEMS]))
DW = DEP / 'womd_v1'
(DW / 'code').mkdir(parents=True)
(DW / 'logs').mkdir()
shim = DEP / 'shim'
shim.mkdir()
for n in ('nvidia-smi', 'free'):
    (shim / n).write_bytes(b'#!/bin/sh\necho "' + n.encode() + b' (stand-in shim)"\n')
b1 = call('DEPLOY2-form-pass.build', [PY, '-I', '-B', DEPLOY_BUILDER, DEP / 'manifest_standin.json', DEP / 'deploy2_standin.sh', '--standin-w', posix(DW),
                                      '--standin-mount', posix(DEP), '--standin-line', '1000000000'])
b2 = call('DEPLOY2-form-text.build', [PY, '-I', '-B', DEPLOY_BUILDER, DEP / 'manifest_standin.json', DEP / 'deploy2_142_text_only.sh'])
denv = dict(os.environ, PATH=str(shim) + os.pathsep + os.environ.get('PATH', ''))
text = (DEP / 'deploy2_standin.sh').read_text(encoding='utf-8') if b1.returncode == 0 else ''
rc, out = bash_s('DEPLOY2-form-pass', DEP / 'deploy2_standin.sh', denv) if b1.returncode == 0 else (None, '')
same = [n for n, p in DITEMS if (DW / 'code' / n).is_file() and (DW / 'code' / n).read_bytes() == p.read_bytes()]
oks = [l for l in out.splitlines() if l.endswith(': OK')]
record('DEPLOY2-form-pass', rc == 0 and 'DEPLOY_OK' in out and len(oks) == len(DITEMS) and len(same) == len(DITEMS) and '<<' not in text and bool(text), rc,
       'build rc %d, rc %s, DEPLOY_OK %s, sha OK %d of %d, bytes equal %d of %d, << in script %s' % (b1.returncode, rc, 'DEPLOY_OK' in out, len(oks), len(DITEMS),
                                                                                               len(same), len(DITEMS), '<<' in text))
rc2, out2 = bash_s('DEPLOY2-form-rerun', DEP / 'deploy2_standin.sh', denv) if b1.returncode == 0 else (None, '')
record('DEPLOY2-form-rerun', rc2 == 6 and 'STOP: code/' in out2, rc2, 'rc %s, %s' % (rc2, ([l for l in out2.splitlines() if l.startswith('STOP')] or [''])[0]))
la = (DEP / 'deploy2_standin.sh').read_text(encoding='utf-8').splitlines() if b1.returncode == 0 else []
lb = (DEP / 'deploy2_142_text_only.sh').read_text(encoding='utf-8').splitlines() if b2.returncode == 0 else []
diff_ = [(a_, b_) for a_, b_ in zip(la, lb) if a_ != b_]
want_prefix = ['W=', 'df -B1 ', 'AV=$(df -B1 --output=avail ', '[ "$AV" -gt ']
record('DEPLOY2-form-text', bool(la) and len(la) == len(lb) and len(diff_) == 4 and [b_[:len(p_)] for (a_, b_), p_ in zip(diff_, want_prefix)] == want_prefix
       and all(a_[:len(p_)] == p_ for (a_, b_), p_ in zip(diff_, want_prefix)) and 'W=/tmp3/thsxw_wf/womd_v1' in lb and 'df -B1 /tmp3' in lb, 0,
       'lines %d / %d, differing %d: %s' % (len(la), len(lb), len(diff_), [b_[:60] for a_, b_ in diff_]))


# ------------------------------------------------------------------------------------------------ decide() unchanged
def decide_src(p):
    s = Path(p).read_text(encoding='utf-8')
    a = s.index('def decide(row, lines):')
    return s[a:s.index('\n\n\ndef ', a)]


d3, d4 = decide_src(TH3), decide_src(TH)
(OUTD / 'DECIDE-identical.txt').write_text('r3 sha256 %s\nr4a sha256 %s\n' % (hashlib.sha256(d3.encode()).hexdigest(), hashlib.sha256(d4.encode()).hexdigest()), encoding='utf-8')
record('DECIDE-identical', d3 == d4, 0, 'sha256 %s / %s' % (hashlib.sha256(d3.encode()).hexdigest()[:16], hashlib.sha256(d4.encode()).hexdigest()[:16]))

# ------------------------------------------------------------------------------------------------ P10 receipt (s3checks_r3)
Z = '/w/cache_lzf/training-'
sh3 = ['00008', '00020', '00024']
(RH / 'p10').mkdir()
(RH / 'p10' / 'shards.txt').write_text('# s\n' + '\n'.join(sh3) + '\n', encoding='utf-8')
(RH / 'p10' / 'roots.txt').write_text(''.join(Z + s + '\n' for s in sh3), encoding='utf-8')
written = {Z + s: 10 + i for i, s in enumerate(sh3)}
wjson(RH / 'p10' / 'written.json', written)
wjson(RH / 'p10' / 'config_eq.json', dict(fields=dict(seed=dict(value=20261008), data_order_seed=dict(value=20261008))))
wjson(RH / 'p10' / 'config_dos.json', dict(fields=dict(seed=dict(value=20261008), data_order_seed=dict(value=7))))
r1good = dict(roots_in_order=[Z + s for s in sh3], per_root=dict(written), total_read=sum(written.values()), h5_paths_seen=[Z + s + '/0.h5' for s in sh3],
              membership_problems=[], shuffle_problems=[], map_problems=[])
good = dict(r1good, status='PASS', root_digests={Z + s: dict(h5_sha256='a' * 64, file_list_sha256='b' * 64, done_lzf_h5='a' * 64, done_lzf_file_list='b' * 64, equal=True) for s in sh3},
            seed=20261008, data_order_seed=20261008, shuffle_seed=20261008)


def p10(cid, rcpt, config='config_eq.json'):
    wjson(RH / 'p10' / (cid + '.json'), rcpt)
    cfgp = RH / 'p10' / config
    return call(cid, [PY, '-I', '-B', SC3, 'p10', '--roots', RH / 'p10' / 'roots.txt', '--shard-list', RH / 'p10' / 'shards.txt', '--receipt', RH / 'p10' / (cid + '.json'),
                      '--written-counts', RH / 'p10' / 'written.json', '--raw-prefix', '/w/cache_raw/', '--expect-n', '3', '--config', cfgp, '--config-sha', sha(cfgp)])


def bad_digest():
    g = json.loads(json.dumps(good))
    g['root_digests'][Z + '00020']['equal'] = False
    g['root_digests'][Z + '00020']['h5_sha256'] = 'c' * 64
    return g


for cid, rc_want, rcpt, cfg in [('P10-r3-pass', 0, good, 'config_eq.json'), ('P10-r3-fail-digest', 3, bad_digest(), 'config_eq.json'),
                                ('P10-r3-fail-status', 3, dict(good, status='FAIL'), 'config_eq.json'), ('P10-r3-fail-seed', 3, dict(good, shuffle_seed=1), 'config_eq.json'),
                                ('P10-r3-fail-r1-receipt', 3, r1good, 'config_eq.json'),
                                ('P10-r3-dos-pass', 0, dict(good, data_order_seed=7, shuffle_seed=7), 'config_dos.json'),
                                ('P10-r3-fail-dos-ignored', 3, dict(good, data_order_seed=7, shuffle_seed=20261008), 'config_dos.json'),
                                ('P10-r3-fail-membership', 3, dict(good, membership_problems=['training-00020: 1 missing']), 'config_eq.json'),
                                ('P10-r3-fail-raw', 3, dict(good, h5_paths_seen=good['h5_paths_seen'][:2] + ['/w/cache_raw/training-00024/0.h5']), 'config_eq.json'),
                                ('P10-r3-fail-omit', 3, dict(good, roots_in_order=good['roots_in_order'][:2]), 'config_eq.json')]:
    r = p10(cid, rcpt, cfg)
    record(cid, r.returncode == rc_want, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ summary
missing = [c for c in CASE_IDS if c not in [x[0] for x in results]]
out = ['CL992-S3 phase B plan r4 + supplement A (r4a) rehearsal on stand-ins (PC, %s)' % sys.version.split()[0], 'case | row | kind | rc | satisfied when | verdict | observed']
out += ['%s | %s | %s | %s | %s | %s | %s' % x for x in results]
bad = [x for x in results if x[5] != 'SATISFIED']
out.append('cases=%d written=%d satisfied=%d not_satisfied=%d missing=%s' % (len(results), len(CASES), len(results) - len(bad), len(bad), missing))
out.append('RESULT %s' % ('PASS' if not bad and not missing else 'FAIL'))
(PB / 'records' / 'REHEARSAL_S3_r4a.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
