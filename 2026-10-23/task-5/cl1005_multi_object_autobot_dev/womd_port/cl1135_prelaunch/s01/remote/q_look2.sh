F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
cd $F
/usr/bin/python3 -I -S -B - <<'PY'
import json
def keys(p, n=1800):
    c = json.load(open(p)); print('=====', p); 
    for k, v in c.items(): print('  ', k, '=', json.dumps(v, ensure_ascii=False)[:n])
for p in ('bindings/CODE_MANIFEST.json', 'bindings/CREDENTIAL_final_code_freeze.json'): keys(p, 700)
for p in ('bindings/FORMAL_ISSUANCE.json', 'bindings/FORMAL_LAUNCH.json', 'bindings/CREDENTIAL_release_for_this_read.json', 'audit/FORMAL_PRELAUNCH.json', 'run-root/run/STATUS.json'): keys(p, 900)
c = json.load(open('bindings/RELEASE.json')); print('RELEASE keys', {k: (type(v).__name__, len(v) if hasattr(v, '__len__') else v) for k, v in c.items()})
for k, v in c.items():
    if k not in ('locators', 'annotations'): print('  ', k, '=', json.dumps(v)[:700])
PY
echo "== entry + probe"; cat tools/formal_evo_entry.py tools/formal_runtime_identity_probe.py
echo "== out"; tail -n +1 capture/*.out run-root/run/ACCESS_*.jsonl history/*.jsonl | cut -c1-420
echo "== seed files"; ls -la run-root/seed/20261006 run-root/seed/20261007 run-root/seed/20261008 | awk '{print $5,$9}'
