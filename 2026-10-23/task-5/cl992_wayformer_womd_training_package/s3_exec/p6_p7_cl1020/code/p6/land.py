"""P6 step 3 (runs on 241): append one chunk of the tar, or finish (check the tar, unpack, read back, write a receipt).
Writes only below ROOT/<label>.  Deletes nothing.  A file that already exists is compared, never replaced.
append: land.py append ROOT LABEL TAR_BYTES TAR_SHA OFFSET CHUNK_BYTES CHUNK_SHA   (hex of the chunk on stdin)
finish: land.py finish ROOT LABEL TAR_BYTES TAR_SHA MANIFEST_SHA                   (manifest JSON on stdin)"""
import datetime
import hashlib
import io
import json
import os
import sys
import tarfile
from pathlib import Path

MARGIN = 20 * 10 ** 9


def refuse(why):
    print('REFUSED ' + why, flush=True)
    raise SystemExit(3)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def place(root, label):
    root = Path(root)
    if root.is_symlink() or not label.replace('_', '').replace('-', '').isalnum():
        refuse('root is a link or the label is not plain')
    root.mkdir(mode=0o700, exist_ok=True)
    folder = root / label
    folder.mkdir(mode=0o700, exist_ok=True)
    if folder.resolve() != root.resolve() / label:
        refuse('label folder is not below the root')
    return folder


def append(root, label, total, tar_sha, offset, size, want):
    total, offset, size = int(total), int(offset), int(size)
    data = bytes.fromhex(sys.stdin.read().strip())
    if len(data) != size or sha(data) != want:
        refuse('chunk bytes differ on arrival')
    folder = place(root, label)
    status = os.statvfs(str(folder))
    if status.f_bavail * status.f_frsize < MARGIN + 2 * total:
        refuse('free space below the margin')
    partial = folder / 'transfer.tar'
    have = partial.stat().st_size if partial.exists() else 0
    if have >= offset + size:
        with partial.open('rb') as handle:
            handle.seek(offset)
            if sha(handle.read(size)) != want:
                refuse('bytes already on disk differ at this offset')
        print('CHUNK_ALREADY_THERE offset=%d' % offset, flush=True)
        return
    if have != offset:
        refuse('partial file holds %d bytes, this chunk starts at %d' % (have, offset))
    with partial.open('ab') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    print('CHUNK_APPENDED offset=%d now=%d of=%d' % (offset, partial.stat().st_size, total), flush=True)


def finish(root, label, total, tar_sha, manifest_sha):
    raw = sys.stdin.buffer.read()
    if sha(raw) != manifest_sha:
        refuse('manifest bytes differ on arrival')
    manifest = json.loads(raw)
    folder = place(root, label)
    if (folder / 'LANDING_RECEIPT.json').exists():
        refuse('a landing receipt exists')
    tar_bytes = (folder / 'transfer.tar').read_bytes()
    if len(tar_bytes) != int(total) or sha(tar_bytes) != tar_sha:
        refuse('assembled tar differs')
    want = {row['name']: row for row in manifest['files']}
    files = folder / 'files'
    with tarfile.open(fileobj=io.BytesIO(tar_bytes)) as tar:
        members = tar.getmembers()
        if [m.name for m in members] != list(want) or not all(m.isfile() for m in members):
            refuse('tar members differ from the manifest')
        for member in members:
            parts = Path(member.name).parts
            if Path(member.name).is_absolute() or '..' in parts:
                refuse('unsafe member name')
            data = tar.extractfile(member).read()
            if sha(data) != want[member.name]['sha256']:
                refuse('member digest differs: ' + member.name)
            target = files / member.name
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                if sha(target.read_bytes()) != want[member.name]['sha256']:
                    refuse('a different file exists: ' + member.name)
                continue
            with target.open('xb') as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(str(target), 0o444)
    found = sorted(p.relative_to(files).as_posix() for p in files.rglob('*') if not p.is_dir())
    if found != sorted(want):
        refuse('file set on disk differs from the manifest')
    rows = []
    for name, row in want.items():
        data = (files / name).read_bytes()
        if sha(data) != row['sha256']:
            refuse('readback differs: ' + name)
        rows.append({'name': name, 'bytes': len(data), 'sha256': sha(data)})
    receipt = {'label': label, 'status': 'pass', 'manifest_sha256': manifest_sha, 'tar_sha256': tar_sha, 'files': rows,
               'time': datetime.datetime.now().astimezone().isoformat()}
    with (folder / 'MANIFEST.json').open('xb') as handle:
        handle.write(raw)
    with (folder / 'LANDING_RECEIPT.json').open('x') as handle:
        json.dump(receipt, handle, indent=1, sort_keys=True)
    print('LANDED files=%d' % len(rows), flush=True)
    for row in rows:
        print('%s  %d  %s' % (row['sha256'], row['bytes'], row['name']), flush=True)


if __name__ == '__main__':
    {'append': append, 'finish': finish}[sys.argv[1]](*sys.argv[2:])
