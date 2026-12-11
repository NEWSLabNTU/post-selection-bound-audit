"""CL v0.90: unified diff of the derived tools against their CL v0.87 originals.  Read-only toward cl87_*.
argv: <out-file> (must not exist; written only under cl90_c2r_0001_readonly_check\)"""
import difflib
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'cl87_c2_0003_readonly_check'
PAIRS = (('remote_forensics_0003.py', 'remote_c2r_0001_readonly.py'), ('run_forensics_0003.py', 'run_c2r_0001_readonly.py'),
         ('snapshot_old_evidence.py', 'snapshot_old_evidence.py'),
         ('tests/test_remote_forensics_0003.py', 'tests/test_remote_c2r_0001_readonly.py'),
         ('tests/test_run_forensics_0003.py', 'tests/test_run_c2r_0001_readonly.py'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv):
    out = Path(argv[1]).resolve()
    if HERE not in out.parents:
        raise SystemExit('output must be under %s' % HERE)
    chunks = []
    for old, new in PAIRS:
        a, b = OLD / old, HERE / new
        chunks.append('# %s  sha256 %s\n# %s  sha256 %s\n' % (old, sha(a), new, sha(b)))
        chunks.extend(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True), b.read_text(encoding='utf-8').splitlines(True),
                                           'cl87_c2_0003_readonly_check/' + old, 'cl90_c2r_0001_readonly_check/' + new, n=2))
    data = ''.join(chunks).encode('utf-8')
    with open(out, 'xb') as handle:
        handle.write(data)
    print('%s  %d lines  %s' % (hashlib.sha256(data).hexdigest(), data.count(b'\n'), out))


if __name__ == '__main__':
    main(sys.argv)
