# Research 11, SUPP_KEYAN11_243_NDPNET_TABLES2_20261220 (6f176f41), step 0 part 2: read-only facts on 243. Reads only folders of the access block; writes nothing.
M=/mnt/disk1/thsxw; J=$M/cl1180_ndpnet_n1zero243; E=$M/ndpnet_densetnt_evalprep_20261203; S8=${E}_s08_20261211; P=$E/venv/bin/python
date -Is
"$P" -B - <<'EOF'
import json, sqlite3, time
from pathlib import Path
import numpy as np
M = Path('/mnt/disk1/thsxw'); J = M / 'cl1180_ndpnet_n1zero243'; R = M / 'k11_ndp_replay_20261219/real/runs'; F = M / 'k11_ndp_fourwin_20261219'
ro = lambda p: sqlite3.connect(f'file:{p}?mode=ro', uri=True)
for s in (20261006, 20261007, 20261008):
    z = np.load(J / f's0/formal_s0_{s}.npz'); print('S0', s, {k: (str(z[k].dtype), z[k].shape) for k in z.files}); print('   ', json.dumps(json.loads((J / f's0/formal_s0_{s}.json').read_text()))[:900])
for p in (J / 'runs/N2_20261006_s17_20261215T131210_a1', R / 'A1', R / 'C17_1', F / 's17/runs/Z1'):
    db = ro(p / 'N2_0.sqlite'); print('ZERO', p.name, [r[0] for r in db.execute('SELECT sql FROM sqlite_master') if r[0]], [db.execute(f'SELECT COUNT(*) FROM {t} WHERE window_id=?', ('f9ddd18263a72c3b',)).fetchone()[0] for t in ('rows', 'tail')])
    r = db.execute("SELECT * FROM tail WHERE window_id=? LIMIT 1", ('f9ddd18263a72c3b',)).fetchone(); print('   tail row types', [(type(x).__name__, len(x) if isinstance(x, (bytes, str)) else x) for x in r][2:])
for seed, f in ((20261006, M / 'ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006'), (20261008, M / 'ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008')):
    db = ro(f / 'predictions.sqlite'); rec = json.loads((f / 'receipt.json').read_text()); print(seed, {k: v for k, v in rec.items() if 'count' in k or 'rows' in k or 'sha' in k})
    for n in ('s03', 's30'):
        w = (J / f'shards/{n}.txt').read_text().split()[:30]; t = time.time(); rows = b = 0
        for x in w:
            for a, s in db.execute('SELECT xy60, scores FROM predictions WHERE window_id=?', (x,)): rows += 1; b += len(a)
        print('SPEED', seed, n, rows, 'rows', round(time.time() - t, 2), 's', round(b / 2 ** 20 / (time.time() - t), 1), 'MiB/s', flush=True)
EOF
wc -c $J/runs/N1_2026100?_s0?_*/N1_0.sqlite | tail -2
date -Is; echo FACTS5_END