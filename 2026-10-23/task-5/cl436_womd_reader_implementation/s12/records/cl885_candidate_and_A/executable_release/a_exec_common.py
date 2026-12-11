"""Fixed path and receipt handling for the later authorized Linux rehearsal."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

TASK = Path('/mnt/evo/thsxw/cl436_a_dev35')
TOOLS = TASK / 'tools'
PKG = TASK / 'deploy/dev35'
BASE = TASK / 'deploy/dev34'
PY = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
SEEDS = (20261006, 20261007, 20261008)
PHASES = tuple(map(str, SEEDS)) + ('joint',)
DENIED = re.compile('truth|真值|sealed|封存|confirmation|judgement', re.I)
PIN = re.compile('[0-9a-f]{64}')
FROZEN = {
    'cl298/cl298_core.py': 'a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6',
    'cl298/cl259_core.py': '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def linux():
    require(sys.platform.startswith('linux') and sys.dont_write_bytecode, 'host_and_no_bytecode')


def path(value, base=TASK):
    p = Path(value)
    require(p.is_absolute() and (p == base or base in p.parents) and '..' not in p.parts
            and not DENIED.search(str(p)), 'path_scope')
    require(p.resolve() == p, 'path_alias')
    return p


def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def ref(p):
    return {'path': str(p), 'sha256': sha(p)}


def bound(record, base=TASK):
    p = path(record['path'], base)
    require(PIN.fullmatch(record['sha256']) and p.is_file() and sha(p) == record['sha256'], 'binding_digest')
    return p


def read(p):
    return json.loads(Path(p).read_bytes())


def load(file, digest, purpose):
    p = bound({'path': str(file), 'sha256': digest})
    doc = read(p)
    require(doc['purpose'] == purpose, 'binding_purpose')
    return doc


def put(p, obj):
    with path(p).open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=True, sort_keys=True, allow_nan=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    fd = os.open(p.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    return ref(p)


def log(f, event, **fields):
    f.write(json.dumps(dict(event=event, at=datetime.now(timezone.utc).isoformat(), **fields),
                       sort_keys=True, allow_nan=False) + '\n')
    f.flush()
    os.fsync(f.fileno())


def program(relative):
    return path(TOOLS / relative)


def command(relative, *args):
    return [str(PY), '-B', str(program(relative)), *map(str, args)]


def invoke(argv, cwd, env, capture, level='status'):
    """Keep original child stdout and stderr separate, then consume its JSON receipt."""
    capture = path(capture)
    with capture.open('xb') as out, capture.with_suffix('.err').open('xb') as err:
        result = subprocess.run(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err)
    require(result.returncode == 0, 'child_nonzero')
    doc = json.loads(capture.read_bytes().splitlines()[-1])
    if level == 'status':
        require(doc.get('status') == 'pass', 'child_result')
    elif level == 'boolean':
        require(doc.get('pass') is True, 'child_result')
    elif level != 'json':
        raise ValueError('invalid_receipt_check')
    return doc


def deployed(root, manifest, archive_sha, archive_name):
    lines = manifest.read_text(encoding='ascii').splitlines()
    require(lines[0] == f'{archive_sha}  {archive_name}', 'archive_identity')
    wanted = {}
    for line in lines[1:]:
        digest, rel = line.split('  ', 1)
        p = path(root / rel, root)
        require(not Path(rel).is_absolute() and '\\' not in rel and p not in wanted
                and PIN.fullmatch(digest) and sha(p) == digest, 'deployed_member')
        wanted[p] = digest
    # The deployment roots are task-owned and exclusive.
    require({p for p in root.rglob('*') if p.is_file()} == set(wanted), 'extra_deployed_members')
    frozen({rel: wanted.get(root / rel) for rel in FROZEN})


def frozen(found):
    require(found == FROZEN, 'frozen_kernel')


def verify_tools(manifest):
    """Verify the delivery manifest before it or its tools enter an execution chain."""
    listed = set()
    for line in manifest.read_text(encoding='ascii').splitlines():
        digest, relative = line.split('  ', 1)
        dest = TOOLS / relative
        require(relative not in listed and not Path(relative).is_absolute(), 'tools_inventory')
        bound({'path': str(dest), 'sha256': digest}, TOOLS)
        listed.add(relative)
    require(set((
        'exec/a_exec_common.py', 'exec/prepare_a.py', 'exec/observe_241.py', 'exec/launch_a.py',
        'exec/check_r5_cases.py', 'exec/cases_r5.json', 'exec/wording_r5.json', 'exec/dev34_comparator.py',
        'exec/compare_arm_choice.py',
        'base/import_walk.py', 'base/check_a_inputs.py', 'base/generate_a_inputs.py',
        'base/check_a_staging.py', 'base/check_a_outputs.py', 'r2/a_output_review.py',
        'r3/build_a_release.py', 'r3/a_control.py', 'r3/extract_a_s0.py',
        'dev35/check_a_endpoint_receipts.py', 'preaccess/s1_prepare_check_r2.py',
    )) <= listed, 'tools_missing')


def environment(p):
    env = read(p)
    require(isinstance(env, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in env.items()),
            'environment_shape')
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'PYTHONNOUSERSITE',
                 'PYTHONDONTWRITEBYTECODE'):
        require(env.get(name) == '1', 'environment_limit')
    require(env.get('CUDA_VISIBLE_DEVICES') == '' and 'PYTHONOPTIMIZE' not in env, 'environment_isolation')
    path(env['TMPDIR'])
    entries = [Path(p) for p in env['PYTHONPATH'].split(os.pathsep)]
    require(entries[:5] == [PKG, PKG / 'frozen', PKG / 'cl298', TOOLS / 'r3', TOOLS / 'base']
            and len(set(entries)) == len(entries)
            and all(p.is_absolute() and not DENIED.search(str(p)) and p.resolve() == p for p in entries),
            'interpreter_search_path')
    return env
