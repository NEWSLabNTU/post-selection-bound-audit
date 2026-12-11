"""Decode a base64 tar printed between '== tar base64 begin/end' markers in a saved ssh_log
stdout, extract into a new directory, and compare every member's SHA-256 with the
'sha256sum' lines printed earlier in the same stdout. Transport materializer, not a test.

usage: python -B materialize_tar.py SSH_STDOUT OUT_DIR
"""
import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path


def main():
    stdout, out = Path(sys.argv[1]), Path(sys.argv[2])
    lines = stdout.read_text(encoding='utf-8', errors='replace').splitlines()
    begin = lines.index('== tar base64 begin')
    end = lines.index('== tar base64 end')
    payload = ''.join(lines[begin + 1:end]).strip()
    expected = {}
    for line in lines[:begin]:
        parts = line.split()
        if len(parts) == 2 and len(parts[0]) == 64 and all(c in '0123456789abcdef' for c in parts[0]):
            expected[parts[1].lstrip('*')] = parts[0]
    raw = base64.b64decode(payload)
    out.mkdir(parents=True, exist_ok=False)
    observed = {}
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        for member in tar.getmembers():
            if not member.isfile() or '/' in member.name or member.name.startswith('.'):
                raise SystemExit('unexpected member: ' + member.name)
            data = tar.extractfile(member).read()
            (out / member.name).write_bytes(data)
            observed[member.name] = hashlib.sha256(data).hexdigest()
    names = sorted(set(expected) | set(observed))
    bad = 0
    for name in names:
        e, o = expected.get(name), observed.get(name)
        state = 'MATCH' if e == o else 'MISMATCH'
        bad += state != 'MATCH'
        print(name, 'expected', e, 'observed', o, state)
    print('TAR_SHA256', hashlib.sha256(raw).hexdigest(), 'members', len(observed), 'mismatches', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
