"""CL1001 P1 step c: rebuild the two generated 06 bundle members exactly as build_candidate.py lines 41-46 made them,
and compare with the 06 manifest digests. dev_bindings.json from cl788 PRODUCTION_BINDINGS_CL788.json (current bytes);
log-format.md for entry numbers 1..200 (the number is the shared log's last entry at build time). Writes nothing on a
mismatch; on a match writes records/generated_06/<name> (new files)."""
import hashlib
import json
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parents[1] / 'records' / 'generated_06'
manifest = json.loads((T5 / 'cl812_wayformer_s06_dev_scoring_prelaunch/records/candidate_01_manifest.json').read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
bind_path = T5 / 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
dev = json.loads(bind_path.read_bytes())['dev']
dev_b = json.dumps({'provenance': dev['provenance']}).encode()
print('bindings file', sha(bind_path.read_bytes()))
print('dev_bindings.json expected', manifest['dev_bindings.json'], 'observed', sha(dev_b), 'MATCH' if sha(dev_b) == manifest['dev_bindings.json'] else 'DIFF')
hit = None
for last in range(1, 201):
    b = (f'# CL812 合成演练访问日志\n\n## 第 {last} 条（共用日志末个显式编号，只供演练接号）\n').encode()
    if sha(b) == manifest['log-format.md']:
        hit = (last, b)
print('log-format.md expected', manifest['log-format.md'], 'matching entry number', hit[0] if hit else None)
if sha(dev_b) == manifest['dev_bindings.json'] and hit:
    OUT.mkdir()
    (OUT / 'dev_bindings.json').open('xb').write(dev_b)
    (OUT / 'log-format.md').open('xb').write(hit[1])
    print('WROTE', OUT)
