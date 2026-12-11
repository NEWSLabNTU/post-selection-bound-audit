"""Reproduce the candidate from the bound dev33 archive and a checked-in unified patch."""
import argparse
import difflib
import hashlib
import io
from pathlib import Path, PurePosixPath
import re
import tarfile

HERE = Path(__file__).resolve().parent
S12 = HERE.parents[1]
BASE = S12 / 'stage/dev33.tar'
MEMBERS = S12 / 'records/cl298_after_ssh/report12_candidate_and_originals/CODE_SHA256SUMS_CL436_dev33.txt'
BASE_PIN = '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e'
MEMBERS_PIN = 'eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5'
EXCLUDED = re.compile('truth|真值|sealed|封存|confirmation|judgement', re.I)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, label):
    if not ok:
        raise ValueError(label)


def safe(name):
    p = PurePosixPath(name)
    require(p.parts and not p.is_absolute() and p.as_posix() == name
            and '..' not in p.parts and '\\' not in name and not EXCLUDED.search(name), 'unsafe member')
    return name


def baseline():
    raw, manifest = BASE.read_bytes(), MEMBERS.read_bytes()
    require(sha(raw) == BASE_PIN and sha(manifest) == MEMBERS_PIN, 'baseline digest')
    pins = {safe(line[66:]): line[:64] for line in manifest.decode().splitlines()[1:]}
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        names = archive.getmembers()
        require(len(names) == len(pins) and {m.name for m in names} == set(pins)
                and all(m.isfile() for m in names), 'baseline member inventory')
        blobs = {m.name: archive.extractfile(m).read() for m in names}
    require({name: sha(data) for name, data in blobs.items()} == pins, 'baseline member bytes')
    return blobs


def patch(blobs, source):
    lines = source.splitlines(keepends=True)
    i = next(i for i, line in enumerate(lines) if line.startswith('--- '))
    while i < len(lines):
        old_name, name = lines[i][4:].strip(), safe(lines[i+1][6:].strip())
        require(old_name in ('a/' + name, '/dev/null'), 'unexpected patch header')
        before = blobs.get(name, b'').decode().splitlines(keepends=True)
        out, at = [], 0
        i += 2
        while i < len(lines) and lines[i].startswith('@@ '):
            old_at, count = re.match(r'@@ -(\d+)(?:,(\d+))? ', lines[i]).groups()
            start = int(old_at) - (count != '0')
            require(at <= start <= len(before), 'patch offset')
            out.extend(before[at:start])
            at = start
            i += 1
            remaining = int(count or 1)
            while i < len(lines) and not lines[i].startswith(('@@ ', '--- ')):
                prefix, body = lines[i][0], lines[i][1:]
                require(prefix in ' +-', 'patch row syntax')
                if prefix in ' -':
                    require(at < len(before) and before[at] == body, 'patch context mismatch')
                    at += 1
                    remaining -= 1
                if prefix in ' +':
                    out.append(body)
                i += 1
            require(remaining == 0, 'patch row count')
        blobs[name] = ''.join(out + before[at:]).encode()
    return blobs


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as f:
        f.write(data)


def archive(blobs, output):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as dst:
        for name, data in sorted(blobs.items()):
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode = len(data), 1700000000, 0o644
            dst.addfile(info, io.BytesIO(data))
    raw = buf.getvalue()
    write(output / 'dev34.tar', raw)
    write(output / 'dev34.tar.sha256', (
        f'{sha(raw)}  dev34.tar\n' + ''.join(f'{sha(v)}  {k}\n' for k, v in sorted(blobs.items()))
    ).encode())
    print(f'archive {sha(raw)} | members {len(blobs)}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('stage', 'package', 'reproduce'))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--patch', type=Path)
    a = parser.parse_args()
    base = baseline()
    if a.mode in ('stage', 'reproduce'):
        blobs = patch(dict(base), a.patch.read_bytes().decode())
        a.output.mkdir()
        for name, data in sorted(blobs.items()):
            write(a.output / 'dev34' / name, data)
        if a.mode == 'reproduce':
            archive(blobs, a.output)
        return
    new_names = ('womdr/launch_history.py',)
    blobs = {name: (a.output / 'dev34' / name).read_bytes() for name in (*base, *new_names)}
    changed = [k for k in sorted(blobs) if blobs[k] != base.get(k)]
    diff = ''.join(line for k in changed for line in difflib.unified_diff(
        base.get(k, b'').decode().splitlines(keepends=True), blobs[k].decode().splitlines(keepends=True),
        'a/' + k if k in base else '/dev/null', 'b/' + k))
    require(patch(dict(base), diff) == blobs, 'complete diff round-trip')
    archive(blobs, a.output)
    write(a.output / 'dev34_vs_dev33.diff', diff.encode())
    print('changed:', ', '.join(changed))


if __name__ == '__main__':
    main()
