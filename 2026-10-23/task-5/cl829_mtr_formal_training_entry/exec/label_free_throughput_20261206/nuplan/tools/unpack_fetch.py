"""Decode a saved fetch_tp_<A>.sh output (base32 between B32BEGIN/B32END), check it against the sha256sum line the host
printed, and extract it into a new directory (regular files and directories only, relative paths without '..').

usage: python -B tools/unpack_fetch.py SAVED_OUTPUT DEST_DIR
"""
import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path, PurePosixPath


def main(saved, dest):
    lines = Path(saved).read_text(encoding='utf-8', errors='replace').splitlines()
    begin, end = lines.index('B32BEGIN'), lines.index('B32END')
    data = base64.b32decode(''.join(lines[begin + 1:end]))
    printed = [x.split()[0] for x in lines[:begin] if x.rstrip().endswith('.tar') and len(x.split()[0]) == 64]
    got = hashlib.sha256(data).hexdigest()
    print('TAR bytes=%d sha256=%s printed=%s' % (len(data), got, printed))
    if printed != [got]:
        raise SystemExit('fetched tar differs from the host sha256sum line')
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=False)
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:') as tar:
        members = tar.getmembers()
        for m in members:
            p = PurePosixPath(m.name)
            if p.is_absolute() or '..' in p.parts or not (m.isfile() or m.isdir()):
                raise SystemExit('refusing member %r' % m.name)
        tar.extractall(str(dest), members=members)
    files = [m for m in members if m.isfile()]
    print('EXTRACTED files=%d dirs=%d into %s' % (len(files), len(members) - len(files), dest))
    for m in files:
        print('%s %d' % (m.name, m.size))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
