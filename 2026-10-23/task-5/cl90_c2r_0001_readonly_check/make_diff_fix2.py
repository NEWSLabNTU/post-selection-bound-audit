"""CL v0.90 P1 second fix: unified diff of the fix2 version against the fix1 version.  Read-only toward the fix1 files.
argv: <out-file> (must not exist; written only under cl90_c2r_0001_readonly_check\)"""
import difflib
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = (('remote_c2r_0001_readonly_fix1.py', 'remote_c2r_0001_readonly_fix2.py'), ('run_c2r_0001_readonly_fix1.py', 'run_c2r_0001_readonly_fix2.py'),
         ('tests/test_remote_c2r_0001_readonly_fix1.py', 'tests/test_remote_c2r_0001_readonly_fix2.py'),
         ('tests/test_run_c2r_0001_readonly_fix1.py', 'tests/test_run_c2r_0001_readonly_fix2.py'),
         ('tests/mutation_check_fix1.py', 'tests/mutation_check_fix2.py'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv):
    out = Path(argv[1]).resolve()
    if HERE not in out.parents:
        raise SystemExit('output must be under %s' % HERE)
    chunks = []
    for old, new in PAIRS:
        a, b = HERE / old, HERE / new
        chunks.append('# %s  sha256 %s\n# %s  sha256 %s\n' % (old, sha(a), new, sha(b)))
        chunks.extend(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True), b.read_text(encoding='utf-8').splitlines(True),
                                           old, new, n=2))
    data = ''.join(chunks).encode('utf-8')
    with open(out, 'xb') as handle:
        handle.write(data)
    print('%s  %d lines  %s' % (hashlib.sha256(data).hexdigest(), data.count(b'\n'), out))


if __name__ == '__main__':
    main(sys.argv)
