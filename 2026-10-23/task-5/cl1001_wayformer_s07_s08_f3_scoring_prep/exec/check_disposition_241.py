"""CL1001 ruling 2026-12-07 items 2-3, run on the 241 host (outside bwrap), read-only, before and after scoring.
usage: python -B check_disposition_241.py DISP_EXPECT.json SHA256 when(before|after)
Checks: the three copies in ROOT/pair_01/disposition equal the DELIVERY digests; the decision copy names the
investigation and owner files by their original /tmp3 paths and these digests; the decision binds this seed's packing,
formal and certificate and says include; access_check.json carries this decision digest; /tmp3 is absent on the host."""
import hashlib
import json
import sys
from pathlib import Path

p, sha, when = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
raw = p.read_bytes()
assert hashlib.sha256(raw).hexdigest() == sha, 'expect file digest differs'
E = json.loads(raw)
d = Path(E['root']) / 'pair_01' / 'disposition'
ok = True


def check(name, observed, expected):
    global ok
    good = observed == expected
    ok &= good
    print('CHECK', name, 'observed=' + json.dumps(observed)[:300], 'expected=' + json.dumps(expected)[:300], 'PASS' if good else 'FAIL', flush=True)


def fsha(x):
    return hashlib.sha256(Path(x).read_bytes()).hexdigest()


check('copies', {n: fsha(d / n) for n in E['files']}, E['files'])
dec = json.loads((d / 'decision.json').read_bytes())
check('decision_refs', {'investigation.json': dec['investigation'], 'owner.json': dec['owner_disposition']}, E['decision_refs'])
check('decision_binding', [dec['packing_sha256'], dec['formal_sha256'], dec['certificate_sha256'], dec['comparison']],
      [E['packing_sha256'], E['formal_sha256'], E['certificate_sha256'], 'include'])
acc = Path(E['root']) / 'pair_01' / 'access_check.json'
check('access_check', [fsha(acc), json.loads(acc.read_bytes()).get('decision_sha256')], [E['access_check_sha256'], E['files']['decision.json']])
check('host_tmp3_absent', Path('/tmp3').exists(), False)
print('RESULT disposition', when, 'PASS' if ok else 'FAIL')
