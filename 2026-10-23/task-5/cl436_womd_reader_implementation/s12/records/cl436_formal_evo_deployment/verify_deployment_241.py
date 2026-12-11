"""Stage accepted code in a fresh CL436 home directory and collect evidence."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import socket
import stat
import subprocess
import sys
import tarfile


HOME_MOUNT = Path('/home')
BASE = HOME_MOUNT / 'thsxw/cl436_womd_reader'
TASK = BASE / 'formal_dev35_evo20'
ARCHIVE = TASK / 'deploy/dev35.tar'
MANIFEST = TASK / 'deploy/dev35.tar.sha256'
PACKAGE = TASK / 'deploy/dev35'
ENTRY = TASK / 'tools/formal_evo_entry.py'
EVO = Path('/mnt/evo')
PY = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
DEPENDENCY = HOME_MOUNT / 'thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'
TPE = timezone(timedelta(hours=8))
PINS = {
    'archive': 'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b',
    'manifest': '09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5',
    'entry': '604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee',
    'python': '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8',
}
FROZEN = {
    'cl298/cl298_core.py': 'a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6',
    'cl298/cl259_core.py': '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
}
SOURCE = {
    'womdr/environment.py': 'de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1',
    'womdr/entry.py': 'aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e',
    'womdr/writers.py': '6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba',
}
# These are the bound full-scale A reference budgets. The formal config is
# pending signature, so these are planning arithmetic, not configured values.
REFERENCE_DISK = 8_500_000_000
REFERENCE_RAM = 24 * 2**30
PHASES = ('20261006', '20261007', '20261008', 'joint')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def emit(kind, **data):
    print(json.dumps({'kind': kind, **data}, sort_keys=True), flush=True)


def require(condition, category):
    if not condition:
        raise ValueError(category)


def under(path, root):
    return path == root or root in path.parents


def exact(path):
    require(path.resolve(strict=True) == path, 'noncanonical_location')
    return path


def unescape(text):
    return re.sub(r'\\([0-7]{3})', lambda m: chr(int(m[1], 8)), text)


def mounts():
    result = []
    for line in Path('/proc/self/mountinfo').read_text(encoding='utf-8').splitlines():
        left, right = line.split(' - ', 1)
        fields = left.split()
        result.append({'id': int(fields[0]), 'device': fields[2],
                       'point': Path(unescape(fields[4])), 'filesystem': right.split()[0]})
    return result


def record_mount(mount):
    return {**mount, 'point': str(mount['point'])}


def mount_at(path, table):
    return max((row for row in table if under(path, row['point'])), key=lambda row: len(row['point'].parts))


def location(path, table):
    exact(path)
    info = path.stat()
    return {'path': str(path), 'device': info.st_dev,
            'major_minor': f'{os.major(info.st_dev)}:{os.minor(info.st_dev)}',
            'mount': record_mount(mount_at(path, table))}


def free_bytes(path):
    fs = os.statvfs(path)
    return fs.f_bavail * fs.f_frsize


def snapshot():
    table = mounts()
    home, base, evo = [location(p, table) for p in (HOME_MOUNT, BASE, EVO)]
    nested = [record_mount(row) for row in table if under(row['point'], TASK)]
    now = datetime.now(TPE).isoformat(timespec='microseconds')
    home_free, evo_free = free_bytes(BASE), free_bytes(EVO)
    mem = next(int(line.split()[1]) * 1024 for line in
               Path('/proc/meminfo').read_text(encoding='ascii').splitlines() if line.startswith('MemAvailable:'))
    swap = len(Path('/proc/swaps').read_text(encoding='ascii').splitlines()[1:])
    emit('snapshot', host=socket.gethostname(), taipei=now, home=home, task_base=base, evo=evo,
         task=str(TASK), home_free_bytes=home_free, evo_free_bytes=evo_free, available_ram_bytes=mem,
         active_swap_devices=swap, nested_mounts=nested, reference_disk_bytes=REFERENCE_DISK,
         reference_ram_bytes=REFERENCE_RAM, home_after_reference_budget=home_free - REFERENCE_DISK,
         cl417_second_pair='unknown', mtr_womd='unknown')
    require(base['device'] == home['device'] != evo['device'] and
            base['mount']['id'] == home['mount']['id'] and not nested, 'formal_mount_layout')
    require(home_free - REFERENCE_DISK >= 10**9 and evo_free >= 20 * 10**9
            and mem >= REFERENCE_RAM and swap == 0, 'reference_capacity')
    return table, home['device']


def planned_locations(table, device):
    paths = {'deployment': PACKAGE, 'external_entry': ENTRY, 'run_root': TASK / 'run-root',
             'tmpdir': TASK / 'tmp', 'dependency_cache': TASK / 'cache',
             'run_products': TASK / 'run-root/seed', 'joint_products': TASK / 'run-root/joint',
             'pair_products': TASK / 'run-root/pair', 'shared_products': TASK / 'run-root/shared',
             'reader_administration': TASK / 'run-root/run', 'controller': TASK / 'control/formal_serial_controller.py',
             'controller_registry': TASK / 'control/ADMISSION.jsonl', 'controller_lock': TASK / 'control/admission.lock',
             'audit': TASK / 'audit', 'controller_stdout': TASK / 'capture/controller.out',
             'controller_stderr': TASK / 'capture/controller.err',
             'config_parent': TASK / 'bindings', 'release_parent': TASK / 'bindings'}
    for phase in PHASES:
        paths[f'{phase}_history'] = TASK / f'history/{phase}.jsonl'
        paths[f'{phase}_stdout'] = TASK / f'capture/{phase}.out'
        paths[f'{phase}_stderr'] = TASK / f'capture/{phase}.err'
    results = {}
    for role, path in paths.items():
        anchor = path
        while not os.path.lexists(anchor):
            anchor = anchor.parent
        item = location(anchor, table)
        require(item['device'] == device and under(anchor, BASE), 'planned_output_device')
        results[role] = {'target': str(path), 'exists': anchor == path, 'verified_anchor': item}
    emit('write_layout', roles=results)


def objects(payload):
    data = {name: base64.b64decode(encoded, validate=True) for name, encoded in payload.items()}
    require(set(data) == {'archive', 'manifest', 'entry'}, 'payload_shape')
    require(all(sha(raw) == PINS[name] for name, raw in data.items()), 'payload_digest')
    rows = [line.split('  ', 1) for line in data['manifest'].decode('ascii').splitlines()]
    require(rows[0] == [PINS['archive'], 'dev35.tar'], 'manifest_archive')
    wanted = {name: digest for digest, name in rows[1:]}
    require(len(rows) == 100 and len(wanted) == 99 and
            all(wanted.get(name) == pin for name, pin in {**FROZEN, **SOURCE}.items()), 'manifest_members')
    approved = {}
    with tarfile.open(fileobj=io.BytesIO(data['archive']), mode='r:') as source:
        for member in source:
            p = PurePosixPath(member.name)
            require(member.isfile() and not p.is_absolute() and '..' not in p.parts
                    and p.as_posix() == member.name and member.name in wanted and member.name not in approved,
                    'archive_member_path')
            raw = source.extractfile(member).read()
            require(sha(raw) == wanted[member.name], 'archive_member_digest')
            approved[member.name] = raw
    require(approved.keys() == wanted.keys(), 'archive_members_complete')
    return data, wanted, approved


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def stage(data, approved):
    if os.path.lexists(TASK):
        exact(TASK)
        emit('staging', disposition='verify_existing_only')
        return
    TASK.mkdir(mode=0o700)
    write_new(ARCHIVE, data['archive'])
    write_new(MANIFEST, data['manifest'])
    write_new(ENTRY, data['entry'])
    for name, body in approved.items():
        write_new(PACKAGE / name, body)
    emit('staging', disposition='new_code_only', task=str(TASK))


def verify_tree(wanted):
    observed = {}
    measurements = {}
    for name, path in {'archive': ARCHIVE, 'manifest': MANIFEST, 'entry': ENTRY}.items():
        if os.path.lexists(path):
            actual = sha(exact(path).read_bytes())
            measurements[name] = {'path': str(path), 'actual': actual, 'expected': PINS[name]}
        else:
            measurements[name] = {'path': str(path), 'actual': None, 'expected': PINS[name]}
    odd = []
    expected_dirs = {str(parent) for file in wanted for parent in PurePosixPath(file).parents if str(parent) != '.'}
    if os.path.lexists(PACKAGE):
        exact(PACKAGE)
        for path, dirs, files in os.walk(PACKAGE, followlinks=False):
            for name in dirs + files:
                p = Path(path)/name
                rel = p.relative_to(PACKAGE).as_posix()
                kind = p.lstat().st_mode
                if stat.S_ISREG(kind):
                    observed[rel] = sha(p.read_bytes()) if rel in wanted else None
                elif not stat.S_ISDIR(kind) or rel not in expected_dirs:
                    odd.append(rel)
    missing = sorted(wanted.keys() - observed.keys())
    extra = sorted(set(odd) | (observed.keys() - wanted.keys()))
    mismatch = sorted(name for name in wanted.keys() & observed.keys() if wanted[name] != observed[name])
    emit('deployment_identity', root=str(PACKAGE), entry=str(ENTRY), artifacts=measurements,
         missing=missing, extra=extra, mismatched=mismatch, reconciled=len(wanted) - len(missing) - len(mismatch),
         frozen={k:{'actual': observed.get(k), 'expected': v} for k,v in FROZEN.items()},
         code={k:observed.get(k) for k in SOURCE}, members={k:observed.get(k) for k in sorted(wanted)})
    require(not (missing or extra or mismatch) and
            all(r['expected'] == r['actual'] for r in measurements.values()), 'deployment_identity')


PROBE = r'''
import ast, hashlib, importlib.machinery, importlib.metadata, json, os, pathlib, site, sys
package = pathlib.Path.cwd()
wrapper = pathlib.Path(sys.argv[1])
roots = (package, wrapper.parent, pathlib.Path(sys.prefix).resolve(),
         pathlib.Path('/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'))

def within(path):
    return any(path == root or root in path.parents for root in roots)

def audit(event, args):
    if event not in ('open','os.listdir','os.scandir') or isinstance(args[0],int):
        return
    path = pathlib.Path(os.path.abspath(os.fsdecode(args[0])))
    if not within(path) or not within(path.resolve()):
        raise PermissionError('probe path outside administrative code roots')
    if event == 'open' and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
        raise PermissionError('probe write')

sys.addaudithook(audit)
site.main()
source = wrapper.read_bytes()
tree = ast.parse(source)
candidate_sets = [
    (ast.unparse(node.targets[0]),ast.unparse(node.value))
    for node in ast.walk(tree)
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Attribute)
    and isinstance(node.targets[0].value,ast.Name) and node.targets[0].value.id == 'environment'
]
assert candidate_sets == [('environment.EVO_RESERVE','FORMAL_RESERVE')]
spec = importlib.machinery.PathFinder.find_spec('womdr',sys.path)
assert pathlib.Path(spec.origin).resolve() == package/'womdr/__init__.py'
relative = {}
for name in ('environment','writers','entry','seed_main','joint_main'):
    resolved = importlib.machinery.PathFinder.find_spec('womdr.'+name,list(spec.submodule_search_locations))
    expected = package / 'womdr' / (name+'.py')
    assert pathlib.Path(resolved.origin).resolve() == expected
    relative[name] = str(expected)
versions = {}
for package_name in ('numpy','scipy','pandas','scikit-learn','torch','omegaconf','hydra-core',
                     'protobuf','tensorflow','waymo-open-dataset-tf-2-12-0','scenarionet','metadrive-simulator'):
    try:
        versions[package_name] = importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        versions[package_name] = None
print(json.dumps({
    'actual_python':sys.executable,'resolved_python':os.path.realpath(sys.executable),'version':sys.version,
    'cwd':str(package),'argv_mode':'no reader execution','sys_path_after_entry_prefix':[str(package), *sys.path[1:]],
    'candidate_module_origins':relative,'distribution_versions':versions,
    'wrapper_sha256':hashlib.sha256(source).hexdigest(),'candidate_assignments':candidate_sets,
    'bytecode_writes_disabled':sys.dont_write_bytecode
},sort_keys=True))
'''


def main(payload):
    require(socket.gethostname() == 'newslab-server-241', 'host_identity')
    table, device = snapshot()
    planned_locations(table, device)
    python_sha = sha(PY.resolve(strict=True).read_bytes())
    emit('interpreter_bytes', invoked=str(PY), resolved=str(PY.resolve()), actual=python_sha, expected=PINS['python'])
    require(python_sha == PINS['python'], 'interpreter_identity')
    exact(DEPENDENCY)
    data, wanted, approved = objects(payload)
    stage(data, approved)
    verify_tree(wanted)
    planned_locations(mounts(), device)
    path_entries = [PACKAGE, PACKAGE/'frozen', PACKAGE/'cl298', DEPENDENCY]
    env = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8', 'PYTHONNOUSERSITE': '1', 'PYTHONDONTWRITEBYTECODE': '1',
           'PYTHONPATH': os.pathsep.join(map(str, path_entries))}
    probe = subprocess.run([str(PY), '-B', '-S', '-c', PROBE, str(ENTRY)], cwd=PACKAGE, env=env,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if probe.returncode != 0:
        emit('python_admin_refused', exit_code=probe.returncode,
             category=probe.stderr.strip().splitlines()[-1].split(':', 1)[0] if probe.stderr.strip() else 'no_stderr')
        raise ValueError('python_admin_probe')
    run_info = json.loads(probe.stdout)
    require(run_info['wrapper_sha256'] == PINS['entry'] and run_info['bytecode_writes_disabled'], 'runtime_probe')
    emit('python_admin', **run_info)
    emit('disposition', value='deployment_verified_formal_signature_pending', payload_sha256=PINS)
