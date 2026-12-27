"""Make a copy of the released NDPNet noise supervisor config in which only wait_limit_seconds differs.

The released config (CL1017-36) is one line of compact JSON. This script replaces the single byte
sequence '"wait_limit_seconds":43200,' and nothing else, then checks by parsing both files that every
other key and value is equal. It refuses to overwrite and prints observed next to expected.

Usage: python make_wait_config.py SRC DST EXPECTED_SRC_SHA256 NEW_SECONDS
"""
import hashlib
import json
import sys

OLD = b'"wait_limit_seconds":43200,'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(argv):
    src, dst, want, new = argv[1], argv[2], argv[3], int(argv[4])
    raw = open(src, 'rb').read()
    print('source sha256 observed', sha(raw), 'expected', want)
    if sha(raw) != want:
        return 2
    n = raw.count(OLD)
    print('occurrences of the old field bytes observed', n, 'expected 1')
    if n != 1:
        return 2
    out = raw.replace(OLD, b'"wait_limit_seconds":%d,' % new)
    a, b = json.loads(raw), json.loads(out)
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    print('keys that differ after parsing observed', diff, "expected ['wait_limit_seconds']")
    print('old value', a['wait_limit_seconds'], 'new value', b['wait_limit_seconds'], 'expected new', new)
    print('byte length old', len(raw), 'new', len(out), 'difference', len(out) - len(raw))
    if diff != ['wait_limit_seconds'] or b['wait_limit_seconds'] != new:
        return 2
    with open(dst, 'xb') as f:
        f.write(out)
    print('written', dst)
    print('new sha256', sha(out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
