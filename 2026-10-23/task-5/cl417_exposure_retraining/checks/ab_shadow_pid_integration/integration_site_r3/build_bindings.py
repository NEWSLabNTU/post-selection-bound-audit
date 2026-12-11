"""Preserve the verified attribution code and update only the runtime binding."""

import ast
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
R2 = HERE.parent / 'integration_r2'
ROOT = HERE.parents[3]
START_R2 = '68ba571f891d9d217d8719034f2e18b88de4f12ef067eb860699e3d2b297d91a'
PROC_R2 = '9f6fd99299e45afc0ea5e73ca3404f964cae649228842e3058791846d5cc540b'
ROLES_R2 = 'c62e4623e9552875f35b31f95ecc77fb48ace3b107835c4ad8740f6fda042cf4'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f'pinned input changed: {path}')
    return raw.decode().replace('\r\n', '\n')


def store(name, raw):
    if name.endswith('.py'):
        ast.parse(raw, name)
    with (HERE / name).open('xb') as file:
        file.write(raw)
    return {'local': (HERE / name).relative_to(ROOT).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)}


def no_host_proc(source):
    tree = ast.parse(source)
    lines = source.splitlines(keepends=True)
    omit = {'optional', 'proc_read'}
    methods = {'__init__', 'host_is_current', 'snapshot', 'bracket'}
    for node in reversed(tree.body):
        if isinstance(node, ast.FunctionDef) and node.name in omit:
            del lines[node.lineno - 1:node.end_lineno]
        elif isinstance(node, ast.ClassDef) and node.name == 'Bridge':
            for method in reversed(node.body):
                if isinstance(method, ast.FunctionDef) and method.name in methods:
                    del lines[method.lineno - 1:method.end_lineno]
    revised = ''.join(lines).replace('import runpy\n', '').replace(
        'Use a site-bound read-only alias and an unchanged private /proc.',
        'Verified attribution logic over limited identity records and private /proc.')
    if '/environ' in revised or 'host_proc' in revised or "path / 'environ'" in revised:
        raise ValueError('host proc or environment reader survived extraction')
    return revised


def replace(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f'expected one binding anchor: {old}')
    return source.replace(old, new)


def start_r3(source):
    source = source.replace('start_shadow_r2.py', 'start_shadow_r3.py').replace('shadow_pid_integration_r2', 'shadow_pid_integration_r3')
    source = replace(source, "'control/supervise_private_scope.py'}",
                     "'control/supervise_private_scope.py', 'control/shadow_proc_base.py', 'control/identity_broker.py'}")
    source = replace(source, "1, 'SCOPED_READONLY', 'READY', 'READY'", "1, 'LIMITED_PEERCRED_RPC', 'READY', 'READY'")
    source = replace(source, "    env = lock['execution_environment']\n", """    if (receipt['live_namespaces'] != {name: site['namespaces'][name] for name in ('pid', 'mnt', 'net')}
            or os.path.lexists(root / 'control/host_proc')):
        raise ValueError('unbound namespaces or broad host-dataset projection')
    env = lock['execution_environment']
""")
    source = replace(source, "if os.path.lexists(root / 'control/launch_hold.json'):",
                     "if any(os.path.lexists(root / flag) for flag in ('control/launch_hold.json', 'records/transport_lost.json')):")
    return source


def delta(old, new, from_name, to_name):
    return ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), from_name, to_name)).encode()


def main():
    proc = read(R2 / 'py39/shadow_proc.py', PROC_R2)
    start = read(R2 / 'start_shadow_r2.py', START_R2)
    original_roles = json.loads(read(R2 / 'PACKAGE_ROLES_UNSIGNED_R2.json', ROLES_R2))
    roles = original_roles['roles']
    base, intake = no_host_proc(proc), start_r3(start)
    roles['control/shadow_proc_base.py'] = store('shadow_proc_base.py', base.encode())
    roles['control/start_shadow_r3.py'] = store('start_shadow_r3.py', intake.encode())
    store('shadow_proc_base.diff', delta(proc, base, 'r2/shadow_proc.py', 'r3/shadow_proc_base.py'))
    store('start_shadow_r3.diff', delta(start, intake, 'r2/start_shadow_r2.py', 'r3/start_shadow_r3.py'))
    del roles['control/start_shadow_r2.py']
    for name in ('identity_broker.py', 'shadow_proc.py', 'supervise_private_scope.py'):
        path = HERE / name
        raw = path.read_bytes()
        ast.parse(raw, name)
        roles['control/' + name] = {'local': path.relative_to(ROOT).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)}
    for role in roles.values():
        raw = (ROOT / role['local']).read_bytes()
        if (len(raw), sha(raw)) != (role['bytes'], role['sha256']):
            raise ValueError('role bytes differ: ' + role['local'])
    output = {
        'state': 'UNSIGNED_REVIEW_ONLY', 'proposed_attempt': original_roles['proposed_attempt'], 'roles': roles,
        'preparation': ['separate authorized preparation file', 'exclusive shadow root and role layout',
                        'same-host AF_UNIX and SO_PEERCRED reachability across actual private namespaces',
                        'real controller_ready and synthetic predecessor exit receipts',
                        'remaining existing fixture/deploy, site lock, separate approval, release'],
    }
    record = store('PACKAGE_ROLES_UNSIGNED_R3.json', (json.dumps(output, indent=2, sort_keys=True) + '\n').encode())
    print(json.dumps({'catalog': record, 'roles': len(roles)}))


if __name__ == '__main__':
    main()
