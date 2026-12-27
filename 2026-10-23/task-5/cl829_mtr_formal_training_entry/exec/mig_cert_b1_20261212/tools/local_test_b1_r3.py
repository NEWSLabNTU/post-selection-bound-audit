"""Local synthetic rehearsal of mig_cert.py and compare_mig.py (CPU stand-in decoder, no GPU, no real weights).
usage: python -B local_test_b1.py OUT_DIR
L1 full run, all five stages complete, gpu_s within limit, exit 0.
L2 compare: run_actions rows equal entry_tp.run_window rows (formal 128, certificate 1) for every action -> all bitwise equal.
L3 compare must-fail: one trajectory value +1e-3 m -> one unequal action and max diff 1e-3; one top-1 changed -> 1 change;
   one action key changed -> not comparable (exit 4); wrong reference digest -> exit 3.
L4 slow forward with tight limits: cert8 incomplete at the stop time, the run ends by itself before term_s, exit 6.
L5 children that do not stop: kill limits end them; every child is gone at the end.
L6 wrong input digest: workers fail before the GPU phase, exit 5, no gpu_phase_start event.
L7 plan digest differs: refused.
"""
import hashlib
import io
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
B1 = HERE.parent
TREE = B1.parent / 'label_free_throughput_20261206' / 'nuplan' / 'rehearsal_4' / 'tree'
R4 = TREE / 'label_free_entry' / 'throughput'
INPUT = TREE / 'input' / 'INPUT.json'
INPUT_SHA = '4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e'
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=False)
BASE = json.loads((B1 / 'PLAN_MIG_B1_R3.json').read_text(encoding='utf-8'))
ROWS = []


def check(name, ok, seen):
    ROWS.append((name, bool(ok)))
    print('%s %s | %s' % ('PASS' if ok else 'FAIL', name, seen))


def plan(tag, **kw):
    p = dict(BASE, **kw)
    path = OUT / ('plan_%s.json' % tag)
    path.write_text(json.dumps(p, indent=1), encoding='utf-8')
    return path, hashlib.sha256(path.read_bytes()).hexdigest()


def run(tag, plan_path, plan_sha, sha=INPUT_SHA, timeout=900):
    d = OUT / tag
    cmd = [sys.executable, '-B', str(HERE / 'mig_cert_r3.py'), 'supervise', '--plan', str(plan_path), '--plan-sha256', plan_sha,
           '--input', str(INPUT), '--input-sha256', sha, '--out', str(d), '--mode', 'synthetic', '--seed', '20261006', '--r4-dir', str(R4)]
    t = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    (OUT / (tag + '.stdout')).write_text(r.stdout + '\n--- stderr\n' + r.stderr, encoding='utf-8')
    ev = [json.loads(x) for x in (d / 'EVENTS.jsonl').read_text(encoding='utf-8').splitlines()] if (d / 'EVENTS.jsonl').exists() else []
    summ = json.loads((d / 'SUMMARY_MIG.json').read_text(encoding='utf-8')) if (d / 'SUMMARY_MIG.json').exists() else {}
    return r.returncode, ev, summ, time.time() - t


def save_ref(path, out, side):
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(json.dumps(side).encode('utf-8'), dtype=np.uint8), **out)
    path.write_bytes(buf.getvalue())
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cmp_run(rundir, f, fs, c, cs, tag):
    r = subprocess.run([sys.executable, '-B', str(HERE / 'compare_mig_r3.py'), str(rundir), str(f), fs, str(c), cs, str(OUT / ('cmp_%s.json' % tag))],
                       capture_output=True, text=True, timeout=600)
    return r.returncode, [json.loads(x[4:]) for x in r.stdout.splitlines() if x.startswith('CMP ')], r.stdout + r.stderr


# L1
p, s = plan('full', build_timeout_s=300, warm_timeout_s=60, stop_new_s=400, term_s=430, kill_s=440, gpu_limit_s=450)
rc, ev, summ, wall = run('L1_full', p, s)
st = {x['name']: x for x in summ.get('stages', [])}
check('L1 full run', rc == 0 and set(st) == {'cert8', 'formal', 'formal_det', 'cert8_det', 'cert1', 'cert16'} and all(st[k].get('complete') for k in ('cert8', 'formal', 'formal_det', 'cert16')) and st['cert8_det']['rows_done'] > 0 and not any(v.get('errors') for v in st.values())
      and st['cert8']['overlap_rows_per_s'] and summ['gpu_s'] <= 450,
      'rc %s gpu_s %.1f rates %s' % (rc, summ.get('gpu_s', -1), {k: (round(v.get('end_to_end_rows_per_s') or 0, 1), v.get('rows_done')) for k, v in st.items()}))

# references made by the unchanged r4 entry on the same window
sys.path.insert(0, str(R4))
import entry_tp as E  # noqa: E402
_, wins = E.load_input(str(INPUT), INPUT_SHA)
meta, arrays, _ = wins[0]
ad = E.make_adapter(E.ROOT, 'synthetic', 20261006)
refs = {}
for tag, bs in (('formal', 128), ('certificate', 1)):
    o, side = E.run_window(ad, meta, arrays, bs)
    refs[tag] = (o, side, save_ref(OUT / ('ref_%s.npz' % tag), o, side))
F, C = OUT / 'ref_formal.npz', OUT / 'ref_certificate.npz'
rc, pairs, txt = cmp_run(OUT / 'L1_full', F, refs['formal'][2], C, refs['certificate'][2], 'equal')
check('L2 run_actions equals run_window', rc == 0 and len(pairs) == 9 and all(x['comparable'] and x['bitwise_equal_actions'] == x['actions'] and x['top1_changes'] == 0 for x in pairs),
      'rc %d %s' % (rc, [(x['rows_under_test'], x['against'], x['actions'], x['bitwise_equal_actions']) for x in pairs]))

# L3 must-fail cases
o, side, _ = refs['certificate']
o2 = {k: np.array(v, copy=True) for k, v in o.items()}
o2['traj'][5, 0, 0, 0] += 1e-3
sh = save_ref(OUT / 'ref_mut_traj.npz', o2, side)
rc, pairs, _ = cmp_run(OUT / 'L1_full', F, refs['formal'][2], OUT / 'ref_mut_traj.npz', sh, 'mut_traj')
c8 = [x for x in pairs if x['rows_under_test'] == 'cert8_certificate' and x['against'] == 'a1'][0]
check('L3a one changed trajectory is seen', c8['bitwise_equal_actions'] == c8['actions'] - 1 and abs(c8['max_abs_diff']['traj'] - 1e-3) < 1e-6, json.dumps(c8['max_abs_diff']))
o2 = {k: np.array(v, copy=True) for k, v in o.items()}
o2['top1'][7] = (int(o2['top1'][7]) + 1) % 64
sh = save_ref(OUT / 'ref_mut_top1.npz', o2, side)
rc, pairs, _ = cmp_run(OUT / 'L1_full', F, refs['formal'][2], OUT / 'ref_mut_top1.npz', sh, 'mut_top1')
c8 = [x for x in pairs if x['rows_under_test'] == 'cert8_certificate' and x['against'] == 'a1'][0]
check('L3b one top-1 change is seen', c8['top1_changes'] == 1 and c8['bitwise_equal_actions'] == c8['actions'] - 1, 'top1_changes %d' % c8['top1_changes'])
o2 = {k: np.array(v, copy=True) for k, v in o.items()}
o2['o_slot'][9] += 1
sh = save_ref(OUT / 'ref_mut_key.npz', o2, side)
rc, _, _ = cmp_run(OUT / 'L1_full', F, refs['formal'][2], OUT / 'ref_mut_key.npz', sh, 'mut_key')
check('L3c a changed action key is not comparable', rc == 4, 'rc %d' % rc)
rc, _, _ = cmp_run(OUT / 'L1_full', F, '0' * 64, C, refs['certificate'][2], 'sha')
check('L3d wrong reference digest refused', rc == 3, 'rc %d' % rc)

# L4 the stop time ends a slow run by itself
p, s = plan('slow', synthetic_forward_sleep_s=0.05, build_timeout_s=300, warm_timeout_s=60, stop_new_s=8, term_s=25, kill_s=30, gpu_limit_s=35,
            stages=[dict(BASE['stages'][0], need_s=2)])
rc, ev, summ, wall = run('L4_slow', p, s)
kinds = [e['kind'] for e in ev]
c8 = (summ.get('stages') or [{}])[0]
check('L4 stop time, partial rows, exit 6', rc == 6 and 0 < c8.get('rows_done', 0) < 3256 and c8.get('complete') is False and summ['gpu_s'] < 25
      and 'own_children_sigterm' not in kinds, 'rc %s rows %s gpu_s %.1f' % (rc, c8.get('rows_done'), summ.get('gpu_s', -1)))

# L5 children that ignore the stop file are ended by the limits
p, s = plan('stuck', synthetic_forward_sleep_s=60, build_timeout_s=300, warm_timeout_s=20, stop_new_s=22, term_s=25, kill_s=28, gpu_limit_s=40,
            stages=[dict(BASE['stages'][0], need_s=2)])
rc, ev, summ, wall = run('L5_stuck', p, s)
kinds = [e['kind'] for e in ev]
check('L5 limits end the children', rc == 6 and 'abort_in_warmup' in kinds and 'own_children_sigterm' in kinds and ev[-1]['kind'] == 'gpu_phase_end' and wall < 120,
      'rc %s kinds %s wall %.1f' % (rc, kinds, wall))

# L6 / L7
p, s = plan('badin', build_timeout_s=120)
rc, ev, summ, _ = run('L6_bad_input', p, s, sha='1' * 64)
kinds = [e['kind'] for e in ev]
check('L6 wrong input digest aborts before the GPU phase', rc == 5 and 'gpu_phase_start' not in kinds, 'rc %s kinds %s' % (rc, kinds))
rc, ev, summ, _ = run('L7_bad_plan', p, '2' * 64)
check('L7 plan digest refused', rc != 0 and not ev, 'rc %s' % rc)

# L8 an op without a deterministic kernel: the strict stages record the error, everything else still runs, exit 0
p, s = plan('failstrict', rehearsal_fail_strict=True, build_timeout_s=300, warm_timeout_s=60, stop_new_s=400, term_s=430, kill_s=440, gpu_limit_s=450)
rc, ev, summ, wall = run('L8_strict_error', p, s)
st = {x['name']: x for x in summ.get('stages', [])}
check('L8 strict error is recorded and the rest runs', rc == 0 and st['formal_det']['errors'] and st['cert8_det']['errors'] and not st['formal_det'].get('rows_done')
      and all(st[k].get('complete') for k in ('cert8', 'formal', 'cert16')) and st['cert16']['errors'] == [],
      'rc %s errors %s' % (rc, {k: len(v['errors']) for k, v in st.items()}))

# L9 a required strict stage that did not get its time makes the run incomplete
p, s = plan('nostrict', build_timeout_s=300, warm_timeout_s=60, stop_new_s=400, term_s=430, kill_s=440, gpu_limit_s=450,
            stages=[dict(x, need_s=1000) if x['name'] == 'formal_det' else x for x in BASE['stages'][:3]])
rc, ev, summ, wall = run('L9_strict_skipped', p, s)
unmet = [e['unmet'] for e in ev if e['kind'] == 'required_stages']
check('L9 a skipped strict stage is an unmet requirement', rc == 6 and unmet == [['formal_det']], 'rc %s unmet %s' % (rc, unmet))

bad = [n for n, ok in ROWS if not ok]
print('LOCAL_TEST %s rows=%d fail=%s' % ('PASS' if not bad else 'FAIL', len(ROWS), bad))
sys.exit(1 if bad else 0)
