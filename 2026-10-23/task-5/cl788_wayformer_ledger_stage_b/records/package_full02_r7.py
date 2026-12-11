"""Bind the new certificate-only code and its exact r6 dependencies for deployment."""

import difflib
from hashlib import sha256
import io
from pathlib import Path, PurePosixPath
import tarfile

from run_full_ledger02 import PYTHON, ROOT


TASK = Path(__file__).resolve().parents[1]
RECORDS = TASK / 'records'
REMOTE = PurePosixPath(ROOT.as_posix())
OUT = RECORDS / 'full02_r7_package'


def text_new(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as file:
        file.write(value)
    print(sha256(path.read_bytes()).hexdigest(), path)


def shell(body):
    return '#!/usr/bin/env bash\nset -eu\nnvidia-smi -L\numask 077\n' + body


def main():
    executable = {
        'run_full_ledger02_r7.py': RECORDS / 'run_full_ledger02_r7.py',
        'code/certificate_parallel_r7.py': TASK / 'code/certificate_parallel_r7.py',
    }
    sources = {**executable, 'r6/run_full_ledger02.py': RECORDS / 'run_full_ledger02.py',
               'r6/SHA256SUMS_CL788_CODE_r6.txt': TASK / 'SHA256SUMS_CL788_CODE_r6.txt'}
    original = {name: path.read_bytes() for name, path in sources.items()}
    name = 'SHA256SUMS_CL788_CODE_r7.txt'
    contents = ''.join(f'{sha256(data).hexdigest()}  {item}\n' for item, data in sorted(original.items()))
    text_new(TASK / name, contents)
    executable_diffs = []
    for item, path in executable.items():
        executable_diffs.extend(difflib.unified_diff([], path.read_text(encoding='utf-8').splitlines(keepends=True),
                                      fromfile='/dev/null', tofile=str(path.relative_to(TASK).as_posix())))
    text_new(RECORDS / 'RUN_STAGE_B_R6_TO_R7.diff', ''.join(executable_diffs))
    manifest_sha = sha256(contents.encode()).hexdigest()
    members = {item: original[item] for item in executable}
    members[name] = contents.encode()
    OUT.mkdir()
    bundle = OUT / 'CL788_FULL02_R7.tar'
    with bundle.open('xb') as file, tarfile.open(fileobj=file, mode='w') as archive:
        for item, data in sorted(members.items()):
            member = tarfile.TarInfo(item)
            member.size, member.mtime, member.mode = len(data), 0, 0o600
            archive.addfile(member, io.BytesIO(data))
    bundle_sha = sha256(bundle.read_bytes()).hexdigest()
    print(f'FULL02_R7_BUNDLE sha256={bundle_sha} manifest={manifest_sha}')
    key = 'run_full_ledger02_r7.py'
    operator_sha = sha256(original[key]).hexdigest()
    install = f"""exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path
import shutil
import tarfile
root = Path({str(REMOTE)!r})
source = root / 'CL788_FULL02_R7.tar'
target = root / 'bundle_r7'
value = sha256(source.read_bytes()).hexdigest()
if value != {bundle_sha!r}:
    raise ValueError('r7 bundle SHA differs')
with tarfile.open(source, 'r:') as archive:
    names = archive.getmembers()
    if len(names) != {len(members)} or {{m.name for m in names}} != set({sorted(members)!r}) or any(not m.isfile() for m in names):
        raise ValueError('r7 archive scope differs')
    target.mkdir(mode=0o700)
    for m in names:
        path = target / m.name
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with archive.extractfile(m) as push, path.open('xb') as out:
            shutil.copyfileobj(push, out)
print('FULL02_R7_INSTALL sha256=' + value, flush=True)
CL788_PY
"""
    text_new(OUT / 'install_142.sh', shell(install))
    entry = REMOTE / 'bundle_r7' / key
    for seed in (20261006, 20261007, 20261008):
        text_new(OUT / f'launch_{seed}_142.sh', shell(f"printf '%s  %s\\n' '{operator_sha}' '{entry}' | sha256sum --check\n"
                 f"exec '{PYTHON}' -B '{entry}' launch {seed} a01 {manifest_sha} --workers 8\n"))


if __name__ == '__main__':
    main()
