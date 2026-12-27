"""Local test of deep_02.py on fixture records and ledgers of all four formats (research 11, 2026-12-25).
New fixture folder t1_fix/<label>; the NDPNet/DenseTNT ledger reader is replaced by a mock r9_input.py in the fixture
code folder (241 uses the bound one).  Each fixture window has one action displaced along the S0 error, so the unit
ratio of a correct run is 1.
  V1 selftest mode: rc 0, every selftest passes
  V2 rec: rc 0; A_MEAN / D_COL / D_MIN for NDPNet, AutoBot, Wayformer on stdout, none for DenseTNT; E_BIN 15 lines;
     three PROBE refused lines; DT_FILE line; the DenseTNT file holds its A_MEAN lines
  V3 led (two chunks) and merge for every model: rc 0; MERGE and C_AVG lines; no DenseTNT B_/C_ line on stdout
  V4 must fail: AutoBot stored errors in metres instead of mm -> led STOP (upper bound differs from the record)
  V5 must fail: NDPNet ledger trajectories divided by 1000 -> led STOP (representative bound violated)
  V6 must fail: a copy of deep_01.py whose sink prints DenseTNT lines -> the leak detector of V2 reports the leak
usage: python -I -B test_deep_01.py <label>"""
import csv
import hashlib
import io
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PY = sys.executable
PROG = HERE / 'deep_02.py'
SEEDS = ('20261006', '20261007', '20261008')
TEN = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
ELEVEN = ('C|F0', 'CG|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6-1se', 'M1', 'M2')
NW = 12
MOCK = r'''
import json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
H = HERE / 'inputs'
SEEDS = (20261006, 20261007, 20261008)
def roster(a, b, c, real=False):
    ordered = json.loads((HERE / 'roster.json').read_text(encoding='utf-8'))
    return {m['id']: m for m in ordered}, ordered
class Stream:
    def __init__(self, name, seed):
        self.z = np.load(HERE / ('%s_%d.npz' % (name, seed)))
        self.keys = json.loads((HERE / ('%s_%d_keys.json' % (name, seed))).read_text(encoding='utf-8'))
    def window(self, m):
        i = m['index_number']
        xy, sc, top = self.z['xy%d' % i], self.z['sc%d' % i], self.z['top%d' % i]
        return [(tuple(k), xy[j], sc[j], int(top[j])) for j, k in enumerate(self.keys[str(i)])]
def real_stream(name, seed):
    return Stream(name, seed), 'pin'
'''


def sha(b):
    return hashlib.sha256(b).hexdigest()


def enc(x, blobs):
    if isinstance(x, np.ndarray):
        blobs.append(np.ascontiguousarray(x).tobytes())
        return ['a', x.dtype.str, list(x.shape)]
    if isinstance(x, tuple):
        return ['t', [enc(v, blobs) for v in x]]
    if isinstance(x, list):
        return ['l', [enc(v, blobs) for v in x]]
    if isinstance(x, dict):
        return ['map', [[enc(k, blobs), enc(v, blobs)] for k, v in x.items()]]
    return x


def dump(z):
    blobs = []
    head = json.dumps(enc(z, blobs)).encode('utf-8')
    return len(head).to_bytes(8, 'big') + head + b''.join(blobs)


def ade(P, gt):
    return 1000.0 * np.sqrt(((P - gt) ** 2).sum(-1)).mean(-1)


def along(P, gt):
    P[1] = P[0] + 0.3 * (P[0] - gt)
    return P


def build(root, rng):
    ids = ['%x' % (0xa1000000000 + 17 * i) for i in range(NW)]
    n_occ = [1 + i % 3 for i in range(NW)]
    L = [0 if i % 4 == 0 else 1 + i % 2 for i in range(NW)]
    gt = [rng.normal(size=(30, 2)) * 5 for _ in range(NW)]
    base = [rng.normal(size=(1 + 3 + 3 * 2 + 3, 30, 2)) * 3 for _ in range(NW)]
    cfg = {}
    # ---------------- T1 (NDPNet, DenseTNT): records + mock ledger
    code = root / 'code' / 'tree' / 'm' / 'cl1257_main'
    code.mkdir(parents=True)
    (code / 'r9_input.py').write_text(MOCK, encoding='utf-8')
    (code / 'roster.json').write_text(json.dumps([dict(id=w, slots=['s'] * (1 + n_occ[i]), outside=['o'] * L[i],
                                                       index_number=i) for i, w in enumerate(ids)]), encoding='utf-8')
    for model, rr in (('NDPNet', 'ndp'), ('DenseTNT', 'dt')):
        for si, seed in enumerate(SEEDS):
            d = root / rr / 'restricted' / seed
            d.mkdir(parents=True)
            lines, arrays, keyset = [], {}, {}
            for i, w in enumerate(ids):
                n, l = n_occ[i], L[i]
                keys = [['S0', -1, -1]] + [['D', a, -1] for a in range(1, n + 1)] + [
                    ['R', a, j] for a in range(1, n + 1) for j in range(l)] + [['O', a, -1] for a in range(1, n + 1)]
                A = len(keys)
                P = along(base[i][:A] + 0.2 * rng.normal(size=(A, 30, 2)) * (si + 1), gt[i])
                xy = np.repeat(P[:, None], 6, axis=1) + rng.normal(size=(A, 6, 30, 2))
                sc = rng.random((A, 6))
                top = sc.argmax(axis=1)
                xy[np.arange(A), top] = P
                e = ade(P, gt[i])
                arrays['xy%d' % i], arrays['sc%d' % i], arrays['top%d' % i] = xy, sc, top
                keyset[str(i)] = keys
                c = float(rng.normal())
                arm = {k: c + (float(rng.normal()) if l else 0.0) for k in ELEVEN}
                n6 = c + (float(rng.normal()) if l else 0.0)
                s = c + (float(rng.normal()) if l else 0.0)
                f = dict(C_eval=c, N6=n6, S=s, W4=n6 - c, W2=s - n6, W1=s - c, W3=None, other_totals=arm,
                         S_abstain=(s == c))
                if model == 'NDPNet':
                    f.update(N6_abstain=(n6 == c), N6_projection=float(rng.normal()) if l else None)
                lines.append(json.dumps(dict(id=w, index=i, outside=['o'] * l, slots=['s'] * (1 + n),
                                             actions=keys, action_ade=[float(x) for x in e], **{'F0-29': f})))
            (d / 'actions.jsonl').write_text('\n'.join(lines) + '\n', encoding='utf-8')
            (d / 'seed.json').write_text(json.dumps(dict(gate={'pass': True}, bootstrap={'sha': 'x'})),
                                         encoding='utf-8')
            np.savez(code / ('%s_%d.npz' % (model, int(seed))), **arrays)
            (code / ('%s_%d_keys.json' % (model, int(seed)))).write_text(json.dumps(keyset), encoding='utf-8')
    cfg.update(NDP_ROOT=(root / 'ndp').as_posix(), DT_ROOT=(root / 'dt').as_posix(), T1_CODE=code.as_posix())
    # ---------------- AutoBot
    abroot = root / 'ab' / 'seed'
    cfg['AB_ROOT'] = abroot.as_posix()
    cfg['AUTOBOT'] = {}
    for si, seed in enumerate(SEEDS):
        d = abroot / seed
        d.mkdir(parents=True)
        led = os.path.normpath(str(root / 'abl' / seed))
        os.makedirs(os.path.join(led, 'w'))
        rows, wq, idx, ident, tops, offs = [], [], [], [], [], [0]
        for i, w in enumerate(ids):
            n, l = n_occ[i], L[i]
            acts = [(0, -1, -1)] + [(1, a, -1) for a in range(1, n + 1)] + [(2, a, j) for a in range(1, n + 1)
                                                                            for j in range(l)]
            A = len(acts)
            P = along(base[i][:A] + 0.3 * rng.normal(size=(A, 30, 2)), gt[i]).astype(np.float32)
            traj = np.repeat(P[:, None], 6, axis=1) + rng.normal(size=(A, 6, 30, 2)).astype(np.float32)
            probs = rng.random((A, 6)).astype(np.float32)
            top = probs.argmax(axis=1)
            traj[np.arange(A), top] = P
            e = ade(P.astype(np.float64), gt[i])
            tops.append(e)
            offs.append(offs[-1] + A)
            g = e[0] - e
            R = [k for k, a in enumerate(acts) if a[0] == 2]
            H = max(0.0, float(g[R].max())) if R else 0.0
            buf = io.BytesIO()
            np.savez(buf, traj=traj, probs=probs, top1=top.astype(np.int16), a_type=np.array([a[0] for a in acts], np.int8),
                     o_slot=np.array([a[1] for a in acts], np.int16), i_index=np.array([a[2] for a in acts], np.int32))
            b = buf.getvalue()
            (Path(led) / 'w' / (w + '.npz')).write_bytes(b)
            idx.append(dict(scenario_id=w, superset_index=i, file='w/%s.npz' % w, sha256=sha(b), actions=A))
            ident.append(dict(scenario_id=w, superset_index=i, action_ids=[list(a) for a in acts],
                              slot_ids=['s%d' % k for k in range(1 + n)], candidate_ids=['c%d' % j for j in range(l)]))
            c = float(rng.normal())
            tot = {k: c + (float(rng.normal()) if l else 0.0) for k in ('S|F0',) + TEN}
            rows.append(dict(scenario_id=w, replaceable=int(l >= 1), C_eval_minus_S0_mm=c, C_train_minus_S0_mm=c,
                             **{'%s_total_mm' % k.replace('|', '_'): v for k, v in tot.items()}))
            wq.append(dict(window_id=w, L_w=l, n_occ=n, H_top1=repr(H)))
        for name, data in (('ARM_GAINS.csv', rows), ('window_quantities.csv', wq)):
            with open(d / name, 'w', encoding='utf-8', newline='') as f:
                wr = csv.DictWriter(f, fieldnames=list(data[0]))
                wr.writeheader()
                wr.writerows(data)
        (d / 'SEED_AGGREGATES.json').write_text(json.dumps(dict(n=NW, gate={'pass': True})), encoding='utf-8')
        np.savez(d / ('store_%s.npz' % seed), top1_ade=np.concatenate(tops), offsets=np.array(offs, np.int64),
                 window_ids_json=np.frombuffer(json.dumps(ids).encode(), np.uint8))
        hb = json.dumps(dict(seed=int(seed), store='xy30')).encode()
        ib = json.dumps(idx).encode()
        tb = ('\n'.join(json.dumps(x) for x in ident) + '\n').encode()
        for name, b in (('HEADER.json', hb), ('INDEX.json', ib), ('ACTION_IDENTITIES.jsonl', tb)):
            (Path(led) / name).write_bytes(b)
        cfg['AUTOBOT'][seed] = dict(dir=led, header=sha(hb), index=sha(ib), identities=sha(tb))
    # ---------------- Wayformer
    wfroot = root / 'wf'
    cfg['WF_ROOT'] = wfroot.as_posix()
    F, cfg['WF_LEDGERS'] = {}, {}
    for si, seed in enumerate(SEEDS):
        par = os.path.normpath(str(root / 'wfl' / seed))
        led = os.path.join(par, 'ledger')
        os.makedirs(led)
        red_rows, b7, wins = [], [], []
        arms = np.zeros((NW, 18))
        for i, w in enumerate(ids):
            l = L[i]
            m = 31 if l else n_occ[i]
            slots = ['s%d' % k for k in range(m + 1)] + [None] * (31 - m)
            outs = sorted('o%d' % k for k in range(l))
            acts = [dict(kind='S0', slot=-1, candidate=-1, object_id=None, candidate_id=None)]
            acts += [dict(kind='D', slot=a, candidate=-1, object_id=slots[a], candidate_id=None) for a in range(1, m + 1)]
            acts += [dict(kind='R', slot=a, candidate=j, object_id=slots[a], candidate_id=k)
                     for a in range(1, m + 1) for j, k in enumerate(outs)]
            A = len(acts)
            P = along(rng.normal(size=(A, 30, 2)) * 3, gt[i]).astype(np.float32)
            t = rng.normal(size=(A, 6, 60, 5)).astype(np.float32)
            p = rng.random((A, 6)).astype(np.float32)
            top = p.argmax(axis=1)
            t[np.arange(A), top, :30, :2] = P
            e = ade(P.astype(np.float64), gt[i])
            g = e[0] - e
            R = [k for k, a in enumerate(acts) if a['kind'] == 'R']
            H = max(0.0, float(g[R].max())) if R else 0.0
            buf = io.BytesIO()
            np.savez(buf, trajectory=t, probability=p, top1=top.astype(np.int16))
            b = buf.getvalue()
            wid = sha(('%s%s' % (w, seed)).encode())
            (Path(led) / (wid + '.npz')).write_bytes(b)
            wins.append(dict(window_id=wid, vehicle_day=w, shard_sha256=sha(b), slot_ids=slots, candidate_ids=outs,
                             actions=acts))
            red_rows.append((tuple(slots), tuple(outs), e, e.copy(), e.copy(), np.zeros(A, np.uint8)))
            b7.append((w, l, float(e[0]), H, 0.0, None))
            arms[i] = rng.normal(size=18) if l else 0.0
        hb = json.dumps(dict(schema='cl787-ledger-v1')).encode()
        ib = json.dumps(dict(header_sha256=sha(hb), windows=sorted(wins, key=lambda r: r['window_id']))).encode()
        (Path(led) / 'HEADER.json').write_bytes(hb)
        (Path(led) / 'INDEX.json').write_bytes(ib)
        F[seed] = dict(path=par, header={'ledger/INDEX.json': sha(ib), 'ledger/HEADER.json': sha(hb)})
        cfg['WF_LEDGERS'][seed] = led
        z = (int(seed), 'draw', 'prelog', {'gate': {'pass': True}}, np.zeros(NW), 'pair', {}, 0.0, 'receipt',
             red_rows, arms, tuple(b7))
        pd = wfroot / ('WF-MAIN-CL1313-%s-a01' % seed[-2:]) / 'private'
        pd.mkdir(parents=True)
        (pd / 'REDUCED.bin').write_bytes(dump(z))
    fb = json.dumps(F).encode()
    (root / 'wfl' / 'F.json').write_bytes(fb)
    cfg.update(WF_F=os.path.normpath(str(root / 'wfl' / 'F.json')), WF_F_PIN=sha(fb))
    (root / 'cfg.json').write_text(json.dumps(cfg), encoding='utf-8')
    return root / 'cfg.json'


def run(args, cfgp, prog=PROG):
    env = dict(os.environ, DEEP_FIXTURE=str(cfgp), PYTHONIOENCODING='utf-8')
    r = subprocess.run([PY, '-I', '-B', str(prog)] + args, capture_output=True, text=True, encoding='utf-8',
                       errors='backslashreplace', env=env)
    return r.returncode, (r.stdout + r.stderr).replace('\r', '')


def rec_ok(rc, out, odir):
    """V2 detector: returns (ok, info); a DenseTNT number line on stdout counts as a leak."""
    L = out.splitlines()
    cnt = lambda p, m: sum(1 for l in L if l.startswith(p + ' ' + m + ' '))
    leak = sum(1 for l in L if ' DenseTNT ' in (' ' + l + ' ') and not l.startswith(('DT_FILE', 'A_PAIR')))
    dtf = odir / 'densetnt' / 'rec.txt'
    dtl = dtf.read_text(encoding='utf-8').splitlines() if dtf.exists() else []
    ok = (rc == 0 and all(cnt('A_MEAN', m) == 4 and cnt('D_COL', m) == 10 and cnt('D_MIN', m) == 1
                          for m in ('NDPNet', 'AutoBot', 'Wayformer'))
          and leak == 0 and sum(1 for l in L if l.startswith('E_BIN NDPNet')) == 15
          and sum(1 for l in L if l == 'PROBE refused') == 3 and any(l.startswith('DT_FILE rec') for l in L)
          and sum(1 for l in dtl if l.startswith('A_MEAN DenseTNT')) == 4 and 'OPEN_CHECK' in out)
    return ok, dict(rc=rc, leak=leak, dt_lines=len(dtl))


def main(label):
    root = HERE / 't1_fix' / label
    root.mkdir(parents=True)
    rng = np.random.default_rng(11)
    cfgp = build(root, rng)
    res = []
    rc, out = run(['selftest'], cfgp)
    (root / 'v1.txt').write_text(out, encoding='utf-8')
    res.append(('V1', rc == 0 and 'SELFTEST 15/15 PASS' in out and 'FAIL' not in out, dict(rc=rc)))
    o2 = root / 'o_rec'
    o2.mkdir()
    rc, out = run(['rec', str(o2)], cfgp)
    (root / 'v2.txt').write_text(out, encoding='utf-8')
    ok, info = rec_ok(rc, out, o2)
    res.append(('V2', ok, info))
    o3 = root / 'o_led'
    o3.mkdir()
    good, info = True, {}
    for model in ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer'):
        for k in range(2):
            rc, out = run(['led', model, str(o3), str(k), '2'], cfgp)
            (root / ('v3_%s_%d.txt' % (model, k))).write_text(out, encoding='utf-8')
            good &= rc == 0 and ('LED %s chunk %d/2' % (model, k)) in out
            info['%s%d' % (model, k)] = rc
        rc, out = run(['merge', model, str(o3), '2'], cfgp)
        (root / ('v3_%s_merge.txt' % model)).write_text(out, encoding='utf-8')
        info[model + 'm'] = rc
        lines = out.splitlines()
        if model == 'DenseTNT':
            good &= rc == 0 and not any(l.startswith(('B_', 'C_')) for l in lines) and any(
                l.startswith('DT_FILE merge_densetnt') for l in lines)
        else:
            good &= rc == 0 and any(l.startswith('MERGE %s windows=%d' % (model, NW)) for l in lines) and any(
                l.startswith('C_AVG %s' % model) for l in lines)
    res.append(('V3', good, info))
    cfg = json.loads(cfgp.read_text(encoding='utf-8'))
    sp = Path(cfg['AB_ROOT']) / SEEDS[0] / ('store_%s.npz' % SEEDS[0])
    keep = sp.read_bytes()
    with np.load(sp) as z:
        a = {k: z[k] for k in z.files}
    a['top1_ade'] = a['top1_ade'] / 1000.0
    np.savez(sp, **a)
    o4 = root / 'o_v4'
    o4.mkdir()
    rc, out = run(['led', 'AutoBot', str(o4), '0', '1'], cfgp)
    sp.write_bytes(keep)
    (root / 'v4.txt').write_text(out, encoding='utf-8')
    res.append(('V4', rc == 4 and 'STOP upper bound from the stored errors differs from the record' in out, dict(rc=rc)))
    zp = Path(cfg['T1_CODE']) / 'NDPNet_20261006.npz'
    keep = zp.read_bytes()
    with np.load(zp) as z:
        a = {k: (z[k] / 1000.0 if k.startswith('xy') else z[k]) for k in z.files}
    np.savez(zp, **a)
    o5 = root / 'o_v5'
    o5.mkdir()
    rc, out = run(['led', 'NDPNet', str(o5), '0', '1'], cfgp)
    zp.write_bytes(keep)
    (root / 'v5.txt').write_text(out, encoding='utf-8')
    res.append(('V5', rc == 4 and 'STOP representative bound violated' in out, dict(rc=rc)))
    src = PROG.read_text(encoding='utf-8')
    old = "        if model == 'DenseTNT':\n            self.dt.append(text)"
    mut = src.replace(old, "        if False:\n            self.dt.append(text)")
    mp = root / 'mutant_leak' / 'deep_02.py'
    mp.parent.mkdir()
    mp.write_text(mut, encoding='utf-8')
    o6 = root / 'o_v6'
    o6.mkdir()
    rc, out = run(['rec', str(o6)], cfgp, prog=mp)
    (root / 'v6.txt').write_text(out, encoding='utf-8')
    ok6, info6 = rec_ok(rc, out, o6)
    res.append(('V6', src.count(old) == 1 and not ok6 and info6['leak'] > 0, info6))
    for name, ok, info in res:
        print(name, 'PASS' if ok else 'FAIL', json.dumps(info, sort_keys=True))
    print('TESTS %d/%d %s' % (sum(1 for r in res if r[1]), len(res), 'PASS' if all(r[1] for r in res) else 'FAIL'))
    return 0 if all(r[1] for r in res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
