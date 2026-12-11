"""Decode a base64 (xz or plain) tar printed between '== tar base64 begin/end' markers in a saved ssh_log stdout,
extract it into a new directory keeping relative sub-paths, and compare every member's SHA-256 with the 'sha256sum'
lines printed earlier in the same stdout. Transport materializer (tooling), not an acceptance check. Differs from
materialize_tar.py only in allowing sub-directories; absolute paths, '..' parts, links and devices are refused.

usage: python -B materialize_tree.py SSH_STDOUT OUT_DIR
"""
import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path, PurePosixPath

HEX = set('0123456789abcdef')


def safe_name(name):
    p = PurePosixPath(name)
    if p.is_absolute() or any(part in ('..', '') for part in p.parts) or name.startswith('./'):
        raise SystemExit('unsafe member name: ' + name)
    return p


def main():
    stdout, out = Path(sys.argv[1]), Path(sys.argv[2])
    lines = stdout.read_text(encoding='utf-8', errors='replace').splitlines()
    begin = lines.index('== tar base64 begin')
    end = lines.index('== tar base64 end')
    payload = ''.join(lines[begin + 1:end]).strip()
    expected = {}
    for line in lines[:begin]:
        parts = line.split()
        if len(parts) == 2 and len(parts[0]) == 64 and set(parts[0]) <= HEX:
            expected[parts[1].lstrip('*')] = parts[0]
    raw = base64.b64decode(payload)
    out.mkdir(parents=True, exist_ok=False)
    observed = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:*') as tar:
        for member in tar.getmembers():
            if member.isdir():
                continue
            if not member.isfile():
                raise SystemExit('unexpected member type: ' + member.name)
            rel = safe_name(member.name)
            data = tar.extractfile(member).read()
            target = out.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise SystemExit('duplicate member: ' + member.name)
            target.write_bytes(data)
            observed[str(rel)] = hashlib.sha256(data).hexdigest()
    names = sorted(set(expected) | set(observed))
    bad = 0
    for name in names:
        e, o = expected.get(name), observed.get(name)
        state = 'MATCH' if e == o else 'MISMATCH'
        bad += state != 'MATCH'
        print(name, 'expected', e, 'observed', o, state)
    print('TAR_PAYLOAD_SHA256', hashlib.sha256(raw).hexdigest(), 'members', len(observed), 'mismatches', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
