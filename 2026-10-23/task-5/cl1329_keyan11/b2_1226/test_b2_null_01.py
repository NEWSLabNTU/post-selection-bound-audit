"""Local test of b2_null_run_01.py on batch 1's fixture records and ledgers of all four formats (research 11,
2026-12-26; PC only).  The fixture comes from deep_1225/test_deep_02.py build() (new folder fix/<label>); deep_02.py is
loaded from deep_1225 by digest as on 241.  DenseTNT runs through deep_02's mock T1 reader here (fixture mode); on 241
it runs through deep_dt_b_02.b_reader.
  V1 selftest: rc 0, SELFTEST 27/27 PASS
  V2 run (two chunks) and merge for every model: rc 0; four PROBE refused lines per run; 'RUN checks passed'; for
     NDPNet, AutoBot, Wayformer 36 NULL lines and 3 TIGHT lines at merge; for DenseTNT no NULL / TIGHT / RUN-count line
     on stdout, DT_FILE lines, and its summary file holds three seeds
  V3 must fail: AutoBot stored errors in metres instead of mm -> run STOP (actual bound differs from the record H)
  V4 must fail: NDPNet ledger trajectories divided by 1000 -> run STOP (triangle check)
  V5 must fail: a copy of b2_null_run_01.py whose DenseTNT merge prints the NULL lines -> the leak detector of V2 fires
usage: python -I -B test_b2_null_01.py <label>"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W = HERE.parent / 'deep_1225'
sys.path.insert(0, str(W))
import test_deep_02 as T  # noqa: E402

PY = sys.executable
PROG = HERE / 'b2_null_run_01.py'
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')


def run(args, cfgp, prog=PROG):
    env = dict(T.os.environ, NULL_FIXTURE=str(cfgp), PYTHONIOENCODING='utf-8')
    r = subprocess.run([PY, '-I', '-B', str(prog)] + args, capture_output=True, text=True, encoding='utf-8',
                       errors='backslashreplace', env=env)
    return r.returncode, (r.stdout + r.stderr).replace('\r', '')


def leak_count(out):
    return sum(1 for l in out.splitlines() if l.startswith(('NULL ', 'TIGHT ', 'RUN DenseTNT', 'SUMMARY_FILE')))


def v2(root, cfgp, prog=PROG):
    o = root / 'o_run'
    o.mkdir()
    good, info = True, {}
    for model in MODELS:
        for k in range(2):
            rc, out = run(['run', model, str(W), str(o), str(k), '2'], cfgp, prog)
            (root / ('v2_%s_%d.txt' % (model, k))).write_text(out, encoding='utf-8')
            ok = rc == 0 and out.count('PROBE refused') == 4 and 'RUN checks passed' in out
            ok &= (leak_count(out) == 0 and 'DT_FILE chunk_%d_of_2.tsv' % k in out) if model == 'DenseTNT' else (
                ('RUN %s chunk %d/2' % (model, k)) in out)
            good &= ok
            info['%s%d' % (model, k)] = rc
        rc, out = run(['merge', model, str(W), str(o), '2'], cfgp, prog)
        (root / ('v2_%s_merge.txt' % model)).write_text(out, encoding='utf-8')
        info[model + 'm'] = rc
        L = out.splitlines()
        if model == 'DenseTNT':
            sp = o / 'densetnt' / 'null_summary.json'
            seeds = sorted(json.loads(sp.read_text(encoding='utf-8'))['seeds']) if sp.exists() else []
            info['dt_leak'] = leak_count(out)
            good &= rc == 0 and leak_count(out) == 0 and 'DT_FILE null_summary.json' in out and len(seeds) == 3
        else:
            good &= rc == 0 and sum(1 for l in L if l.startswith('NULL %s ' % model)) == 36 and sum(
                1 for l in L if l.startswith('TIGHT %s ' % model)) == 3 and ('MERGE %s checks passed' % model) in out
    return good, info


def main(label):
    root = HERE / 'fix' / label
    root.mkdir(parents=True)
    rng = np.random.default_rng(11)
    cfgp = T.build(root, rng)
    res = []
    rc, out = run(['selftest', str(W)], cfgp)
    (root / 'v1.txt').write_text(out, encoding='utf-8')
    res.append(('V1', rc == 0 and 'SELFTEST 27/27 PASS' in out and 'FAIL' not in out, dict(rc=rc)))
    good, info = v2(root, cfgp)
    res.append(('V2', good, info))
    cfg = json.loads(cfgp.read_text(encoding='utf-8'))
    sp = Path(cfg['AB_ROOT']) / T.SEEDS[0] / ('store_%s.npz' % T.SEEDS[0])
    keep = sp.read_bytes()
    with np.load(sp) as z:
        a = {k: z[k] for k in z.files}
    a['top1_ade'] = a['top1_ade'] / 1000.0
    np.savez(sp, **a)
    o3 = root / 'o_v3'
    o3.mkdir()
    rc, out = run(['run', 'AutoBot', str(W), str(o3), '0', '1'], cfgp)
    sp.write_bytes(keep)
    (root / 'v3.txt').write_text(out, encoding='utf-8')
    res.append(('V3', rc == 4 and 'STOP actual bound of the menu all differs from the record H' in out, dict(rc=rc)))
    zp = Path(cfg['T1_CODE']) / 'NDPNet_20261006.npz'
    keep = zp.read_bytes()
    with np.load(zp) as z:
        a = {k: (z[k] / 1000.0 if k.startswith('xy') else z[k]) for k in z.files}
    np.savez(zp, **a)
    o4 = root / 'o_v4'
    o4.mkdir()
    rc, out = run(['run', 'NDPNet', str(W), str(o4), '0', '1'], cfgp)
    zp.write_bytes(keep)
    (root / 'v4.txt').write_text(out, encoding='utf-8')
    res.append(('V4', rc == 4 and 'STOP triangle check: |r - e_a| above distance + 1 mm' in out, dict(rc=rc)))
    src = PROG.read_text(encoding='utf-8')
    old = "    if model == 'DenseTNT':\n        d = os.path.join(out, 'densetnt')"
    mut = src.replace(old, "    if False:\n        d = os.path.join(out, 'densetnt')")
    mp = root / 'mutant_leak' / 'b2_null_run_01.py'
    mp.parent.mkdir()
    mp.write_text(mut, encoding='utf-8')
    (mp.parent / 'null_core.py').write_bytes((HERE / 'null_core.py').read_bytes())
    o5 = root / 'o_v5'
    o5.mkdir()
    for k in range(2):
        run(['run', 'DenseTNT', str(W), str(o5), str(k), '2'], cfgp, prog=mp)
    rc, out = run(['merge', 'DenseTNT', str(W), str(o5), '2'], cfgp, prog=mp)
    (root / 'v5.txt').write_text(out, encoding='utf-8')
    res.append(('V5', src.count(old) == 1 and leak_count(out) > 0, dict(rc=rc, leak=leak_count(out))))
    for name, ok, info in res:
        print(name, 'PASS' if ok else 'FAIL', json.dumps(info, sort_keys=True))
    print('TESTS %d/%d %s' % (sum(1 for r in res if r[1]), len(res), 'PASS' if all(r[1] for r in res) else 'FAIL'))
    return 0 if all(r[1] for r in res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
