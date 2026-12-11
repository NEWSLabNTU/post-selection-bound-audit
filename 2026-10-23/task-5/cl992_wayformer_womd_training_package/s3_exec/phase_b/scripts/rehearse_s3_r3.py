#!/usr/bin/env python3
"""CL992-S3 phase B: stand-in rehearsal of plan revision r3 (ACCEPTANCE_PLAN_S3_r3.md) on the PC.

r3 changes the throttle reader (s3_throttle_r3.py), the step-6 controller (s3_controller_wf_r3.py) and the lzf loop
(s3_repack_all_r3.sh) for supplement 02 (3b9f17f6) and the owner's ruling of 2026-12-06 19:40 on folder names.  This
rehearsal reruns every r2 case that runs the throttle or the controller, against the r3 copies, and adds the r3 cases.
The r2 cases of S6, P5, P6, P9 relist, P10 and the deploy builder run unchanged scripts; their r2 results stand.
Each case is written below before the run with its plan row, its kind, the injected field / fault category for a
must-fail, and the outcome that satisfies it.  Stand-ins under phase_b/rehearsal_r3/ (must not exist yet); outputs under
phase_b/records/rehearsal_r3_out/; summary phase_b/records/REHEARSAL_S3_r3.txt.
Run:  python -I -B rehearse_s3_r3.py <phase_b dir>
"""
import hashlib, json, os, pickle, re, shutil, subprocess, sys, time
from pathlib import Path

PB = Path(sys.argv[1]).resolve()
S = PB / 'scripts'
SC, TH, CTL = S / 's3checks_r2.py', S / 's3_throttle_r3.py', S / 's3_controller_wf_r3.py'
RH, OUTD = PB / 'rehearsal_r3', PB / 'records' / 'rehearsal_r3_out'
RH.mkdir(exist_ok=False)
OUTD.mkdir(exist_ok=False)
PY = sys.executable
LINES = dict(tmp3_line=510000000000, mem_reserve=90000000000)
OK_RES = dict(tmp3_avail=2600000000000, mem_avail=450000000000)
R2_PATTERN = r'(s0?7|20261007|s0?8|20261008)'
SHARD_ARGV = ['/home/thsxw/cl464/venv310/bin/python', 'run_cl807_s07_r1.py', 'cpu-shard', '--shard', '3', '--of', '8']
results = []

# id, row, kind, injected field / category, satisfied when   (written before the run)
CASES = [
    ('S1-mtr-pass', 'P12/S1', 'must-pass', '-', 'action CONTINUE'),
    ('S1-mtr-fail-supply20', 'P12/S1', 'must-fail', 'supply wait raised so the step interval is +20%, batch_s unchanged / MTR slowdown', 'action REDUCE and median batch_s within 1% of the baseline hour'),
    ('S1-mtr-lapse', 'P12/S1', 'info', 'run_end_record.json present / MTR ended', 'active false, action CONTINUE'),
    ('S1-mtr-nobase', 'P12/S1', 'must-fail', 'MTR active, no baseline / missing baseline', 'action STOP_NO_BASELINE'),
    ('S1-cl807-pass', 'P12/S1', 'must-pass', '-', 'action CONTINUE'),
    ('S1-cl807-fail-rate20', 'P12/S1', 'must-fail', 'commit rate -20% in the current share / CL807 slowdown', 'action REDUCE'),
    ('S1-cl807-hold', 'P12/S1', 'must-fail', 'production_s20261007_r1 present, no CL807 baseline / missing baseline', 'action HOLD_CL807_BASELINE'),
    ('S1-cl807-absent', 'P12/S1', 'info', 'no seed-07/08 production root / object absent', 'active false, action CONTINUE'),
    ('S1-name-rule-r3', 'P12/S1', 'must-pass and must-fail', 'share N2_a1_S (must be entered), share N3_a0_s and a *truth* window pair (must not be)', 'N2_a1_S entered with 5 windows, N3_a0_s hidden (hidden 1), truth pair not counted, N1_a0_v2 10 windows'),
    ('S1-s06-baseline', 'P12/S1', 'must-pass', 'one resumed share in the stand-in / resumed share left out', 'kind N1|v2 rows/s = 2.0 from the non-resumed share only'),
    ('S1-pattern-gate-roots', 'P12/S2-02', 'must-pass', '-', 'gate, shard-test and prep roots of seeds 07/08 present: seed folders empty, active false, action CONTINUE'),
    ('S1-pattern-r2-defect', 'P12/S2-02', 'info', 'the r2 default pattern on the same tree / gate roots taken for production', 'seed folders not empty and action HOLD_CL807_BASELINE (the r2 behaviour r3 removes)'),
    ('GATE-none', 'P12/S2-02', 'must-pass', '-', 'running false'),
    ('GATE-shard', 'P12/S2-02', 'must-fail', 'one python process with the cpu-shard operation / gate shard running', 'running true, its pid listed'),
    ('GATE-shard-opt', 'P12/S2-02', 'must-fail', 'one python process with --op=cpu-shard / gate shard running', 'running true'),
    ('GATE-single', 'P12/S2-02', 'must-pass', 'single-process gate (operation cpu) / supplement 02 section 1 item 3', 'running false'),
    ('GATE-grep', 'P12/S2-02', 'must-pass', 'grep, awk and bash -c processes naming cpu-shard / not a shard', 'running false'),
    ('MTRB-after', 'P12/S2-02', 'must-pass', '-', 'exit 0, hour ends at the last end_s, use_b0 false, median 0.84, six prior hours'),
    ('MTRB-b0', 'P12/S2-02', 'must-fail', 'the seed-07 gate ended 20 min before / no clean hour after the gate', 'exit 0, hour ends at the gate start, use_b0 true, median 0.83'),
    ('MTRB-running', 'P12/S2-02', 'must-fail', 'a shard without end / gate running', 'exit 3, status GATE_RUNNING'),
    ('MTRB-two', 'P12/S2-02', 'must-pass', 'seed-08 gate after a 1.5 h gap / later clean hour', 'exit 0, hour ends at the seed-08 gate start, use_b0 false, median 0.84'),
    ('MTRB-iso', 'P12/S2-02', 'must-pass', 'the MTRB-after times given as ISO 8601 with +08:00', 'exit 0, same hour end as MTRB-after'),
    ('MTRB-naive', 'P12/S2-02', 'must-fail', 'a time without offset / ambiguous clock', 'exit not 0, no hour chosen'),
    ('CTL-pass', 'P12/step 6', 'must-pass', '-', 'exit 0, 6 of 6 DONE, 00008 alone first, determinism gate PASS before the second start'),
    ('CTL-fail-reduce', 'P12/step 6', 'must-fail', 'MTR interval +20% at every check / breach windows', 'stop PAUSED_AT_ZERO, REDUCE logged, fewer than 6 DONE'),
    ('P12-audit-pass', 'P12', 'must-pass', '-', 'exit 0 on the r3 throttle log of CTL-fail-reduce (rows carry cl807_gate and gate_hold)'),
    ('P12-audit-fail-action', 'P12', 'must-fail', 'one REDUCE row of that log rewritten as CONTINUE / action not taken', 'exit 3'),
    ('CTL-fail-shard', 'P6/step 6', 'must-fail', 'writer run of the third shard exits 1 / writer failure', 'stop STOP_SHARD, no start after the failure'),
    ('CTL-fail-partial', 'X3/step 6', 'must-fail', 'run directory without pilot_result.json / partial root', 'stop STOP_PARTIAL_ROOT, no start'),
    ('CTL-recover', 'X3/step 6', 'must-pass', 'finished run without DONE.json / controller gone', 'recovered_done logged, exit 0'),
    ('CTL-fail-determinism', 'P7/step 6', 'must-fail', 'one byte of copy a 0.h5 differs / write determinism', 'stop STOP_DETERMINISM_FULL, only 00008 started'),
    ('CTL-fail-space', 'P12/step 6', 'must-fail', '/tmp3 avail below the line / disk line', 'stop STOP_PAUSE_NOT_RESTORED, no start'),
    ('CTL-fail-nobase', 'P12/step 6', 'must-fail', 'baselines file without MTR / missing baseline', 'stop STOP_NO_BASELINE, no start'),
    ('CTL-hold-cl807', 'P12/step 6', 'must-fail then pass', 'production_s20261007_r1 present, no CL807 baseline, then baseline file written / hold', 'no start while held, HOLD logged; after the baseline file, exit 0 with 6 DONE'),
    ('CTL-gate-roots', 'P12/S2-02', 'must-pass', 'seed-07/08 gate, shard-test and prep roots present, no gate process', 'exit 0, 6 DONE, no HOLD_CL807_BASELINE logged'),
    ('CTL-hold-gate', 'P12/S2-02', 'must-fail then pass', 'a gate shard process at start, removed after 4 s / gate shard running', 'no start while it runs, HOLD_CL807_GATE then CL807_GATE_CLEAR logged; exit 0 with 6 DONE'),
    ('CTL-gate-midrun', 'P12/S2-02', 'must-fail then pass', 'a gate shard appears while two roots run, removed after 5 s / gate shard running', 'no start while it runs, the running roots finish during it; exit 0 with 6 DONE'),
    ('CTL-gate-once-pass', 'P12/step 8', 'must-pass', '-', 'exit 0'),
    ('CTL-gate-once-fail', 'P12/step 8', 'must-fail', 'MTR interval +20% / breach before an lzf root', 'exit 7'),
    ('CTL-gate-once-hold', 'P12/step 8', 'must-fail', 'a gate shard process, readings otherwise clear / gate shard running', 'exit 8'),
    ('CTL-gate-shards-pass', 'P12/step 8', 'must-pass', '-', 'exit 0'),
    ('CTL-gate-shards-fail', 'P12/step 8', 'must-fail', 'a gate shard process / gate shard running', 'exit 8'),
]
CASE_IDS = [c[0] for c in CASES]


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


def cl807_tree(d, seed=True, commits=100, extra=False, gate_roots=False):
    """CL807 base with seed-06 folders; optionally the seed-07/08 gate, shard-test and prep roots; optionally a seed-07
    production root whose current share N1_a0_v2 has `commits` window pairs in the trailing hour."""
    (d / 'production_s20261006_r1').mkdir(parents=True)
    (d / 's06_production_r4').mkdir()
    if gate_roots:
        for g in ('s07_gates_r1', 's07_shard_test_r1', 's07_production_prep_r1', 's08_gates_r1', 's08_shard_test_r1'):
            (d / g).mkdir()
    if not seed:
        return d, None
    att = d / 'production_s20261007_r1'
    share = att / 'data_production' / 'N1_a0_v2'
    share.mkdir(parents=True)
    wjson(att / 'launch.json', dict(seed=20261007))
    (att / 'stdout.txt').write_text('', encoding='utf-8')
    now = time.time()
    for i in range(commits):
        for ext in ('json', 'npz'):
            p = share / ('w%05d.%s' % (i, ext)); p.write_bytes(b'x')
            os.utime(p, (now - 60 - i * (3300.0 / max(commits, 1)),) * 2)
    wjson(share / 'HEADER.json', {})
    if extra:
        for nm in ('N2_a1_S', 'N3_a0_s'):
            sh = att / 'data_production' / nm; sh.mkdir()
            for i in range(5):
                (sh / ('w%d.json' % i)).write_bytes(b'x'); (sh / ('w%d.npz' % i)).write_bytes(b'x')
        (share / 'zz_truth.json').write_bytes(b'x'); (share / 'zz_truth.npz').write_bytes(b'x')
    return d, att


def reading_row(mtr_out, base_med, cl=None):
    w = mtr_out.get('window') or {}
    row = dict(OK_RES, mtr=dict(active=mtr_out.get('active'), baseline=base_med, median=w.get('median_interval_s')))
    row['cl807'] = cl or dict(active=False)
    return row


def decide_cli(cid, row):
    lf = RH / 'lines.json'
    if not lf.exists():
        wjson(lf, LINES)
    r = call(cid + '.decide', [PY, '-I', '-B', TH, 'decide', '--row', json.dumps(row), '--lines', lf])
    m = re.search(r'S3_DECIDE (\S+)', r.stdout)
    return m.group(1) if m else None


def throttle_json(r):
    m = re.search(r'S3_THROTTLE (.*)', r.stdout)
    return json.loads(m.group(1)) if m else {}


# ------------------------------------------------------------------------------------------------ S1 reader cases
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


def cl_case(cid, d, att, baseline, extra_args=()):
    r = call(cid, [PY, '-I', '-B', TH, 'cl807', '--base', d] + (['--attempt', att, '--data', att / 'data_production'] if att else []) + list(extra_args))
    c = throttle_json(r)
    cl = dict(active=bool(c.get('seed_folders')) if not att else c.get('active'), baseline=None, rate=None)
    if att and baseline is not None:
        cl.update(baseline=baseline, rate=c['shares']['N1_a0_v2']['trailing_hour'])
    return r, c, decide_cli(cid, reading_row(mo, BASE_MED, cl))


d, att = cl807_tree(RH / 'cl807_pass', commits=100)
r, c, act = cl_case('S1-cl807-pass', d, att, 100)
record('S1-cl807-pass', act == 'CONTINUE', r.returncode, 'rate %s baseline 100 action %s' % (c['shares']['N1_a0_v2']['trailing_hour'], act))
d, att = cl807_tree(RH / 'cl807_slow', commits=80)
r, c, act = cl_case('S1-cl807-fail-rate20', d, att, 100)
record('S1-cl807-fail-rate20', act == 'REDUCE', r.returncode, 'rate %s baseline 100 action %s' % (c['shares']['N1_a0_v2']['trailing_hour'], act))
d, att = cl807_tree(RH / 'cl807_hold', commits=100)
r, c, act = cl_case('S1-cl807-hold', d, att, None)
record('S1-cl807-hold', act == 'HOLD_CL807_BASELINE', r.returncode, 'seed folders %s action %s' % (c.get('seed_folders'), act))
d, att = cl807_tree(RH / 'cl807_absent', seed=False)
r, c, act = cl_case('S1-cl807-absent', d, None, None)
record('S1-cl807-absent', c.get('active') is False and act == 'CONTINUE', r.returncode, 'active %s action %s' % (c.get('active'), act))
d, att = cl807_tree(RH / 'cl807_names', commits=10, extra=True)
r = call('S1-name-rule-r3', [PY, '-I', '-B', TH, 'cl807', '--base', d, '--attempt', att, '--data', att / 'data_production'])
c = throttle_json(r)
sh = c.get('shares', {})
record('S1-name-rule-r3', c.get('share_folders_hidden') == 1 and sh.get('N2_a1_S', {}).get('windows') == 5 and 'N3_a0_s' not in sh
       and sh.get('N1_a0_v2', {}).get('windows') == 10 and 'truth' not in r.stdout,
       r.returncode, 'hidden %s shares %s' % (c.get('share_folders_hidden'), {k: v['windows'] for k, v in sh.items()}))

s06 = RH / 'cl807_s06'
(s06 / 'data_production' / 'N1_a0_v2').mkdir(parents=True)
(s06 / 'stdout.txt').write_text('CL807_SHARE ' + json.dumps(dict(share='N1_a0_v2', rows=200, seconds=100.0, resumed_windows=0)) + '\n'
                                + 'CL807_SHARE ' + json.dumps(dict(share='N1_a1_v2', rows=900, seconds=100.0, resumed_windows=3)) + '\n', encoding='utf-8')
r = call('S1-s06-baseline', [PY, '-I', '-B', TH, 'cl807-s06', '--stdout', s06 / 'stdout.txt', '--data', s06 / 'data_production'])
c = throttle_json(r)
k = c.get('share_kinds', {}).get('N1|v2', {})
record('S1-s06-baseline', k.get('rows_per_s') == 2.0 and k.get('shares') == ['N1_a0_v2'], r.returncode, 'kinds %s' % c.get('share_kinds'))

d, _ = cl807_tree(RH / 'cl807_gate_roots', seed=False, gate_roots=True)
r, c, act = cl_case('S1-pattern-gate-roots', d, None, None)
record('S1-pattern-gate-roots', c.get('seed_folders') == [] and act == 'CONTINUE', r.returncode, 'folders %s seed folders %s action %s' % (c.get('folders'), c.get('seed_folders'), act))
r, c, act = cl_case('S1-pattern-r2-defect', d, None, None, ['--seed-pattern', R2_PATTERN])
record('S1-pattern-r2-defect', bool(c.get('seed_folders')) and act == 'HOLD_CL807_BASELINE', r.returncode, 'seed folders %s action %s' % (c.get('seed_folders'), act))

# ------------------------------------------------------------------------------------------------ gate reader cases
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

# ------------------------------------------------------------------------------------------------ clean-hour baseline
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
    root = w / 'p7' / side / 'cache_raw' / 'training-00008'
    root.mkdir(parents=True)
    (root / '0.h5').write_bytes(b'h5-00008' + (b'!' if mutate else b''))
    fl = {('k%d' % i): dict(h5_path=str(root / '0.h5')) for i in (2, 0, 1)}
    (root / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
    return str(root)


def ctl_setup(name, mtr_breach=False, baselines=None, res=None, cl_seed=False, mutate_copy=False, fail=None, pre=None, gate_roots=False, shard=False):
    w = RH / name
    w.mkdir()
    (w / 'code').mkdir()
    sl = w / 'code' / 'shards.txt'
    sl.write_text('# stand-in list\n' + '\n'.join(SHARDS6) + '\n', encoding='utf-8')
    m = mtr_files(w / 'mtr', breach=mtr_breach)
    cbase, _ = cl807_tree(w / 'cl807', seed=cl_seed, commits=100, gate_roots=gate_roots)
    wjson(w / 'code' / 'baselines.json', {'mtr': {'median_interval_s': BASE_MED}} if baselines is None else baselines)
    wjson(w / 'res.json', res or OK_RES)
    (w / 'proc').mkdir()
    for pid, argv in BASE_PROCS:
        proc_entry(w / 'proc', pid, argv)
    if shard:
        proc_entry(w / 'proc', 204, SHARD_ARGV)
    if fail:
        (w / 'fail_shards.txt').write_text(' '.join(fail))
    copies = [copy_root(w, 'a', mutate_copy), copy_root(w, 'b')]
    cfg = dict(wroot=str(w), controller_dir=str(w / 'logs' / 'full_controller'), gate_dir=str(w / 'logs' / 'lzf' / 'gate'), shard_list=str(sl),
               shard_list_sha256=sha(sl), expect_n=6, lines=LINES, initial_processes=2, root_cap=40000000000, check_s=1, poll_s=0.2,
               tmp3_mount='/tmp3', baselines=str(w / 'code' / 'baselines.json'), cl807_baseline_file=str(w / 'control' / 'cl807_baseline.json'),
               run_cmd=[PY, '-I', '-B', str(FAKE)], p7_check_cmd=[PY, '-I', '-B', str(SC), 'p7'], p7_copies=copies,
               mtr=dict(timing=str(m / 'timing_rank0.jsonl'), end_record=str(m / 'run_end_record.json'), lineage=str(m / 'RUN_LINEAGE.jsonl'),
                        alive_override='yes', hours=1.0),
               cl807=dict(base=str(cbase), seed_pattern=r'^production_s2026100[78]_r\d+$', folder_case='sensitive'),
               cl807_gate=dict(proc=str(w / 'proc'), markers=['cpu-shard']),
               resource_override=str(w / 'res.json'))
    if pre:
        pre(w)
    wjson(w / 'controller.json', cfg)
    return w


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


def run_ctl(cid, w, timeout=90):
    r = call(cid, [PY, '-B', CTL, w / 'controller.json'], env=ctl_env(w), timeout=timeout)
    return (r.returncode,) + ctl_result(w)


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
r = call('P12-audit-pass', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', tl])
rows = jl(tl)
record('P12-audit-pass', r.returncode == 0 and bool(rows) and all('cl807_gate' in x and 'gate_hold' in x for x in rows), r.returncode, 'rc %d, rows %d with gate fields' % (r.returncode, len(rows)))
k = next(i for i, x in enumerate(rows) if x['action'] == 'REDUCE')
rows[k]['action'] = 'CONTINUE'
(RH / 'throttle_altered.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in rows), encoding='utf-8')
r = call('P12-audit-fail-action', [PY, '-I', '-B', SC, 'p12', '--lines', RH / 'lines.json', '--log', RH / 'throttle_altered.jsonl'])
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

w = ctl_setup('ctl_hold', cl_seed=True)
p = subprocess.Popen([PY, '-B', str(CTL), str(w / 'controller.json')], env=ctl_env(w), stdout=open(OUTD / 'CTL-hold-cl807.txt', 'w'), stderr=subprocess.STDOUT)
time.sleep(5)
ex0, st0, th0 = ctl_result(w)
held = not any(e.get('event') == 'start' for e in st0) and any(t['action'] == 'HOLD_CL807_BASELINE' for t in th0)
att = w / 'cl807' / 'production_s20261007_r1'
wjson(w / 'control' / 'cl807_baseline.json', dict(attempt=str(att), data=str(att / 'data_production'), windows_per_hour={'N1|v2': 100}))
try:
    rc = p.wait(timeout=90)
except subprocess.TimeoutExpired:
    p.kill(); rc = -9
ex, st, th = ctl_result(w)
record('CTL-hold-cl807', held and rc == 0 and ex.get('done') == 6, rc, 'held %s then done %s stop %s' % (held, ex.get('done'), ex.get('stop')))

w = ctl_setup('ctl_gate_roots', gate_roots=True)
rc, ex, st, th = run_ctl('CTL-gate-roots', w)
record('CTL-gate-roots', rc == 0 and ex.get('done') == 6 and not any(t['action'] == 'HOLD_CL807_BASELINE' for t in th), rc,
       'done %s actions %s' % (ex.get('done'), sorted({t['action'] for t in th})))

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
record('CTL-gate-shards-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
w = ctl_setup('ctl_shards_fail', shard=True)
r = call('CTL-gate-shards-fail', [PY, '-B', CTL, w / 'controller.json', '--gate-shards-once'], env=ctl_env(w))
record('CTL-gate-shards-fail', r.returncode == 8, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ summary
missing = [c for c in CASE_IDS if c not in [x[0] for x in results]]
out = ['CL992-S3 phase B plan r3 rehearsal on stand-ins (PC, %s)' % sys.version.split()[0], 'case | row | kind | rc | satisfied when | verdict | observed']
out += ['%s | %s | %s | %s | %s | %s | %s' % x for x in results]
bad = [x for x in results if x[5] != 'SATISFIED']
out.append('cases=%d written=%d satisfied=%d not_satisfied=%d missing=%s' % (len(results), len(CASES), len(results) - len(bad), len(bad), missing))
out.append('RESULT %s' % ('PASS' if not bad and not missing else 'FAIL'))
(PB / 'records' / 'REHEARSAL_S3_r3.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
