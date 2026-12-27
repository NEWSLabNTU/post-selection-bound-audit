# Research 11, SUPP_KEYAN11_243_NDPNET_TABLES2_20261220 (6f176f41), step 0: read-only facts on 243. Reads only folders of the access block; writes nothing.
M=/mnt/disk1/thsxw; J=$M/cl1180_ndpnet_n1zero243; E=$M/ndpnet_densetnt_evalprep_20261203; S8=${E}_s08_20261211; P=$E/venv/bin/python
date -Is; uptime; free -g | sed -n 2p; df -h /mnt/disk1 | tail -1
lsblk -d -o NAME,ROTA,SIZE,MODEL | head; findmnt -no SOURCE,FSTYPE -T $M
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
ls -d $E/ledger* $S8/ledger*; ls -d $M/k11_ndp_tables2_20261220 2>&1
"$P" -B - <<'EOF'
import json, os, sqlite3, time
from pathlib import Path
J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243')
for f in ('code/config_N1_02.json', 'switch_n2_06/config_N2_06.json'):
    c = json.loads((J / f).read_text()); print(f, {k: v for k, v in c.items() if k in ('inputs', 'product', 'expected_rows')})
    for s, v in c['seeds'].items(): print('  ', s, {k: x for k, x in v.items() if k in ('formal', 's0', 'weight')})
print('s0 folder', sorted(os.listdir(J / 's0')), 'top', sorted(os.listdir(J)))
allowed = ('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/', '/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/')
for p in (allowed[0] + 'ledger_ndpnet_20261006', allowed[0] + 'ledger_ndpnet_20261007', allowed[1] + 'ledger_ndpnet_20261007', allowed[1] + 'ledger_ndpnet_20261008'):
    q = Path(p) / 'predictions.sqlite'
    if not q.exists(): print('ABSENT', p); continue
    print('LEDGER', p, 'GiB', round(q.stat().st_size / 2 ** 30, 2), sorted(os.listdir(p)))
    db = sqlite3.connect(f'file:{q}?mode=ro', uri=True); print('  ', [r[0] for r in db.execute('SELECT sql FROM sqlite_master')], 'page', db.execute('PRAGMA page_size').fetchone())
    print('   plan', db.execute('EXPLAIN QUERY PLAN SELECT action FROM predictions').fetchall()); print('   receipt', (Path(p) / 'receipt.json').read_text()[:700])
    t = time.time(); n = 0; kinds = {}; rid = db.execute('SELECT MIN(rowid), MAX(rowid) FROM predictions').fetchone() if 'WITHOUT ROWID' not in str(db.execute('SELECT sql FROM sqlite_master').fetchall()) else None; print('   rowid', rid)
    w = db.execute('SELECT window_id FROM predictions LIMIT 1').fetchone()[0]
    for a, x, s in db.execute('SELECT action, typeof(xy60)||length(xy60), typeof(scores)||length(scores) FROM predictions WHERE window_id=?', (w,)): k = (a.split(':')[0], x, s); kinds[k] = kinds.get(k, 0) + 1
    print('   first window kinds', kinds, 'orders', db.execute('SELECT COUNT(*) FROM predictions WHERE window_id=?', (w,)).fetchone())
print('zero N1 runs', sorted(os.listdir(J / 'done'))[:100])
EOF
date -Is; echo FACTS5_END