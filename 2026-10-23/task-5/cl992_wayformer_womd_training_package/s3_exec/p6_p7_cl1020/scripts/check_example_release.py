"""The generated seed 06 release: order, outputs, digests against the segment 1 release, and the waiter's own reading of it."""
import hashlib, json, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1]
doc = json.loads((D / 'release_p7f/EXAMPLE_s06_zero_digests/RELEASE_P7_S06_LATER.json').read_bytes())
one = json.loads((D / 'release_s06_t/RELEASE_P7_S06.json').read_bytes())['segments'][0]
s = doc['segments']
for p in s:
    for k in ('landing', 'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256', 'seed', 'windows'):
        assert p[k] == one[k], k
assert s[0]['reference'] == one['output'] and [p['segment'] for p in s] == ['actions', 'zero_gates'] + ['positive'] * 10
print('ORDER', [(p['method'], p['amplitude_index']) for p in s[2:]])
assert len({(p['method'], p['amplitude_index']) for p in s[2:]}) == 10 and len({p['output'] for p in s}) == 12
man = (D / 'release_p7f/CODE_MANIFEST.sha256').read_bytes()
assert doc['code_manifest_sha256'] == hashlib.sha256(man).hexdigest()
rehearsed = {x.split()[2]: x.split()[1] for x in (D / 'records/REHEARSAL_P7F_01_console.txt').read_text(encoding='utf-8').splitlines() if x.startswith('CODE ')}
packed = {n: h for h, n in (x.split('  ') for x in man.decode().splitlines())}
assert rehearsed == packed, 'code differs from the rehearsed one'
rows = [3150786, 3150786 + 2996460] + [3150786 if p['method'] == 'N2' else 2996460 for p in s[2:]]
size = 2 * 3150786 * 7226 + 8 * 2996460 * 1466 + 3150786 * 7226
print('ROWS ledger %d, zero gates %d, positive %d, total %d' % (rows[0], rows[1], sum(rows[2:]), sum(rows)))
print('GB per seed %.1f' % (size / 1e9))
for r in (233, 350, 1000, 2000):
    print('HOURS at %d per second: segment 2 %.1f, all %.1f' % (r, rows[0] / r / 3600, sum(rows) / r / 3600))
print('CHECK PASS, %d files as rehearsed' % len(packed))
