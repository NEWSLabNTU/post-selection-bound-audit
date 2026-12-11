"""Build the exact r6 initial-run bundle and its digest-bound installation scripts."""

from hashlib import sha256
import io
from pathlib import Path, PurePosixPath
import tarfile

from run_full_ledger02 import ENTRY_SHA, MANIFEST_SHA, PROBE_SHA, PYTHON, RELEASE_NAME, RELEASE_SHA, ROOT, TASK


T5 = Path(__file__).resolve().parents[2]
RECORDS = T5 / TASK / 'records'
OUT = RECORDS / 'full02_r6_package'


def pinned(path, expected=None):
    data = path.read_bytes()
    observed = sha256(data).hexdigest()
    if expected is not None and expected != observed:
        raise ValueError(f'{path} observed={observed} expected={expected}')
    return data


def new_text(path, body):
    with path.open('x', encoding='utf-8', newline='\n') as file:
        file.write(body)
    print(f'{sha256(path.read_bytes()).hexdigest()}  {path}')


def shell(body):
    return '#!/usr/bin/env bash\nset -eu\nnvidia-smi -L\numask 077\n' + body


def main():
    remote = PurePosixPath(ROOT.as_posix())
    manifest = f'{TASK}/SHA256SUMS_CL788_CODE_r6.txt'
    body = pinned(T5 / manifest, MANIFEST_SHA)
    members = {manifest: body}
    for line in body.decode().splitlines():
        expected, relative = line.split('  ', 1)
        members[relative] = pinned(T5 / relative, expected)
    if len(members) != 50 or sha256(members[f'{TASK}/code/run_stage_b_r6.py']).hexdigest() != ENTRY_SHA:
        raise ValueError('r6 code manifest or released entry differs')
    members['runmeta/' + RELEASE_NAME] = pinned(T5 / TASK / RELEASE_NAME, RELEASE_SHA)
    members['runmeta/step1_142_cl788.sh'] = pinned(RECORDS / 'step1_142_cl788.sh', PROBE_SHA)
    operator = 'run_full_ledger02.py'
    members[operator] = pinned(RECORDS / operator)
    operator_sha = sha256(members[operator]).hexdigest()
    OUT.mkdir()
    bundle = OUT / 'CL788_FULL02_R6.tar'
    with bundle.open('xb') as file, tarfile.open(fileobj=file, mode='w') as archive:
        for name, data in sorted(members.items()):
            item = tarfile.TarInfo(name)
            item.size, item.mtime, item.mode = len(data), 0, 0o600
            archive.addfile(item, io.BytesIO(data))
    digest = sha256(bundle.read_bytes()).hexdigest()
    print(f'FULL02_BUNDLE sha256={digest} members={len(members)} operator={operator_sha}')
    new_text(OUT / 'stage_142.sh', shell(f"mkdir -m 700 -- '{remote}'\n"))
    install = f"""exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path, PurePosixPath
import shutil
import tarfile

root = Path({str(remote)!r})
source = root / 'CL788_FULL02_R6.tar'
destination = root / 'bundle'
observed = sha256(source.read_bytes()).hexdigest()
expected = {digest!r}
print('FULL02_INSTALL_BUNDLE observed=' + observed + ' expected=' + expected, flush=True)
if observed != expected:
    raise ValueError('uploaded r6 bundle does not match')
with tarfile.open(source, 'r:') as archive:
    members = archive.getmembers()
    if len(members) != {len(members)} or len({{member.name for member in members}}) != {len(members)} or any(
            not member.isfile() or PurePosixPath(member.name).is_absolute()
            or '..' in PurePosixPath(member.name).parts for member in members):
        raise ValueError('unexpected package member')
    destination.mkdir(mode=0o700)
    for member in members:
        output = destination / member.name
        output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with archive.extractfile(member) as src, output.open('xb') as dst:
            shutil.copyfileobj(src, dst)
for name, digest in ({operator!r}, {operator_sha!r}), ({manifest!r}, {MANIFEST_SHA!r}):
    actual = sha256((destination / name).read_bytes()).hexdigest()
    if actual != digest:
        raise ValueError('installed code identity differs: ' + name)
    print('FULL02_INSTALL_FILE observed=' + actual + ' expected=' + digest + ' path=' + name, flush=True)
print('FULL02_INSTALL_PASS', flush=True)
CL788_PY
"""
    new_text(OUT / 'install_142.sh', shell(install))
    for seed in (20261006, 20261007, 20261008):
        for phase in ('initial', 'serial', 'finish'):
            filename = OUT / f'launch_{seed}_{phase}_142.sh'
            entry = remote / 'bundle' / operator
            new_text(filename, shell(f"printf '%s  %s\\n' '{operator_sha}' '{entry}' | sha256sum --check\n"
                                     f"exec '{PYTHON}' -B '{entry}' start {phase} {seed}\n"))


if __name__ == '__main__':
    main()
