"""Independent comparison of the released NDPNet noise config and the CL1031 copy.

Reads both files, prints digests, the parsed keys whose values differ, and the differing byte
region found by a common-prefix / common-suffix scan (no use of the string the maker replaced).
Writes its own output file in UTF-8 and refuses to overwrite it.

Usage: python check_wait_config.py OLD NEW OUT
"""
import hashlib
import json
import sys


def main(argv):
    old, new, out = argv[1], argv[2], argv[3]
    a, b = open(old, 'rb').read(), open(new, 'rb').read()
    lines = []
    lines.append('old sha256 %s bytes %d' % (hashlib.sha256(a).hexdigest(), len(a)))
    lines.append('new sha256 %s bytes %d' % (hashlib.sha256(b).hexdigest(), len(b)))
    ja, jb = json.loads(a), json.loads(b)
    diff = sorted(k for k in set(ja) | set(jb) if ja.get(k) != jb.get(k))
    lines.append("parsed keys that differ observed %r expected ['wait_limit_seconds']" % diff)
    lines.append('wait_limit_seconds old %r new %r expected old 43200 new 172800'
                 % (ja.get('wait_limit_seconds'), jb.get('wait_limit_seconds')))
    p = 0
    while p < min(len(a), len(b)) and a[p] == b[p]:
        p += 1
    s = 0
    while s < min(len(a), len(b)) - p and a[len(a) - 1 - s] == b[len(b) - 1 - s]:
        s += 1
    lines.append('common prefix bytes %d common suffix bytes %d' % (p, s))
    lines.append('old differing region %r' % a[p:len(a) - s])
    lines.append('new differing region %r' % b[p:len(b) - s])
    lines.append('old context %r' % a[max(0, p - 24):len(a) - s + 12])
    lines.append('new context %r' % b[max(0, p - 24):len(b) - s + 12])
    ok = (diff == ['wait_limit_seconds'] and ja['wait_limit_seconds'] == 43200
          and jb['wait_limit_seconds'] == 172800 and a[:p] == b[:p]
          and a[len(a) - s:] == b[len(b) - s:] and len(a[p:len(a) - s]) <= 6 and len(b[p:len(b) - s]) <= 6)
    lines.append('RESULT %s' % ('ONE_FIELD_ONLY' if ok else 'DIFFERENT'))
    text = '\n'.join(lines) + '\n'
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    sys.stdout.write(text)
    return 0 if ok else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
