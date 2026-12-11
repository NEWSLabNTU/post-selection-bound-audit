"""S5 full-scope reference (dispatch 46d78c38 s3 S5): the 18 merged seed-07 CPU receipts against the seed-06 receipts.

For each scope (rehearsal, production) and each of the nine CPU gates: gate, status (pass), scope, window_set_sha256 and
the evidence object are equal; the binding has the same keys and differs in seed, checkpoint_sha256, formal_sha256 and
code_sha256 alone; the seed-07 binding carries the seed-07 WAVE's seed, checkpoint, formal and code-manifest digests.
Self-tests on in-memory copies: one evidence count changed, and the binding's cache digest changed, must be reported.
Read-only: opens the two records directories and the seed-07 WAVE.json; writes nothing.
usage: python -B s5_compare.py S07_GATES_ROOT S06_RECORDS_DIR
"""
import copy
from hashlib import sha256
import json
from pathlib import Path
import sys

GATES = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
MAY_DIFFER = {'seed', 'checkpoint_sha256', 'formal_sha256', 'code_sha256'}
root, old_dir = Path(sys.argv[1]), Path(sys.argv[2])
wave = json.loads((root / 'WAVE.json').read_bytes())
expected_binding = dict(seed=wave['seed'], checkpoint_sha256=wave['checkpoint']['sha256'],
                        formal_sha256=wave['formal']['sha256'], code_sha256=wave['code_manifest_sha256'])
canon = lambda doc: json.dumps(doc, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def problems(new, old):
    found = []
    for key in ('gate', 'scope', 'window_set_sha256'):
        if new[key] != old[key]:
            found.append(f'{key} differs')
    if (new['status'], old['status']) != ('pass', 'pass'):
        found.append(f'status {new["status"]}/{old["status"]}')
    if canon(new['evidence']) != canon(old['evidence']):
        found.append('evidence differs')
    if set(new['binding']) != set(old['binding']):
        found.append('binding keys differ')
    else:
        differ = {k for k in new['binding'] if new['binding'][k] != old['binding'][k]}
        if not differ <= MAY_DIFFER:
            found.append(f'binding differs outside the four seed fields: {sorted(differ - MAY_DIFFER)}')
    for k, v in expected_binding.items():
        if new['binding'].get(k) != v:
            found.append(f'seed-07 binding {k} differs from the seed-07 WAVE')
    return found


results = []
pairs = {}
for scope in ('rehearsal', 'production'):
    for gate in GATES:
        a = (root / 'records' / f'{scope}_{gate}.json').read_bytes()
        b = (old_dir / f'{scope}_{gate}.json').read_bytes()
        new, old = json.loads(a), json.loads(b)
        pairs[(scope, gate)] = (new, old)
        found = problems(new, old)
        differ = sorted(k for k in new['binding'] if new['binding'].get(k) != old['binding'].get(k))
        results.append(not found)
        print('S5_CASE', f'{scope}_{gate}', 'OK' if not found else 'UNEXPECTED',
              json.dumps(dict(s07_sha256=sha256(a).hexdigest(), s06_sha256=sha256(b).hexdigest(),
                              evidence_sha256=sha256(canon(new['evidence'])).hexdigest(), binding_differs=differ,
                              problems=found), sort_keys=True), flush=True)

# self-tests on copies (single-field violations)
new, old = copy.deepcopy(pairs[('production', 'RECON')])
new['evidence']['groups'] = new['evidence']['groups'] + 1
caught = 'evidence differs' in problems(new, old)
results.append(caught)
print('S5_SELFTEST evidence_count_changed', 'CAUGHT' if caught else 'MISSED', flush=True)
new, old = copy.deepcopy(pairs[('rehearsal', 'P')])
new['binding']['cache_sha256'] = '0' * 64
caught = any('outside the four seed fields' in p for p in problems(new, old))
results.append(caught)
print('S5_SELFTEST binding_cache_changed', 'CAUGHT' if caught else 'MISSED', flush=True)

bad = results.count(False)
print('S5_TOTAL', len(results), 'UNEXPECTED', bad)
print('S5_RESULT', 'PASS' if bad == 0 else 'FAIL')
sys.exit(0 if bad == 0 else 1)
