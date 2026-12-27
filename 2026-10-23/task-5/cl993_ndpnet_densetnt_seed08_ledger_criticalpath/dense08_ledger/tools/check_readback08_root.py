"""r2 (CL1017-09): the expected checkpoint path is under /var/tmp/thsxw_dense08_root_20261211. Otherwise dense07 check_readback.py.
Property 5, local half: compare the metadata printed by readback133.sh with the bound digests and the weight digest.

Usage: python -B check_readback.py <readback record> <seed> <weight digest source>
  weight digest source: records/transfer07/source_transfer07.json (07), or a completion receipt JSON (06 test).
Expected values are read from files: adapter and action-code digests from the 133 entry manifest
(prep133/manifest.txt), the input-list digest from the entry's line 24.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'dense07_concurrency/tools'))
import readings as rd  # noqa: E402

rec, seed, src = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
j = rd.load(rec)
s = json.loads(src.read_text(encoding='utf-8'))
weight = [r for r in s if r['name'] == 'last.pt'][0]['sha256'] if isinstance(s, list) else s['checkpoint_sha256']
manifest = json.loads((rd.PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
m = j['metadata']
ok = []


def check(name, observed, expected):
    ok.append(observed == expected)
    print(f'{"PASS" if observed == expected else "FAIL"} {name}: observed {observed!r} expected {expected!r}')


check('remote row checks', j['result'], 'PASS')
for c in j['checks']:
    print(f'  remote {"PASS" if c["ok"] else "FAIL"} {c["name"]}: observed {c["observed"]!r} expected {c["expected"]!r}')
check('seed asked', j['seed'], seed)
check('metadata model', m['model'], 'densetnt')
check('metadata seed', m['seed'], seed)
check('metadata checkpoint_sha256', m['checkpoint_sha256'], weight)
check('metadata checkpoint path', m['checkpoint'], f'/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/{seed}/last.pt')
check('metadata rehearsal', m['rehearsal'], False)
check('metadata adapter_sha256', m['adapter_sha256'], manifest['entry/predict_ledger_133.py'])
check('metadata action_code_sha256', m['action_code_sha256'], manifest['entry/shared_actions.py'])
check('metadata action_table_sha256', m['action_table_sha256'], rd.WINDOWS_SHA)
check('metadata xy layout', [m['xy_dtype'], m['xy_shape'], m['scores_dtype']], ['<f8', [6, 60, 2], '<f8'])
check('numpy used by the readback', j['numpy'], '1.26.4')
print('RESULT', 'PASS' if all(ok) else f'FAIL ({ok.count(False)} of {len(ok)})')
raise SystemExit(0 if all(ok) else 1)
