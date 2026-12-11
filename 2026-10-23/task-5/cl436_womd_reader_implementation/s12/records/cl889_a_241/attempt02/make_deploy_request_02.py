"""Create the logged CL889 deployment request from the digest-bound local inputs."""
import ast
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[4]
RECORDS = WORK / 'cl436_womd_reader_implementation/s12/records'
SUPPORT = WORK / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release'
ARTIFACTS = {'exec/cl888_rehearsal_capacity.py': HERE / 'cl888_rehearsal_capacity.py',
             'exec/launch_a_cl888.py': HERE.parent / 'launch_a_cl888.py',
             'exec/dev34_comparator_cl888.py': HERE.parent / 'dev34_comparator_cl888.py',
             'r3/extract_a_s0_cl889.py': HERE / 'extract_a_s0_cl889.py',
             'exec/prepare_a_cl889.py': HERE / 'prepare_a_cl889.py'}
ARCHIVES = {
    'dev34': (RECORDS / 'cl875_a_prep/candidate/dev34.tar',
              'b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815',
              '57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3'),
    'dev35': (RECORDS / 'cl885_candidate_and_A/candidate/dev35.tar',
              'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b',
              '09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5'),
}
APPROVALS = {
    'CL886.md': ('cl886_keyan2_release_a_on_241/RELEASE_CL886_A_ON_241_b.md',
                 '16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee'),
    'CL887.md': ('cl887_keyan2_supplement_provider_boundary/SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md',
                 '600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba'),
    'CL888.md': ('cl888_keyan2_supplement_a_disk_override/SUPPLEMENT_CL888_A_DISK_OVERRIDE.md',
                 '964f2e796a95dc83dc0923ebbdc9c4075022231632718729708ca70f20876836'),
    'CL889.md': ('cl889_keyan2_supplement_cl308_gate_receipts/SUPPLEMENT_CL889_CL308_GATE_RECEIPTS.md',
                 '51cc2339750398cf9d86fd1359b1bdfa49e06388aeefb957457c847e7f8dbeda'),
}
DEPENDENCY = '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f'payload identity {path}')
    return raw


def pack():
    prior = checked(SUPPORT / 'TOOLS_SHA256SUMS_r3.txt',
                    'da9a72251ffabdbdf80e587586b577846533ae1230ab21d29adf9f7dbe843989').decode('ascii')
    transfer = json.loads((SUPPORT / 'TRANSFER_MAP_r3.json').read_bytes())
    rematerialized = ''.join(row['sha256'] + '  ' + row['target'] + '\n' for row in transfer['files'])
    if rematerialized != prior or len(transfer['files']) != 20:
        raise ValueError('transfer map identity')
    files = {f"tools/{row['target']}": checked(WORK / row['workspace_source'], row['sha256'])
             for row in transfer['files']}

    common = 'tools/exec/a_exec_common.py'
    old = b"TASK = Path('/mnt/evo/thsxw/cl436_a_dev35')"
    assert files[common].count(old) == 1
    files[common] = files[common].replace(old, b"TASK = Path('/mnt/evo/thsxw/cl436_a_dev35_02')")
    ast.parse(files[common], filename=common)
    extras = {'exec/a_exec_common.py': sha(files[common])}
    for target, local in ARTIFACTS.items():
        raw = local.read_bytes()
        ast.parse(raw, filename=str(local))
        extras[target] = sha(raw)
        files[f'tools/{target}'] = raw
    files['bindings/TOOLS_SHA256SUMS.txt'] = ''.join(
        sha(raw) + '  ' + name.removeprefix('tools/') + '\n'
        for name, raw in sorted(files.items()) if name.startswith('tools/')).encode('ascii')
    for tag, (local, archive_sha, members_sha) in ARCHIVES.items():
        files[f'archives/{tag}.tar'] = checked(local, archive_sha)
        files[f'archives/{tag}.tar.sha256'] = checked(local.with_suffix('.tar.sha256'), members_sha)
    for target, (source, digest) in APPROVALS.items():
        files[f'bindings/authorizations/{target}'] = checked(WORK / source, digest)
    archive = io.BytesIO()
    with tarfile.open(fileobj=archive, mode='w:') as out:
        for name, data in sorted(files.items()):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            out.addfile(info, io.BytesIO(data))
    wire = gzip.compress(archive.getvalue(), mtime=0)
    pins = {name: sha(data) for name, data in files.items()}
    return wire, pins, extras


REMOTE = r'''
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
import socket
import tarfile

TASK = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
EVO = TASK.parent.parent
PKG = TASK / 'deploy/dev35'
TOOLS = TASK / 'tools'
PY = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
PY_PIN = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
DENIED = re.compile('truth|\u771f\u503c|sealed|\u5c01\u5b58|confirmation|judgement', re.I)

def require(b, message):
    if not b:
        raise SystemExit(message)

def get_members(archive, wanted):
    result = {}
    for entry in archive:
        name = entry.name
        p = PurePosixPath(name)
        require(entry.isfile() and name == p.as_posix() and not p.is_absolute() and '..' not in p.parts
                and not DENIED.search(name) and name not in result and name in wanted,
                'deployment member rejected')
        data = archive.extractfile(entry).read()
        require(sha256(data).hexdigest() == wanted[name], 'deployment member digest mismatch')
        result[name] = data
    require(result.keys() == wanted.keys(), 'deployment inventory incomplete')
    return result

def save(relative, data):
    p = TASK / relative
    p.parent.mkdir(parents=True, exist_ok=True)
    require(p.resolve() == p and TASK in p.parents, 'deployment output path')
    with p.open('xb') as out:
        out.write(data)
        out.flush()
        os.fsync(out.fileno())

def ref(p):
    return {'path': str(p), 'sha256': sha256(p.read_bytes()).hexdigest()}

wire = bytes.fromhex(WIRE)
require(sha256(wire).hexdigest() == WIRE_SHA, 'deployment transport digest')
fs = os.statvfs(EVO)
available = next(int(x.split()[1]) * 1024 for x in Path('/proc/meminfo').read_text().splitlines()
                 if x.startswith('MemAvailable:'))
require(fs.f_bavail * fs.f_frsize >= 40 * 10**9 and available >= 24 * 2**30
        and len(Path('/proc/swaps').read_text().splitlines()) == 1, 'CL888 initial capacity')
require(socket.gethostname() == 'newslab-server-241' and not os.path.lexists(TASK)
        and TASK.resolve() == TASK and TASK.parent.stat().st_dev == EVO.stat().st_dev, 'deployment task scope')
require(sha256(PY.read_bytes()).hexdigest() == PY_PIN, 'interpreter identity')
dependency = Path(DEPENDENCY)
require(dependency.resolve() == dependency and (dependency / 'cl162/core.py').is_file(),
        'retained CL162 dependency path')
with tarfile.open(fileobj=BytesIO(wire), mode='r:gz') as archive:
    files = get_members(archive, PINS)
candidate_files = {}
for name in ('dev34', 'dev35'):
    key = f'archives/{name}.tar'
    marker, *rows = files[key + '.sha256'].decode().splitlines()
    require(marker == f'{PINS[key]}  {name}.tar', 'archive header pin')
    names = {}
    for row in rows:
        digest, member = row.split('  ', 1)
        require(member not in names, 'duplicate archive manifest member')
        names[member] = digest
    with tarfile.open(fileobj=BytesIO(files[key]), mode='r:') as archive:
        candidate_files[name] = get_members(archive, names)
    require(names['cl298/cl298_core.py'] == 'a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6'
            and names['cl298/cl259_core.py'] == '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
            'frozen kernel pins')
known_bytes = sum(map(len, files.values())) + sum(len(v) for group in candidate_files.values() for v in group.values())
require(known_bytes < 20 * 10**6, 'deployment byte limit')
TASK.mkdir()
(TASK / 'tmp').mkdir()
for key, data in files.items():
    save(key, data)
for tag, members in candidate_files.items():
    for name, raw in members.items():
        save(f'deploy/{tag}/{name}', raw)
env = {'HOME': str(TASK), 'PATH': str(PY.parent) + ':/usr/bin:/bin', 'LANG': 'C.UTF-8',
       'PYTHONPATH': ':'.join(map(str, (PKG, PKG / 'frozen', PKG / 'cl298', TOOLS / 'r3', TOOLS / 'base', dependency))),
       'PYTHONNOUSERSITE': '1', 'PYTHONDONTWRITEBYTECODE': '1', 'TMPDIR': str(TASK / 'tmp'),
       'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'CUDA_VISIBLE_DEVICES': ''}
save('bindings/environment.json', (json.dumps(env, sort_keys=True) + '\n').encode())
receipt = {'purpose': 'CL436-A-CL889-deployed', 'status': 'pass', 'payload_bytes': known_bytes,
           'tools_manifest': ref(TASK / 'bindings/TOOLS_SHA256SUMS.txt'), 'python': ref(PY.resolve()),
           'environment': ref(TASK / 'bindings/environment.json'),
           'archive_members': {name: len(members) for name, members in candidate_files.items()}}
save('bindings/DEPLOY_RECEIPT.json', (json.dumps(receipt, sort_keys=True) + '\n').encode())
print(json.dumps({'status': 'pass', 'receipt': ref(TASK / 'bindings/DEPLOY_RECEIPT.json'), **receipt}, sort_keys=True))
'''


def main():
    wire, pins, extras = pack()
    prefix = ('set -eu\n'
              'py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\n'
              '"$py" -I -B - <<\'PYEOF\'\n')
    source = prefix + f'WIRE = {wire.hex()!r}\nWIRE_SHA = {sha(wire)!r}\nPINS = {pins!r}\n'
    source += f'DEPENDENCY = {DEPENDENCY!r}\n' + REMOTE.lstrip('\n') + 'PYEOF\n'
    out = HERE / 'DEPLOY_CL889_241_02.sh'
    with out.open('xb') as handle:
        handle.write(source.encode('ascii'))
    print(json.dumps({'request': str(out), 'sha256': sha(out.read_bytes()),
                      'transport_bytes': len(wire), 'new_support': extras}, sort_keys=True))


if __name__ == '__main__':
    main()
