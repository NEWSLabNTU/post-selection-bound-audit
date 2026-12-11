"""Exercise the actual sender, transport logging, preflight and auditor using only local fixtures."""

import json
import shutil
import stat
import subprocess
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from unittest.mock import patch

import gpu_v4_r2_target_boundary as boundary
import run_gpu_v4_r2_scope_118 as sender


HERE = Path(__file__).resolve().parent
RECORDS = HERE / 'records/gpu_v4_r2_integration_rehearsal'
RECORDS.mkdir()
MANIFEST, FILES = sender.load_bundle(sender.BUNDLE)
OUTER = json.loads(FILES[sender.OUTER])
PACKET = json.loads(FILES['packet.json'])
MOUNT = json.loads(FILES['config.json'])['mtr']['mount']
BOUNDARY = sender.BOUNDARY.read_bytes()
SETTINGS = [[sender.GPU[0], 'Enabled', '450.00', 'N/A', 'N/A']]
TOOLS = {'/usr/bin/bwrap': b'fixture bubblewrap', '/usr/bin/strace': b'fixture strace'}


class TargetPath(PurePosixPath):
    def resolve(self, strict):
        assert strict
        return self

    def is_file(self):
        return str(self) == sender.H5

    def stat(self):
        assert str(self) in TOOLS
        return SimpleNamespace(st_mode=stat.S_IFREG | 0o755)

    def lstat(self):
        return SimpleNamespace(st_mode=stat.S_IFREG | 0o644)


def target_proof(spec, mount_case):
    def smi(kind, fields):
        return [[*sender.GPU, 'NVIDIA GeForce RTX 4090']] if kind == 'gpu' else []

    def findmnt(argv, timeout):
        assert argv[:4] == ['/usr/bin/findmnt', '--json', '--list', '--target'] and timeout == 8
        row = {'target': MOUNT['path'], 'source': MOUNT['source'], 'fstype': MOUNT['fstype'], 'options': 'rw,nodev'}
        if mount_case == 'wrong_source':
            row['source'] = '/dev/sda1'
        return sender.encode({'filesystems': [] if mount_case == 'mount_missing' else [row]})

    # Existing source values are checked against the bound packet; the stub hashes
    # named source fixture tokens only, with the real hashing used for the tools.
    def read_bytes(path):
        return TOOLS[str(path)] if str(path) in TOOLS else str(path).encode()

    real_hash = boundary.hashlib.sha256

    def digest(raw):
        source = spec['sources'].get(raw.decode())
        return SimpleNamespace(hexdigest=lambda: source) if source else real_hash(raw)

    with (patch.object(boundary, 'Path', TargetPath),
          patch.object(TargetPath, 'read_bytes', read_bytes, create=True),
          patch.object(boundary, 'hashlib', SimpleNamespace(sha256=digest)),
          patch.object(boundary, 'smi', smi),
          patch.object(boundary, 'os', SimpleNamespace(
              uname=lambda: SimpleNamespace(nodename=boundary.TARGET),
              path=SimpleNamespace(lexists=lambda path: False), geteuid=lambda: 123, getuid=lambda: 123,
              listxattr=lambda path: [], access=lambda *args: True, X_OK=1)),
          patch.object(boundary, 'subprocess', SimpleNamespace(check_output=findmnt))):
        return boundary.preflight(spec)


def synthetic_evidence(proof, variant):
    environment = PACKET['environment']
    sources = dict(PACKET['existing_sources'])
    sources.update({f'{sender.TASK}/code/{name}': row['sha256'] for name, row in PACKET['files'].items()
                    if name.endswith('.py')})
    policy = sender.encode({'argv': json.loads(FILES['candidate_inner_argv.json']), 'sources': sources,
                            'environment': environment, 'runtime_binaries': proof['tools'],
                            'before_gpu_settings': SETTINGS})
    stdout = ('CL829_V2_PREINIT ' + json.dumps({
        'pid': 151, 'environment': environment, 'policy_sha256': sender.sha(policy),
        'config_sha256': MANIFEST['config.json'],
    }) + '\n').encode()
    ipc = '/dev/shm/cl829-fixture'
    calls = [
        'execve("/usr/bin/python", ["python"], 0x0) = 0',
        f'openat(AT_FDCWD, "{sender.H5}", O_RDONLY) = 4<{sender.H5}>',
        f'openat(AT_FDCWD, "{ipc}", O_RDWR|O_CREAT|O_EXCL, 0600) = 5<{ipc}>',
        f'unlink("{ipc}") = 0',
        '+++ exited with 0 +++',
    ]
    if variant == 'offline_refusal':
        calls.pop()
    trace = ''.join(f'151 1700000000.{i:06} {call}\n' for i, call in enumerate(calls)).encode()
    observations = [[sender.GPU[0], 881]]
    receipt = {'status': 0, 'issue': None, 'signals': [], 'samples': [observations],
               'remaining_sampled_own_gpu_processes': [], 'own_ipc_entries_left': [],
               'card_settings_after': SETTINGS, 'settings_equal': True,
               'trace_sha256': sender.sha(trace), 'stdout_sha256': sender.sha(stdout),
               'policy_sha256': sender.sha(policy), 'configuration_sha256': MANIFEST['config.json'],
               'ready_for_offline_scope_audit': True}
    attached = (f'CL829_V4_R2_PREFLIGHT {json.dumps(proof)}\nCL829_V2_ATTACHED 1 {observations}\n'
                f'CL829_V2_EXIT {json.dumps(receipt)}\n').encode()
    raw = dict(zip(('policy.json', 'trace.txt', 'stdout.txt', 'exit.json'),
                   (policy, trace, stdout, sender.encode(receipt))))
    paths = {f'{sender.TASK}/{boundary.EVIDENCE[name]}': data for name, data in raw.items()}
    with (patch.object(boundary, 'Path', TargetPath),
          patch.object(TargetPath, 'read_bytes', lambda path: paths[str(path)], create=True),
          patch.object(boundary, 'smi', lambda kind, fields: SETTINGS if kind == 'gpu' else []),
          patch.object(boundary, 'os', SimpleNamespace(
              uname=lambda: SimpleNamespace(nodename=boundary.TARGET),
              listdir=lambda path: []))):
        wire = boundary.collect(TargetPath(sender.TASK))
    if variant == 'missing_trace':
        del wire['files']['trace.txt']
    elif variant == 'gpu_remaining':
        wire['gpu_processes'] = [[sender.GPU[0], '881']]
    elif variant == 'ipc_remaining':
        wire['private_ipc_entries'] = ['fixture']
    elif variant == 'settings_changed':
        wire['gpu_settings'] = [[*SETTINGS[0][:2], '449.00', *SETTINGS[0][3:]]]
    return attached, sender.encode(wire)


class Substitute:
    def __init__(self, variant):
        self.variant = variant
        self.calls = []
        self.client = sender.load_transport()
        self.client.ssh = lambda host, argv: ['substitute', host, *argv]
        self.client.subprocess = SimpleNamespace(run=self.run, TimeoutExpired=subprocess.TimeoutExpired)
        self.wire = None

    def run(self, command, *, input, capture_output, timeout):
        _, host, *argv = command
        assert host == '118' and capture_output
        self.calls.append((argv, sender.sha(input), timeout))
        output, status = b'', 0
        if argv == ['nvidia-smi']:
            assert len(self.calls) == 1 and not input
            output = b'SUBSTITUTE FIRST nvidia-smi\n'
        elif argv[-1] == '-':
            assert argv == [*OUTER[:-1], '-c', BOUNDARY.decode(), 'preflight-exec', argv[7], *OUTER]
            assert input == FILES[sender.PROGRAM] and timeout == sender.TARGET_TIMEOUT
            self.client.RECORDS.joinpath('substitute_received_program.py.txt').write_bytes(input)
            if self.variant == 'lost_transport':
                raise subprocess.TimeoutExpired(command, timeout, output=b'fixture connection lost')
            try:
                proof = target_proof(json.loads(argv[7]), self.variant)
            except ValueError as error:
                assert 'NAS mount is absent or differs' in str(error)
                return SimpleNamespace(returncode=1, stdout=b'', stderr=str(error).encode())
            output, self.wire = synthetic_evidence(proof, self.variant)
            if self.variant == 'nonzero':
                status = 1
        else:
            assert argv == [*OUTER, 'collect', sender.TASK]
            assert input == BOUNDARY and self.wire is not None
            output = self.wire
        return SimpleNamespace(returncode=status, stdout=output, stderr=b'')


def check(variant, expected_calls, expected, directory=sender.BUNDLE):
    substitute = Substitute(variant)
    record = RECORDS / variant
    try:
        outcome = sender.run_once(substitute.client, directory, record)
        result, reason = outcome['result'], None
    except (ValueError, RuntimeError) as error:
        result, reason = 'STOP_FIRST_FAILURE', str(error)
    assert len(substitute.calls) == expected_calls, variant
    assert result == expected, (variant, result, reason)
    if expected_calls:
        assert json.loads((record / 'disposition.json').read_bytes())['result'] == result
    else:
        assert not record.exists()
    print('CL829_INTEGRATION_CASE', json.dumps({
        'case': variant, 'result': result, 'substitute_calls': expected_calls, 'reason': reason,
        'log': str(record), 'stdin_sha256': [digest for _, digest, _ in substitute.calls],
    }, sort_keys=True))
    return record


STOP = 'STOP_FIRST_FAILURE'
REVIEW = 'SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED'
valid = check('valid', 3, REVIEW)
assert (valid / 'substitute_received_program.py.txt').read_bytes() == FILES[sender.PROGRAM]
for single_failure, calls in (
    ('wrong_source', 2), ('mount_missing', 2), ('nonzero', 2), ('lost_transport', 2),
    ('missing_trace', 3), ('gpu_remaining', 3), ('ipc_remaining', 3),
    ('settings_changed', 3), ('offline_refusal', 3),
):
    check(single_failure, calls, STOP)
check('old_package', 0, STOP, HERE / 'prepared_recovery_v1')
for variant, member, new in (
    ('modified_program', sender.PROGRAM, b'#' + FILES[sender.PROGRAM][1:]),
    ('modified_outer', sender.OUTER, sender.encode([*OUTER[:-2], '-E', '-'])),
    ('modified_config', 'config.json', FILES['config.json'] + b' '),
    ('modified_auditor', sender.AUDITOR, b'#' + FILES[sender.AUDITOR][1:]),
):
    directory = RECORDS / f'{variant}_package'
    shutil.copytree(sender.BUNDLE, directory)
    (directory / member).write_bytes(new)
    check(variant, 0, STOP, directory)

print('CL829_GPU_V4_R2_INTEGRATION PASS cases=15 socket_calls=0 target_execution=0')
