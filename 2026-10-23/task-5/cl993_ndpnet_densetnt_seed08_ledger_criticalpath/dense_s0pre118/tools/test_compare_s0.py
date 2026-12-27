"""Stand-in test of compare_s0.py on synthetic rows over the real window table (no model output, no server file).
Usage: python -B test_compare_s0.py <new work dir>. Case A: small noise, three planted differences per seed, must PASS and
count them. Cases B-F: one single-field violation each in the files, each must end FAIL or stop."""
import gzip, hashlib, json, shutil, sqlite3, struct, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]
TAB = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
EXP = H / 'code/expected_01.json'; R4 = 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
W = Path(sys.argv[1]); W.mkdir(parents=True)
rows = [json.loads(x) for x in TAB.read_text().splitlines()]; weights = json.loads(EXP.read_text())['weights']
rng = np.random.default_rng(1)
TSHA = hashlib.sha256(TAB.read_bytes()).hexdigest()


def case(d, drop=False, wrong_weight=False, swap=False, run_entry=R4, dup_window=False):
    (d / 'rows').mkdir(parents=True); truth = {}
    for seed, names in ((20261006, ('s0_06a', 's0_06b')), (20261007, ('s0_07',)), (20261008, ('s0_08',))):
        led, rr = [], []
        for n, r in enumerate(sorted(rows, key=lambda r: r['window_id'])):
            xy = np.cumsum(rng.normal(size=(6, 60, 2)), 1) + rng.uniform(-8000, 8000, 2); sc = rng.normal(size=6)
            b = xy[:, :30] + rng.uniform(-1e-6, 1e-6, (6, 30, 2)); s2 = sc.copy()
            if n == 10: b[3, 7, 1] += 5e-3
            if n == 11: b[int(sc.argmax()), 29, 0] += 2.5
            if n == 12: s2[(int(sc.argmax()) + 1) % 6] = sc.max() + 1
            led.append([['densetnt', seed, weights[str(seed)]['sha256'], r['window_id'], r['sdc_id'], r['anchor'], 'S0', json.dumps(r['roster']), None, None, int(sc.argmax())], xy.tobytes(), sc.tobytes()])
            rr.append((r['window_id'], 'S0', int(s2.argmax()), np.ascontiguousarray(b).tobytes(), s2.tobytes()))
        if seed == 20261007:
            if drop: led.pop(100)
            if wrong_weight: led[5][0][2] = '0' * 64
            if swap: led[20][0][3], led[21][0][3] = led[21][0][3], led[20][0][3]
            if dup_window: rr[40] = (rr[40][0], 'D:1') + rr[40][2:]
        h = hashlib.sha256()
        with gzip.open(d / f'rows/s0_rows_{seed}.gz', 'wb', compresslevel=1) as g:
            for head, x, s in led:
                hb = json.dumps(head).encode(); rec = struct.pack('<III', len(hb), len(x), len(s)) + hb + x + s; g.write(rec)
        (d / f'rows/s0_meta_{seed}.json').write_text(json.dumps(dict(seed=seed, checkpoint_sha256=weights[str(seed)]['sha256'], action_table_sha256=TSHA)))
        for name in names:
            (d / name).mkdir(); p = d / name / 'S0_0.sqlite'; db = sqlite3.connect(p)
            db.execute('CREATE TABLE metadata (key TEXT, value TEXT)'); db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB)')
            m = dict(seed=seed, checkpoint_sha256=weights[str(seed)]['sha256'], n0_sha256=run_entry if seed == 20261007 else R4, predictor='model', action_table_sha256=TSHA, product='S0')
            db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in m.items()]); db.executemany('INSERT INTO rows VALUES (?,?,?,?,?)', rr); db.commit(); db.close()
            (d / name / 'receipt.json').write_text(json.dumps(dict(arms=dict(S0_0=dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest())), n0_sha256=m['n0_sha256'])))


def go(d):
    p = subprocess.run([sys.executable, '-B', str(H / 'tools/compare_s0.py'), '--table', str(TAB), '--runs', str(d), '--rows', str(d / 'rows'), '--expected', str(EXP), '--r4', R4, '--out', str(d / 'OUT')],
                       capture_output=True, encoding='utf-8')
    return p.returncode, p.stdout + p.stderr


ok = True
for name, kw, want in (('A', {}, 0), ('B_missing_row', dict(drop=True), 1), ('C_wrong_weight', dict(wrong_weight=True), 1), ('D_swapped', dict(swap=True), 1),
                       ('E_old_entry', dict(run_entry='5' * 64), 1), ('F_wrong_key', dict(dup_window=True), 1)):
    case(W / name, **kw); rc, out = go(W / name); good = rc == want
    if name == 'A':
        res = json.loads((W / 'A/OUT.json').read_text())
        for s in ('20261006', '20261007', '20261008'):
            good &= res[s]['over']['0.001'] == 2 and res[s]['top_differs'] == 1 and res[s]['gate_R_fail'] == 3 and res[s]['bitwise_equal'] == 0
        good &= res['self_06']['bitwise_equal'] == 5858 and out.count('fails as required') == 13
        print(out)
    else:
        print(name, out.strip().splitlines()[-1][:300])
    print(f'CASE {name} exit {rc} expected {want} {"PASS" if good else "FAIL"}'); ok &= good
    if name != 'A':
        shutil.rmtree(W / name / 'rows')
print('TEST_COMPARE', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
