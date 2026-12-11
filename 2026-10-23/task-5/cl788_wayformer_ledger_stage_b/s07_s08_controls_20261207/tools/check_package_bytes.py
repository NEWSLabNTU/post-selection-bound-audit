"""Row D2: the seed package equals seed 06's except the control file and, for 08, the 08 bindings file.

Usage: check_package_bytes.py 07|08
"""
from pathlib import Path
from hashlib import sha256
import copy, json, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def check(seed2, manifest, d):
    m6 = json.loads((S06 / 'PACKAGE_MANIFEST.json').read_bytes())
    ctl = 'controls_s%s.py' % seed2
    expect_keys = (set(m6) - {'controls_s06.py'}) | {ctl}
    problems = []
    if set(manifest) != expect_keys:
        problems.append('package file set differs: %r' % sorted(set(manifest) ^ expect_keys))
    on_disk = sorted(str(p.relative_to(d / 'package')).replace('\\', '/') for p in (d / 'package').rglob('*') if p.is_file())
    if on_disk != sorted(manifest):
        problems.append('package folder holds other files: %r' % sorted(set(on_disk) ^ set(manifest)))
    for name, h in manifest.items():
        if (d / 'package' / name).is_file() and sha(d / 'package' / name) != h:
            problems.append('package bytes differ from manifest: ' + name)
    if manifest.get(ctl) != sha(d / ctl):
        problems.append('package control file differs from the derived file')
    b08 = sha(T5 / 'cl807_wayformer_noise_production/PRODUCTION_BINDINGS_CL788_S08_20261206.json')
    for name in sorted(set(m6) - {'controls_s06.py'}):
        want = b08 if (seed2 == '08' and name == 'PRODUCTION_BINDINGS.json') else m6[name]
        if manifest.get(name) != want:
            problems.append('differs from seed 06 package: ' + name)
    return problems


def main(seed2):
    d = BASE / ('s' + seed2)
    manifest = json.loads((d / 'PACKAGE_MANIFEST.json').read_bytes())
    real = check(seed2, manifest, d)
    bad = copy.deepcopy(manifest)
    bad['wfledger/history.py'] = sha256(b'other').hexdigest()
    negative = check(seed2, bad, d)
    print(json.dumps(dict(seed2=seed2, manifest_sha256=sha(d / 'PACKAGE_MANIFEST.json'), files=len(manifest), problems=real,
                          negative_changed_history_hash_problems=negative), indent=1))
    ok = not real and bool(negative)
    print('RESULT:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1])
