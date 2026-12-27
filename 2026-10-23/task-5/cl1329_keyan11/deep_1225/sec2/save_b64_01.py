"""Save the base64 line of an ssh record (the line that starts with 'B64 ') as a file, and check its SHA-256.
usage: python -I -B save_b64_01.py <ssh record> <output file> <expected sha256>
Writes the output file only when the digest matches; refuses to overwrite an existing file."""
import base64
import hashlib
import os
import sys


def main(argv):
    rec, out, want = argv
    lines = [l for l in open(rec, encoding='utf-8', errors='strict').read().splitlines() if l.startswith('B64 ')]
    if len(lines) != 1:
        print('STOP B64 line count', len(lines))
        return 2
    raw = base64.b64decode(lines[0][4:], validate=True)
    got = hashlib.sha256(raw).hexdigest()
    print('DECODED', len(raw), got)
    if got != want:
        print('STOP digest differs')
        return 3
    if os.path.lexists(out):
        print('STOP output exists')
        return 4
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, 'xb') as f:
        f.write(raw)
    print('WROTE', out, len(raw), got)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
