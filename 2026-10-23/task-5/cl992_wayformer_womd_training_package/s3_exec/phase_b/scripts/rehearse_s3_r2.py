#!/usr/bin/env python3
"""CL992-S3 phase B: stand-in rehearsal of the plan revision r2 (ACCEPTANCE_PLAN_S3_r2.md) on the PC.

Each case is written below before the run with its plan row, its kind and, for a must-fail, the single field it violates
and the category of the injected fault, and the outcome that satisfies it (an exit code, a throttle action, or a
controller stop reason).  Stand-ins live under phase_b/rehearsal_r2/ (must not exist yet); outputs under
phase_b/records/rehearsal_r2_out/; summary phase_b/records/REHEARSAL_S3_r2.txt.
P5 cases use the documents the producer s3_config_wf.py printed in its read-only run on 142 (S3_PRINT_ONLY=1), and
CL211's resolved config as phase A read it on 241 (#6112, womd_resolved.json 00008, sha 48e87fe5...).
Run:  python -I -B rehearse_s3_r2.py <phase_b dir> <ssh142 stdout of the P5 print run> <241 stdout #6112>
"""
import base64, hashlib, io, json, os, pickle, re, shutil, subprocess, sys, tarfile, time
from pathlib import Path

PB = Path(sys.argv[1]).resolve()
P5LOG, L6112 = Path(sys.argv[2]), Path(sys.argv[3])
S = PB / 'scripts'
SC, TH, CTL, RL, MD = S / 's3checks_r2.py', S / 's3_throttle.py', S / 's3_controller_wf.py', S / 's3_relist.py', S / 'make_deploy_142.py'
RH, OUTD = PB / 'rehearsal_r2', PB / 'records' / 'rehearsal_r2_out'
RH.mkdir(exist_ok=False)
OUTD.mkdir(exist_ok=False)
PY = sys.executable
LINES = dict(tmp3_line=510000000000, mem_reserve=90000000000)
OK_RES = dict(tmp3_avail=2600000000000, mem_avail=450000000000)
results = []

# id, row, kind, injected field / category, satisfied when   (written before the run)
CASES = [
    ('S1-mtr-pass', 'P12/S1', 'must-pass', '-', 'action CONTINUE'),
    ('S1-mtr-fail-supply20', 'P12/S1', 'must-fail', 'supply wait (before_batch_s) raised so the step interval is +20%, batch_s unchanged / MTR slowdown', 'action REDUCE and median batch_s within 1% of the baseline hour'),
    ('S1-mtr-lapse', 'P12/S1', 'info', 'run_end_record.json present / MTR ended', 'active false, action CONTINUE'),
    ('S1-mtr-nobase', 'P12/S1', 'must-fail', 'MTR active, no baseline / missing baseline', 'action STOP_NO_BASELINE'),
    ('S1-cl807-pass', 'P12/S1', 'must-pass', '-', 'action CONTINUE'),
    ('S1-cl807-fail-rate20', 'P12/S1', 'must-fail', 'commit rate -20% in the current share / CL807 slowdown', 'action REDUCE'),
    ('S1-cl807-hold', 'P12/S1', 'must-fail', 'seed-07 folder present, no CL807 baseline / missing baseline', 'action HOLD_CL807_BASELINE'),
    ('S1-cl807-absent', 'P12/S1', 'info', 'no seed-07/08 folder / object absent', 'active false, action CONTINUE'),
    ('S1-name-rule', 'P12/S1', 'must-fail', 'share folder N2_a1_S and a window pair named *truth* / name rule', 'N2_a1_S not entered (hidden 1) and the truth pair not counted'),
    ('S1-s06-baseline', 'P12/S1', 'must-pass', 'one resumed share in the stand-in / resumed share left out', 'kind N1|v2 rows/s = 2.0 from the non-resumed share only'),
    ('CTL-pass', 'P12/step 6', 'must-pass', '-', 'exit 0, 6 of 6 DONE, 00008 alone first, determinism gate PASS before the second start'),
    ('CTL-fail-reduce', 'P12/step 6', 'must-fail', 'MTR interval +20% at every check / breach windows', 'stop PAUSED_AT_ZERO, REDUCE logged, fewer than 6 DONE'),
    ('P12-audit-pass', 'P12', 'must-pass', '-', 'exit 0 on the throttle log of CTL-fail-reduce'),
    ('P12-audit-fail-action', 'P12', 'must-fail', 'one REDUCE row of that log rewritten as CONTINUE / action not taken', 'exit 3'),
    ('CTL-fail-shard', 'P6/step 6', 'must-fail', 'writer run of the third shard exits 1 / writer failure', 'stop STOP_SHARD, no start after the failure'),
    ('CTL-fail-partial', 'X3/step 6', 'must-fail', 'run directory without pilot_result.json / partial root', 'stop STOP_PARTIAL_ROOT, no start'),
    ('CTL-recover', 'X3/step 6', 'must-pass', 'finished run without DONE.json (exit 0, receipt PASS, digests equal) / controller gone', 'recovered_done logged, exit 0'),
    ('CTL-fail-determinism', 'P7/step 6', 'must-fail', 'one byte of copy a 0.h5 differs / write determinism', 'stop STOP_DETERMINISM_FULL, only 00008 started'),
    ('CTL-fail-space', 'P12/step 6', 'must-fail', '/tmp3 avail below the line / disk line', 'stop STOP_PAUSE_NOT_RESTORED, no start'),
    ('CTL-fail-nobase', 'P12/step 6', 'must-fail', 'baselines file without MTR / missing baseline', 'stop STOP_NO_BASELINE, no start'),
    ('CTL-hold-cl807', 'P12/step 6', 'must-fail then pass', 'seed-07 folder present, no CL807 baseline, then baseline file written / hold', 'no start while held, HOLD logged; after the baseline file, exit 0 with 6 DONE'),
    ('CTL-gate-once-pass', 'P12/step 8', 'must-pass', '-', 'exit 0'),
    ('CTL-gate-once-fail', 'P12/step 8', 'must-fail', 'MTR interval +20% / breach before an lzf root', 'exit 7'),
    ('S6-pass', 'P5/S6', 'must-pass', '-', 'exit 0'),
    ('S6-fail-omit', 'P5/S6', 'must-fail', 'past_len (read by base_dataset.py) left out of the key set / key set', 'exit 3'),
    ('P5-pass', 'P5', 'must-pass', '-', 'exit 0'),
    ('P5-fail-roads', 'P5', 'must-fail', 'max_num_roads 256 in the new resolved config / writer config', 'exit 3'),
    ('P5-fail-pastlen', 'P5', 'must-fail', 'past_len 22 in the new resolved config / writer config', 'exit 3'),
    ('P6-names-pass', 'P6', 'must-pass', '-', 'exit 0'),
    ('P6-names-fail-third', 'P6', 'must-fail', 'a ValueError among the exception details / skip rule', 'exit 3'),
    ('P10-pass', 'P10', 'must-pass', '-', 'exit 0'),
    ('P10-fail-membership', 'P10', 'must-fail', 'one membership problem in the reader receipt / membership', 'exit 3'),
    ('P10-fail-raw', 'P10', 'must-fail', 'one h5 path under the raw cache / raw root read', 'exit 3'),
    ('P10-fail-omit', 'P10', 'must-fail', 'last root missing from roots_in_order / omitted root', 'exit 3'),
    ('RELIST-pass', 'P9', 'must-pass', '-', 'relist exit 0, then p9 (pickle) exit 0'),
    ('RELIST-fail-foreign', 'P9', 'must-fail', 'one raw file_list entry outside <raw>/0.h5 / foreign path', 'relist exit 1 (refused)'),
    ('P9-fail-swap', 'P9', 'must-fail', 'two lzf file_list entries swapped after relist / order', 'exit 3'),
    ('DEPLOY-pass', 'S4', 'must-pass', '-', 'builder exit 0; the tar in the script holds the three files with their digests'),
    ('DEPLOY-fail-sha', 'S4', 'must-fail', 'one expected digest altered in the manifest / code identity', 'builder exit 1 (REFUSED)'),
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


def cl807_tree(d, seed=True, commits=100, extra=False):
    """CL807 base with seed-06 folders, optionally a seed-07 attempt whose current share N1_a0_v2 has `commits` window
    pairs in the trailing hour (mtimes spread over the last 55 minutes)."""
    (d / 'production_s20261006_r1').mkdir(parents=True)
    (d / 's06_production_r4').mkdir()
    if not seed:
        return d, None
    att = d / 's07_production_r1'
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
        sh = att / 'data_production' / 'N2_a1_S'; sh.mkdir()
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


def cl_case(cid, d, att, baseline):
    r = call(cid, [PY, '-I', '-B', TH, 'cl807', '--base', d] + (['--attempt', att, '--data', att / 'data_production'] if att else []))
    c = throttle_json(r)
    cl = dict(active=c.get('active'), baseline=None, rate=None)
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
r = call('S1-name-rule', [PY, '-I', '-B', TH, 'cl807', '--base', d, '--attempt', att, '--data', att / 'data_production'])
c = throttle_json(r)
record('S1-name-rule', c.get('share_folders_hidden') == 1 and 'N2_a1_S' not in c.get('shares', {}) and c['shares']['N1_a0_v2']['windows'] == 10 and 'truth' not in r.stdout,
       r.returncode, 'hidden %s shares %s windows %s' % (c.get('share_folders_hidden'), sorted(c.get('shares', {})), c['shares']['N1_a0_v2']['windows']))

s06 = RH / 'cl807_s06'
(s06 / 'data_production' / 'N1_a0_v2').mkdir(parents=True)
(s06 / 'stdout.txt').write_text('CL807_SHARE ' + json.dumps(dict(share='N1_a0_v2', rows=200, seconds=100.0, resumed_windows=0)) + '\n'
                                + 'CL807_SHARE ' + json.dumps(dict(share='N1_a1_v2', rows=900, seconds=100.0, resumed_windows=3)) + '\n', encoding='utf-8')
r = call('S1-s06-baseline', [PY, '-I', '-B', TH, 'cl807-s06', '--stdout', s06 / 'stdout.txt', '--data', s06 / 'data_production'])
c = throttle_json(r)
k = c.get('share_kinds', {}).get('N1|v2', {})
record('S1-s06-baseline', k.get('rows_per_s') == 2.0 and k.get('shares') == ['N1_a0_v2'], r.returncode, 'kinds %s' % c.get('share_kinds'))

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


def ctl_setup(name, mtr_breach=False, baselines=None, res=None, cl_seed=False, mutate_copy=False, fail=None, pre=None):
    w = RH / name
    w.mkdir()
    (w / 'code').mkdir()
    sl = w / 'code' / 'shards.txt'
    sl.write_text('# stand-in list\n' + '\n'.join(SHARDS6) + '\n', encoding='utf-8')
    m = mtr_files(w / 'mtr', breach=mtr_breach)
    cbase, _ = cl807_tree(w / 'cl807', seed=cl_seed, commits=100)
    wjson(w / 'code' / 'baselines.json', {'mtr': {'median_interval_s': BASE_MED}} if baselines is None else baselines)
    wjson(w / 'res.json', res or OK_RES)
    if fail:
        (w / 'fail_shards.txt').write_text(' '.join(fail))
    copies = [copy_root(w, 'a', mutate_copy), copy_root(w, 'b')]
    cfg = dict(wroot=str(w), controller_dir=str(w / 'logs' / 'full_controller'), gate_dir=str(w / 'logs' / 'lzf' / 'gate'), shard_list=str(sl),
               shard_list_sha256=sha(sl), expect_n=6, lines=LINES, initial_processes=2, root_cap=40000000000, check_s=1, poll_s=0.2,
               tmp3_mount='/tmp3', baselines=str(w / 'code' / 'baselines.json'), cl807_baseline_file=str(w / 'control' / 'cl807_baseline.json'),
               run_cmd=[PY, '-I', '-B', str(FAKE)], p7_check_cmd=[PY, '-I', '-B', str(SC), 'p7'], p7_copies=copies,
               mtr=dict(timing=str(m / 'timing_rank0.jsonl'), end_record=str(m / 'run_end_record.json'), lineage=str(m / 'RUN_LINEAGE.jsonl'),
                        alive_override='yes', hours=1.0),
               cl807=dict(base=str(cbase), seed_pattern=r'(s0?7|20261007|s0?8|20261008)', folder_case='insensitive'),
               resource_override=str(w / 'res.json'))
    if pre:
        pre(w)
    wjson(w / 'controller.json', cfg)
    return w


def ctl_env(w):
    return dict(os.environ, S3_FAKE_W=str(w), PYTHONIOENCODING='utf-8')


def ctl_result(w):
    d = w / 'logs' / 'full_controller'
    ex = json.loads((d / 'exit.json').read_text()) if (d / 'exit.json').exists() else {}
    st = [json.loads(l) for l in (d / 'status.jsonl').read_text().splitlines()] if (d / 'status.jsonl').exists() else []
    th = [json.loads(l) for l in (d / 'throttle.jsonl').read_text().splitlines()] if (d / 'throttle.jsonl').exists() else []
    return ex, st, th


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
record('P12-audit-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
rows = [json.loads(l) for l in tl.read_text().splitlines()]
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
att = w / 'cl807' / 's07_production_r1'
wjson(w / 'control' / 'cl807_baseline.json', dict(attempt=str(att), data=str(att / 'data_production'), windows_per_hour={'N1|v2': 100}))
try:
    rc = p.wait(timeout=90)
except subprocess.TimeoutExpired:
    p.kill(); rc = -9
ex, st, th = ctl_result(w)
record('CTL-hold-cl807', held and rc == 0 and ex.get('done') == 6, rc, 'held %s then done %s stop %s' % (held, ex.get('done'), ex.get('stop')))

w = ctl_setup('ctl_gate_pass')
r = call('CTL-gate-once-pass', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
record('CTL-gate-once-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
w = ctl_setup('ctl_gate_fail', mtr_breach=True)
r = call('CTL-gate-once-fail', [PY, '-B', CTL, w / 'controller.json', '--gate-once'], env=ctl_env(w))
record('CTL-gate-once-fail', r.returncode == 7, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ S6 and P5
CB = PB / 'code_from_142' / 'unitraj'
wcfg = json.loads(Path('D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/versions/inputs/wayformer_read_config.json').read_text())
wcfg.update(method={'model_name': 'autobot'}, max_num_agents=15, max_num_roads=256, max_points_per_lane=20)  # stand-in for W.CONFIG
wjson(RH / 'w_config_standin.json', wcfg)
keys = RH / 'keyset.txt'
r0 = call('S6-derive', [PY, '-I', '-B', SC, 'keyset', '--base-dataset', CB / 'datasets' / 'base_dataset.py', '--extra', '%s=config' % (CB / 'datasets' / 'wayformer_dataset.py'),
                        '--w-config', RH / 'w_config_standin.json', '--out', keys])
r = call('S6-pass', [PY, '-I', '-B', SC, 'keyset', '--base-dataset', CB / 'datasets' / 'base_dataset.py', '--extra', '%s=config' % (CB / 'datasets' / 'wayformer_dataset.py'),
                     '--w-config', RH / 'w_config_standin.json', '--check', keys])
record('S6-pass', r0.returncode == 0 and r.returncode == 0, r.returncode, 'derive rc %d check rc %d' % (r0.returncode, r.returncode))
k2 = RH / 'keyset_omit.txt'
k2.write_text(''.join(l + '\n' for l in keys.read_text(encoding='utf-8').splitlines() if l.strip() != 'past_len'), encoding='utf-8')
r = call('S6-fail-omit', [PY, '-I', '-B', SC, 'keyset', '--base-dataset', CB / 'datasets' / 'base_dataset.py', '--extra', '%s=config' % (CB / 'datasets' / 'wayformer_dataset.py'),
                          '--w-config', RH / 'w_config_standin.json', '--check', k2])
record('S6-fail-omit', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)


def blocks(path, pat_begin, pat_end):
    out, lines = {}, path.read_text(encoding='utf-8', errors='replace').splitlines()
    for i, l in enumerate(lines):
        m = re.match(pat_begin, l)
        if m:
            j = next(k for k in range(i + 1, len(lines)) if re.match(pat_end % re.escape(m.group('name')), lines[k]))
            out[m.group('name')] = (m.groupdict().get('sha'), lines[i + 1:j])
    return out


p5 = blocks(P5LOG, r'=== (?P<name>\S+\.json) sha256=(?P<sha>[0-9a-f]{64}) BEGIN$', r'=== %s END$')
p5dir = RH / 'p5_142'
p5dir.mkdir()
p5ok = True
for name in ('nuplan_values.json', 'womd_values.json', 'nuplan_resolved.json', 'womd_resolved.json', 'config_audit.json'):
    h, body = p5[name]
    text = '\n'.join(body)
    p5ok = p5ok and hashlib.sha256(text.encode('ascii')).hexdigest() == h
    (p5dir / name).write_text(text, encoding='utf-8')
lg = L6112.read_text(encoding='utf-8', errors='replace').splitlines()
i = lg.index('=== womd_resolved.json 00008 BEGIN'); j = lg.index('=== womd_resolved.json 00008 END')
cl_text = '\n'.join(lg[i + 1:j])
cl_ok = any(hashlib.sha256((cl_text + t).encode('utf-8')).hexdigest() == '48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5' for t in ('', '\n'))
(p5dir / 'cl211_womd_resolved.json').write_text(cl_text, encoding='utf-8')


def p5_call(cid, new_resolved):
    return call(cid, [PY, '-I', '-B', SC, 'p5', '--base-raw', p5dir / 'nuplan_values.json', '--new-raw', p5dir / 'womd_values.json',
                      '--base-resolved', p5dir / 'nuplan_resolved.json', '--new-resolved', new_resolved,
                      '--cl211-resolved', p5dir / 'cl211_womd_resolved.json', '--prep-keys', keys, '--prep-keys-sha', sha(keys)])


r = p5_call('P5-pass', p5dir / 'womd_resolved.json')
record('P5-pass', r.returncode == 0 and p5ok and cl_ok, r.returncode, 'printed digests match %s, CL211 copy digest 48e87fe5 match %s' % (p5ok, cl_ok))
for cid, key, val in (('P5-fail-roads', 'max_num_roads', 256), ('P5-fail-pastlen', 'past_len', 22)):
    d = json.loads((p5dir / 'womd_resolved.json').read_text())
    d[key] = val
    wjson(p5dir / (cid + '.json'), d)
    r = p5_call(cid, p5dir / (cid + '.json'))
    record(cid, r.returncode == 3, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ P6 receipt names
U = '/u'
reg = dict(type='IndexError', message='index 0 is out of bounds for axis 0 with size 0',
           location=[dict(file=U + '/unitraj/datasets/base_dataset.py', line=127, function='process_data_chunk'),
                     dict(file=U + '/unitraj/datasets/common_utils.py', line=197, function='find_true_segments'),
                     dict(file=U + '/unitraj/datasets/common_utils.py', line=197, function='<listcomp>')])
rc6 = dict(status='PASS', converted=5, scenarios=5, trajectory_filter_calls=5, scene_reads=5, exception_details=[reg], preprocess_skipped=1,
           successful_scenes=4, samples=40, sample_records=40)
wjson(RH / 'p6_pass.json', rc6)
r = call('P6-names-pass', [PY, '-I', '-B', SC, 'p6', '--receipt', RH / 'p6_pass.json', '--unitraj-root', U])
record('P6-names-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
bad = dict(rc6, exception_details=[reg, dict(type='ValueError', message='x', location=reg['location'])], preprocess_skipped=2, successful_scenes=3)
wjson(RH / 'p6_third.json', bad)
r = call('P6-names-fail-third', [PY, '-I', '-B', SC, 'p6', '--receipt', RH / 'p6_third.json', '--unitraj-root', U])
record('P6-names-fail-third', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ P10 receipt
Z = '/w/cache_lzf/training-'
sh3 = ['00008', '00020', '00024']
(RH / 'p10').mkdir()
(RH / 'p10' / 'shards.txt').write_text('# s\n' + '\n'.join(sh3) + '\n', encoding='utf-8')
(RH / 'p10' / 'roots.txt').write_text(''.join(Z + s + '\n' for s in sh3), encoding='utf-8')
written = {Z + s: 10 + i for i, s in enumerate(sh3)}
wjson(RH / 'p10' / 'written.json', written)
good = dict(roots_in_order=[Z + s for s in sh3], per_root=dict(written), total_read=sum(written.values()), h5_paths_seen=[Z + s + '/0.h5' for s in sh3],
            membership_problems=[], shuffle_problems=[], map_problems=[])


def p10(cid, rcpt):
    wjson(RH / 'p10' / (cid + '.json'), rcpt)
    return call(cid, [PY, '-I', '-B', SC, 'p10', '--roots', RH / 'p10' / 'roots.txt', '--shard-list', RH / 'p10' / 'shards.txt', '--receipt', RH / 'p10' / (cid + '.json'),
                      '--written-counts', RH / 'p10' / 'written.json', '--raw-prefix', '/w/cache_raw/', '--expect-n', '3'])


r = p10('P10-pass', good); record('P10-pass', r.returncode == 0, r.returncode, 'rc %d' % r.returncode)
r = p10('P10-fail-membership', dict(good, membership_problems=['training-00020: 1 missing'])); record('P10-fail-membership', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)
r = p10('P10-fail-raw', dict(good, h5_paths_seen=good['h5_paths_seen'][:2] + ['/w/cache_raw/training-00024/0.h5'])); record('P10-fail-raw', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)
r = p10('P10-fail-omit', dict(good, roots_in_order=good['roots_in_order'][:2])); record('P10-fail-omit', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ relist + P9 (pickle)
import numpy as np
raw, lzf = RH / 'relist' / 'raw', RH / 'relist' / 'lzf'
raw.mkdir(parents=True); lzf.mkdir(parents=True)
recs = {('womd-0-%d-0' % i): {'obj_trajs': np.arange(6, dtype=np.float32).reshape(2, 3) + i} for i in (3, 1, 2)}
(raw / '0.pkl').write_bytes(pickle.dumps(recs)); (lzf / '0.pkl').write_bytes(pickle.dumps(recs))
rawp = str(raw).replace('\\', '/')
fl = {k: dict(h5_path=rawp + '/0.h5', kalman_difficulty=1.0) for k in recs}
(raw / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
lzfp = str(lzf).replace('\\', '/')
r1 = call('RELIST-pass.relist', [PY, '-I', '-B', RL, rawp, lzfp])
r = call('RELIST-pass', [PY, '-I', '-B', SC, 'p9', '--raw-root', rawp, '--lzf-root', lzfp, '--format', 'pickle'])
record('RELIST-pass', r1.returncode == 0 and r.returncode == 0, r.returncode, 'relist rc %d p9 rc %d' % (r1.returncode, r.returncode))
raw2, lzf2 = RH / 'relist2' / 'raw', RH / 'relist2' / 'lzf'
raw2.mkdir(parents=True); lzf2.mkdir(parents=True)
fl2 = dict(fl); fl2['womd-0-1-0'] = dict(h5_path='/elsewhere/0.h5', kalman_difficulty=1.0)
(raw2 / 'file_list.pkl').write_bytes(pickle.dumps(fl2, protocol=pickle.HIGHEST_PROTOCOL))
r = call('RELIST-fail-foreign', [PY, '-I', '-B', RL, str(raw2).replace('\\', '/'), str(lzf2).replace('\\', '/')])
record('RELIST-fail-foreign', r.returncode == 1 and not (lzf2 / 'file_list.pkl').exists(), r.returncode, 'rc %d' % r.returncode)
v = pickle.loads((lzf / 'file_list.pkl').read_bytes())
ks = list(v); ks[0], ks[1] = ks[1], ks[0]
sw = RH / 'relist' / 'lzf_swapped'; sw.mkdir()
(sw / '0.pkl').write_bytes(pickle.dumps(recs))
swp = str(sw).replace('\\', '/')
(sw / 'file_list.pkl').write_bytes(pickle.dumps({k: dict(v[k], h5_path=swp + '/0.h5') for k in ks}, protocol=pickle.HIGHEST_PROTOCOL))
r = call('P9-fail-swap', [PY, '-I', '-B', SC, 'p9', '--raw-root', rawp, '--lzf-root', swp, '--format', 'pickle'])
record('P9-fail-swap', r.returncode == 3, r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ deploy builder
dd = RH / 'deploy'; dd.mkdir()
items = []
for n, b in (('a.py', b'print(1)\n'), ('E/b.py', b'x = 2\n'), ('c.json', b'{}\n')):
    p = dd / 'src' / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
    items.append(dict(name=n, src=str(p), sha256=hashlib.sha256(b).hexdigest()))
wjson(dd / 'm_ok.json', dict(items=items, first=True))
r = call('DEPLOY-pass', [PY, '-I', '-B', MD, dd / 'm_ok.json', dd / 'deploy_ok.sh'])
ok = r.returncode == 0
if ok:
    t = (dd / 'deploy_ok.sh').read_text().splitlines()
    i = t.index("base64 -d <<'B64EOF' | tar -C $W/code -xf -"); j = t.index('B64EOF', i + 1)
    with tarfile.open(fileobj=io.BytesIO(base64.b64decode(''.join(t[i + 1:j])))) as tf:
        got = {m.name: hashlib.sha256(tf.extractfile(m).read()).hexdigest() for m in tf.getmembers() if m.isfile()}
    ok = got == {x['name']: x['sha256'] for x in items} and 'test ! -e $W' in '\n'.join(t)
record('DEPLOY-pass', ok, r.returncode, 'rc %d tar digests equal %s' % (r.returncode, ok))
bad_items = [dict(items[0], sha256='0' * 64)] + items[1:]
wjson(dd / 'm_bad.json', dict(items=bad_items, first=True))
r = call('DEPLOY-fail-sha', [PY, '-I', '-B', MD, dd / 'm_bad.json', dd / 'deploy_bad.sh'])
record('DEPLOY-fail-sha', r.returncode == 1 and 'REFUSED' in (r.stdout + r.stderr) and not (dd / 'deploy_bad.sh').exists(), r.returncode, 'rc %d' % r.returncode)

# ------------------------------------------------------------------------------------------------ summary
missing = [c for c in CASE_IDS if c not in [x[0] for x in results]]
out = ['CL992-S3 phase B plan r2 rehearsal on stand-ins (PC, %s)' % sys.version.split()[0], 'case | row | kind | rc | satisfied when | verdict | observed']
out += ['%s | %s | %s | %s | %s | %s | %s' % x for x in results]
bad = [x for x in results if x[5] != 'SATISFIED']
out.append('cases=%d written=%d satisfied=%d not_satisfied=%d missing=%s' % (len(results), len(CASES), len(results) - len(bad), len(bad), missing))
out.append('RESULT %s' % ('PASS' if not bad and not missing else 'FAIL'))
(PB / 'records' / 'REHEARSAL_S3_r2.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
