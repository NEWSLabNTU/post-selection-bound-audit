"""PC-only synthetic checks for the proposed scope repair. No real training data."""

import ast
import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import check_recovery_trace as trace
import prepare_scope_recovery as prepare
import recovery_scope_guard as guard


HERE = Path(__file__).resolve().parent
ROOT = prepare.ROOT
RESULTS = []


def check(name, value):
    print('LOCAL_RECOVERY_CASE', json.dumps({'case': name, 'expected': True, 'observed': bool(value)}, sort_keys=True))
    if not value:
        raise AssertionError(name)
    RESULTS.append(name)


def refuses(function):
    try:
        function()
    except (ValueError, RuntimeError, OSError):
        return True
    return False


class Backend:
    def __init__(self, abi=3, fail_privileges=False):
        self.version, self.events, self.fail_privileges = abi, [], fail_privileges

    def abi(self):
        self.events.append('abi')
        return self.version

    def create(self):
        self.events.append('create')
        return 17

    def add(self, descriptor, root, mask):
        self.events.append(('add', root, mask))

    def no_new_privs(self):
        self.events.append('no_new_privs')
        if self.fail_privileges:
            raise OSError('synthetic no_new_privs refusal')

    def restrict(self, descriptor):
        self.events.append('restrict')

    def close(self, descriptor):
        self.events.append('close')


def main():
    directory = HERE / 'prepared_recovery_v1'
    policy = json.loads((directory / 'policy.json').read_bytes())
    check('valid_complete_policy', guard.validate_policy(policy) == prepare.environment())
    changed = copy.deepcopy(policy)
    changed['environment']['HOME'] = '/home/thsxw'
    check('user_home_fallback_refused', refuses(lambda: guard.validate_policy(changed)))
    changed = copy.deepcopy(policy)
    changed['environment']['CUDA_CACHE_PATH'] = '/home/thsxw/.nv/ComputeCache'
    check('old_cuda_cache_path_refused', refuses(lambda: guard.validate_policy(changed)))
    changed = copy.deepcopy(policy)
    changed['entry_flags'].remove('-S')
    check('late_site_guard_refused', refuses(lambda: guard.validate_policy(changed)))
    changed = copy.deepcopy(policy)
    changed['write_roots'].append('/home/thsxw/.nv')
    check('outside_whitelist_refused', refuses(lambda: guard.validate_policy(changed)))
    backend = Backend()
    check('kernel_wiring_abi3', guard.enforce(policy, backend) == 3)
    check('kernel_wiring_order', backend.events == ['abi', 'create',
          ('add', policy['write_roots'][0], guard.WRITE_MASK), ('add', policy['write_roots'][1], guard.WRITE_MASK),
          'no_new_privs', 'restrict', 'close'])
    backend = Backend(2)
    check('old_kernel_no_fallback', refuses(lambda: guard.enforce(policy, backend)) and backend.events == ['abi'])
    backend = Backend(fail_privileges=True)
    check('privilege_guard_no_fallback', refuses(lambda: guard.enforce(policy, backend)) and 'restrict' not in backend.events)
    positive = ('1 100.0 execve("/usr/bin/python", ["python"], 0x0) = 0\n'
                '1 100.1 clone(child_stack=NULL, flags=SIGCHLD) = 2\n'
                '2 100.2 openat(AT_FDCWD, "' + ROOT + '/out", O_WRONLY|O_CREAT, 0600) = 3<' + ROOT + '/out>\n'
                '2 100.3 +++ exited with 0 +++\n1 100.4 wait4(2, NULL, 0, NULL) = 2\n1 100.5 +++ exited with 0 +++\n')
    inspect = lambda text: trace.examine(text.encode(), policy['write_roots'], [])
    check('task_write_and_process_tree_pass', inspect(positive)['result'] == 'PASS')
    check('outside_success_refused', inspect(positive.replace(ROOT + '/out', '/home/thsxw/.nv/ComputeCache'))['result'] == 'REFUSE')
    existing = positive.replace('openat(AT_FDCWD, "' + ROOT + '/out", O_WRONLY|O_CREAT, 0600) = 3<' + ROOT + '/out>',
                                'mkdir("/home/thsxw/.nv/ComputeCache", 0700) = -1 EEXIST (File exists)')
    check('old_eexist_not_repair_pass', inspect(existing)['result'] == 'REFUSE')
    check('unknown_syscall_refused', inspect(positive.replace('wait4(2, NULL, 0, NULL)', 'unknown_file_call(2)'))['result'] == 'REFUSE')
    check('missing_child_exit_refused', inspect(positive.replace('2 100.3 +++ exited with 0 +++\n', ''))['result'] == 'REFUSE')
    check('failed_descendant_refused', inspect(positive.replace('2 100.3 +++ exited with 0', '2 100.3 +++ exited with 1'))['result'] == 'REFUSE')
    check('missing_parent_edge_refused', inspect(positive.replace('1 100.1 clone(child_stack=NULL, flags=SIGCHLD) = 2\n', ''))['result'] == 'REFUSE')
    check('other_h5_refused', inspect(positive.replace(ROOT + '/out', '/some/other/data.h5'))['result'] == 'REFUSE')
    split = positive.replace('1 100.1 clone(child_stack=NULL, flags=SIGCHLD) = 2',
                             '1 100.1 clone(child_stack=NULL, <unfinished ...>\n1 100.15 <... clone resumed>flags=SIGCHLD) = 2')
    check('unfinished_resumed_pair_pass', inspect(split)['result'] == 'PASS')
    check('unmatched_resumed_refused', inspect(split.replace('1 100.1 clone(child_stack=NULL, <unfinished ...>\n', ''))['result'] == 'REFUSE')
    relative = positive.replace('openat(AT_FDCWD, "' + ROOT + '/out"', 'openat(3<' + ROOT + '>, "out"')
    check('annotated_relative_write_pass', inspect(relative)['result'] == 'PASS')
    check('unannotated_relative_write_refused', inspect(relative.replace('3<' + ROOT + '>', '3'))['result'] == 'REFUSE')
    check('traversal_refused', inspect(positive.replace(ROOT + '/out', ROOT + '/../elsewhere'))['result'] == 'REFUSE')
    config = json.loads((directory / 'config.json').read_bytes())
    base = json.loads((HERE / 'records/formal_basis_118_r2/base_config.json').read_bytes())
    check('science_equal', prepare.normalized(config) == prepare.normalized(base))
    changed = copy.deepcopy(config)
    changed['fields']['precision']['value'] = '16-mixed'
    check('precision_change_detected', prepare.normalized(changed) != prepare.normalized(base))
    changed = copy.deepcopy(config)
    changed['mtr']['reference_backward'] = True
    check('operator_change_detected', prepare.normalized(changed) != prepare.normalized(base))
    for name in ('recovery_scope_guard.py', 'recovery_scope_child_probe.py', 'supervise_scope_validation_118.py'):
        source = (HERE / name).read_bytes()
        tree = ast.parse(source)
        imports = [node.module.split('.')[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module]
        imports += [alias.name.split('.')[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names]
        check('no_heavy_import_' + name, not set(imports) & set(guard.HEAVY))
    fixture = HERE / 'records/local_recovery_fixture_v1'
    fixture.mkdir()
    environment = {key: str(fixture / key.lower()) for key in guard.CACHE_KEYS}
    for path in environment.values():
        Path(path).mkdir()
    with (fixture / 'environment.json').open('x', encoding='utf-8') as handle:
        json.dump(environment, handle)
    child = subprocess.run([sys.executable, '-I', '-S', '-B', str(HERE / 'recovery_env_fixture.py'),
                            str(fixture / 'environment.json'), '1'],
                           env=dict(os.environ, **environment), capture_output=True, text=True, timeout=30)
    with (fixture / 'stdout.txt').open('x', encoding='utf-8') as handle:
        handle.write(child.stdout)
    with (fixture / 'stderr.txt').open('x', encoding='utf-8') as handle:
        handle.write(child.stderr)
    check('real_pc_child_and_grandchild_environment', child.returncode == 0 and child.stdout.count('LOCAL_ENV_FIXTURE ') == 2)
    print('LOCAL_RECOVERY_RESULT', json.dumps({'result': 'PASS', 'cases': len(RESULTS),
          'linux_kernel_enforcement_tested': False, 'cuda_or_training_tested': False,
          'scripts': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                      for name in ('recovery_scope_guard.py', 'check_recovery_trace.py', 'recovery_env_fixture.py')}}, sort_keys=True))


if __name__ == '__main__':
    main()
