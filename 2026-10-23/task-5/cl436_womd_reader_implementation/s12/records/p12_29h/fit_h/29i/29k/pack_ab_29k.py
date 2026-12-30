"""Package just the three pinned overlay files. The review release is separate."""

import hashlib
import io
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRIES = ('source_ab_29k.py', 'worker_ab_29k.py', 'launch_ab_29k.sh')


def main():
    listing = (HERE / 'AB_29K_OVERLAY.sha256').read_text(encoding='ascii').splitlines()
    files = {}
    for line in listing:
        expected, name = line.split('  ', 1)
        if name not in ENTRIES or name in files:
            raise ValueError('overlay list')
        raw = (HERE / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError('overlay bytes')
        files[name] = raw
    if tuple(files) != ENTRIES:
        raise ValueError('overlay support')
    dest = HERE / 'AB_29K_OVERLAY.tar'
    with tarfile.open(dest, 'x', format=tarfile.USTAR_FORMAT) as out:
        for name, raw in files.items():
            entry = tarfile.TarInfo(name)
            entry.mode = 0o644
            entry.size = len(raw)
            out.addfile(entry, io.BytesIO(raw))
    with tarfile.open(dest, 'r:') as archive:
        members = archive.getmembers()
        if tuple(m.name for m in members) != ENTRIES or not all(m.isfile() for m in members):
            raise ValueError('archived support')
        for member in members:
            with archive.extractfile(member) as payload:
                if payload.read() != files[member.name]:
                    raise ValueError('archived bytes')
    print('verified three ordinary overlay files; review release excluded')


if __name__ == '__main__':
    main()
