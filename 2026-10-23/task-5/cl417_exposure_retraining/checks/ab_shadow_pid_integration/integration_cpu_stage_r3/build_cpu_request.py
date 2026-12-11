"""Materialize the one approved CPU-only SSH request, preserving all r3 role bytes."""

import base64
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
R3 = HERE.parent / 'integration_site_r3'
CATALOG = '1da7407a921752c5ec84e035a807cc87eebb1009b8cb627b493f8e1151310456'
AUTHORITY = '29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36'
ROLE_NAMES = ('supervise_private_scope.py', 'identity_broker.py', 'shadow_proc.py', 'shadow_proc_base.py',
              'shared_common.py', 'shadow_links.py', 'exit_identity_r2.py')
REMOTE = '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PREP_SECONDS = 90
REMOTE_SECONDS = 150
SSH_SECONDS = 175
CAP = 65536
RUNTIME_FILE_MAX = 9
TRANSIENT_FILE_MAX = 3
REQUEST = 'CL417_AB_CPU_STAGE_241.sh'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f'pinned input changed: {path}')
    return raw


def pack(doc):
    return (json.dumps(doc, sort_keys=True, indent=2) + '\n').encode()


def write(name, raw):
    with (HERE / name).open('xb') as stream:
        stream.write(raw)
    return sha(raw)


BOOTSTRAP = '''import base64
import hashlib
import json
import os
from pathlib import Path
import stat

root, encoded, table_sha, prep_sha, runner_sha, interpreter = BOUND
target = Path(root)
roles = {key: base64.b64decode(value, validate=True) for key, value in encoded.items()}
table_rel = 'control/cpu_stage_roles.json'
table = json.loads(roles[table_rel])
assert hashlib.sha256(roles[table_rel]).hexdigest() == table_sha
assert len(roles[table_rel]) + sum(len(roles[row['role']]) for row in table['roles']) == table['staged_regular_bytes']
assert set(roles) == {table_rel} | {row['role'] for row in table['roles']}
for name in roles:
    rel = Path(name)
    assert len(rel.parts) == 2 and rel.parts[0] == 'control' and rel.parts[1] not in {'.', '..'}
for row in table['roles']:
    data = roles[row['role']]
    assert row['sha256'] == hashlib.sha256(data).hexdigest() and row['bytes'] == len(data)

for path in reversed(target.parents):
    if path == target.parent:
        try:
            path.mkdir(mode=0o700)
            print('CPU_STAGE_PARENT_CREATED ' + str(path), flush=True)
        except FileExistsError:
            pass
    meta = path.lstat()
    assert stat.S_ISDIR(meta.st_mode) and path.resolve(strict=True) == path
    if path == target.parent or str(path).startswith('/home/thsxw'):
        assert meta.st_uid == 1000090
target.mkdir(mode=0o700)
print('CPU_STAGE_ROOT_CREATED ' + str(target), flush=True)
(target / 'control').mkdir(mode=0o700)
(target / 'records').mkdir(mode=0o700)

for relative, data in roles.items():
    path = target / relative
    assert path.parent.resolve(strict=True) == target / 'control'
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    assert hashlib.sha256(path.read_bytes()).digest() == hashlib.sha256(data).digest()
env = {'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'HOME': root, 'SSH_CONNECTION': os.environ['SSH_CONNECTION'],
       'CUDA_VISIBLE_DEVICES': '', 'NVIDIA_VISIBLE_DEVICES': 'void'}
prepare = str(target / 'control/site_runner.py')
os.execve(interpreter, [interpreter, '-I', '-B', '-S', prepare, prep_sha, table_sha, runner_sha], env)
'''


def main():
    catalog = json.loads(checked(R3 / 'PACKAGE_ROLES_UNSIGNED_R3.json', CATALOG))
    bounds = checked(ROOT / 'DISPATCH_CL417_241_CPU_STAGE_ONCE.md', AUTHORITY)
    assert b'ab_shadow/cl417-ab-rehearsal-cpu-r3' in bounds
    old_outer = checked(ROOT / 'CL417_AB_SITE_TRANSPORT_241.sh', '282c0dc7438010807b25417a867f2b3c103f7f574da9bee04f0fe4ac961f1436')
    prefix = old_outer.split(b"exec bash --noprofile --norc -s <<'CL417_BOUND_BODY'\n", 1)[0]
    actual = {}
    for name in ROLE_NAMES:
        entry = catalog['roles']['control/' + name]
        data = checked(ROOT / entry['local'], entry['sha256'])
        assert len(data) == entry['bytes']
        actual['control/' + name] = data
    for name in ('cpu_client.py', 'site_runner.py'):
        data = (HERE / name).read_bytes()
        compile(data, name, 'exec')
        actual['control/' + name] = data
    preparation = {'schema': 'cl417-scope-prepare-v1', 'action': 'PREPARE_CPU_SCOPE',
                   'root': REMOTE, 'attempt_id': REMOTE.rsplit('/', 1)[1], 'prepare_seconds': PREP_SECONDS,
                   'cpu_only_authority_sha256': AUTHORITY,
                   'role_sha256': {key: sha(data) for key, data in actual.items()}}
    prep_raw = pack(preparation)
    actual['control/prepare_scope.json'] = prep_raw
    role_bytes = sum(map(len, actual.values()))
    table = {'roles': [{'role': key, 'sha256': sha(data), 'bytes': len(data)} for key, data in sorted(actual.items())],
             'staged_regular_bytes': role_bytes, 'per_runtime_file_cap': CAP, 'runtime_file_count_cap': RUNTIME_FILE_MAX,
             'transient_file_count_cap': TRANSIENT_FILE_MAX}
    while True:
        table['maximum_regular_file_bytes'] = table['staged_regular_bytes'] + CAP * (RUNTIME_FILE_MAX + TRANSIENT_FILE_MAX)
        table_raw = pack(table)
        changed = role_bytes + len(table_raw)
        if changed == table['staged_regular_bytes']:
            break
        table['staged_regular_bytes'] = changed
    complete = {**actual, 'control/cpu_stage_roles.json': table_raw}
    encoded = {key: base64.b64encode(data).decode() for key, data in complete.items()}
    stamp = (REMOTE, encoded, sha(table_raw), sha(prep_raw), sha(actual['control/site_runner.py']), PYTHON)
    source = f'BOUND = {stamp!r}\n' + BOOTSTRAP
    compile(source, REQUEST, 'exec')
    body = f"export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void\nexec /usr/bin/timeout {REMOTE_SECONDS}s python3 -I -B - <<'CL417_CPU_STAGE_PY'\n".encode()
    request = prefix + body + source.encode() + b'CL417_CPU_STAGE_PY\n'
    manifest = {'dispatch_sha256': AUTHORITY, 'remote_root': REMOTE, 'request': REQUEST,
                'request_sha256': write(REQUEST, request), 'request_bytes': len(request),
                'roles_sha256': write('cpu_stage_roles.json', table_raw), 'preparation_sha256': write('prepare_scope.json', prep_raw),
                'staged_regular_bytes': table['staged_regular_bytes'], 'maximum_regular_file_bytes': table['maximum_regular_file_bytes'],
                'prepare_seconds': PREP_SECONDS, 'remote_seconds': REMOTE_SECONDS, 'ssh_seconds': SSH_SECONDS,
                'wrapper_sha256': 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',
                'argv': ['python', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
                         (HERE / REQUEST).relative_to(ROOT).as_posix(), '--timeout', str(SSH_SECONDS)]}
    frozen = write('FROZEN_CPU_STAGE.json', pack(manifest))
    print(json.dumps({**manifest, 'manifest_sha256': frozen}, sort_keys=True))


if __name__ == '__main__':
    main()
