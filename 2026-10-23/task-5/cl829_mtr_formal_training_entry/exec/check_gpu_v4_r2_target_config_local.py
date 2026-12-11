"""Check the exact final request against the original, digest-bound entry without training."""
import ast
import base64
import copy
import json
import os
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from unittest.mock import patch

import run_gpu_v4_r2_config_118 as sender


HERE = Path(__file__).resolve().parent
ENTRY = HERE / 'entry_r2'
OLD = HERE / 'prepared_gpu_boundary_v4_r2'
RECORDS = HERE / 'records/gpu_v4_r2_config_rehearsal'
RECORDS.mkdir()
manifest, files = sender.load_bundle(sender.BUNDLE)
config_path = sender.BUNDLE / 'config.json'
config = json.loads(files['config.json'])
old_config = json.loads((OLD / 'config.json').read_bytes())
digest = manifest['config.json']
layout = {'__name__': 'fixture_bound_layout'}
exec(compile(files['gpu_boundary_v2_layout.py'], 'gpu_boundary_v2_layout.py', 'exec'), layout)
packet = json.loads(files['packet.json'])
invoke = ast.parse(files[sender.PROGRAM]).body[-1].value
assert json.loads(ast.literal_eval(invoke.args[0].args[0])) == packet
assert ast.literal_eval(invoke.args[1]).encode() == files['gpu_boundary_v2_layout.py']
assert base64.b64decode(packet['files']['config.json']['base64'], validate=True) == config_path.read_bytes()
assert packet['files']['config.json']['sha256'] == digest == json.loads(files['candidate_inner_argv.json'])[-1]
expected = copy.deepcopy(old_config)
expected['fields']['write_domain']['value'] = layout['TASK']
assert config == expected
for name in ('candidate_outer_argv.json', sender.AUDITOR, 'gpu_boundary_v2_layout.py',
             'gpu_boundary_v2_probe.py', 'registration.json'):
    assert files[name] == (OLD / name).read_bytes()
for name, expected_sha in config['fields']['entry_code_sha256']['value'].items():
    assert sender.sha((ENTRY / name).read_bytes()) == expected_sha == packet['existing_sources'][f"{layout['LEGACY']}/entry/{name}"]
print('FINAL_REQUEST_CONFIG_AND_ENTRY_BYTES', json.dumps({
    'config_sha256': digest, 'program_sha256': manifest[sender.PROGRAM], 'entry_files': len(config['fields']['entry_code_sha256']['value']),
}, sort_keys=True))

sys.path.insert(0, str(ENTRY))
import entry_launcher
import train_entry


task = PurePosixPath(layout['TASK'])
replica = PurePosixPath(layout['REPLICA'])


def verify_paths(document):
    fields, mtr = document['fields'], document['mtr']
    domain = PurePosixPath(fields['write_domain']['value'])
    output = PurePosixPath(fields['output_dir']['value'])
    status = PurePosixPath(mtr['mount_status_path'])
    cache = PurePosixPath(fields['cache_path']['value'])
    if domain != task or not output.is_relative_to(task / 'runs') or '..' in output.parts:
        raise ValueError('Run output or budget domain differs from the isolated task root')
    if status != task / 'control/mount_status.json':
        raise ValueError('Mount-failure report leaves the task control path')
    if (PurePosixPath(mtr['replica']['path']) != replica or mtr['replica']['mount'] != mtr['mount']
            or not replica.is_relative_to(PurePosixPath(mtr['mount']['path']))):
        raise ValueError('Replica differs from the separately writable NAS root')
    assert str(PurePosixPath(mtr['mount']['path'])) in layout['READONLY_MOUNTS']
    assert cache == PurePosixPath(sender.H5).parent and not cache.is_relative_to(replica)
    assert PurePosixPath(mtr['registration']['path']) == task / 'registration.json'
    return {'output': str(output), 'write_domain': str(domain), 'mount_status': str(status),
            'replica': str(replica), 'cache_input': str(cache)}


print('BOUND_WRITE_DESTINATIONS', json.dumps(verify_paths(config), sort_keys=True))
for field_path, value, error_text in (
    (('fields', 'write_domain', 'value'), str(task.parent), 'budget domain'),
    (('mtr', 'mount_status_path'), str(task.parent / 'mount_status.json'), 'task control'),
    (('mtr', 'replica', 'path'), str(replica.parent), 'NAS root'),
):
    changed = copy.deepcopy(config)
    owner = changed
    for part in field_path[:-1]:
        owner = owner[part]
    owner[field_path[-1]] = value
    try:
        verify_paths(changed)
    except ValueError as exc:
        assert error_text in str(exc)
        print('WRITE_DESTINATION_REFUSAL', '.'.join(field_path), str(exc))
    else:
        raise AssertionError(field_path)


runtime = train_entry.mtr_runtime
real_bound = runtime.bound
registration = config['mtr']['registration']
mount = config['mtr']['mount']
mountinfo = f"41 31 0:60 / {mount['path']} rw - {mount['fstype']} {mount['source']} rw\n"


def fixture_binding(binding):
    assert binding == registration
    return real_bound({'path': str((sender.BUNDLE / 'registration.json').resolve()), 'sha256': binding['sha256']})


def fixture_path(path):
    if path == '/proc/self/mountinfo':
        return SimpleNamespace(read_text=lambda: mountinfo)
    assert path == str((sender.BUNDLE / 'registration.json').resolve())
    return Path(path)


def check_entry(path, expected_refusal=None):
    raw = path.read_bytes()
    document = json.loads(raw)
    argv = ['--mode', 'segment', '--config', str(path), '--config-sha256', sender.sha(raw)]
    interpreter = document['fields']['interpreter_path']['value']
    actual_isfile = os.path.isfile
    with (patch.object(entry_launcher.os.path, 'isfile', lambda p: p == interpreter or actual_isfile(p)),
          patch.object(entry_launcher, 'check_pth', return_value={})):
        launched, environment, _ = entry_launcher.build(argv, packet['environment'], str(ENTRY))
    startup = {'executable': launched[0], 'orig_argv': launched, 'flags': {'dont_write_bytecode': True},
               'env': train_entry.entry_determinism.snapshot_env(environment),
               'launch_record_raw': environment[entry_launcher.RECORD_VARIABLE]}
    reached = []

    def stop_before_runtime(args, values, config_sha, flow, backend, startup, launch):
        train_entry.check_fresh_root(values, flow)
        assert args.mode == flow == launch['mode'] == 'segment'
        assert config_sha == digest and backend.disk_path == str(task)
        assert backend.opened is None and values['mtr']['purpose'] == 'smoke'
        reached.append(config_sha)
        return {'state': 'validated_before_runtime', 'config_sha256': config_sha}

    stdout = StringIO()
    with (patch.object(train_entry, 'STARTUP', startup),
          patch.object(train_entry, 'run_inner', stop_before_runtime),
          patch.object(runtime, 'bound', fixture_binding),
          patch.object(runtime, 'Path', fixture_path),
          patch.dict(os.environ, environment, clear=True), redirect_stdout(stdout)):
        code = train_entry.main(argv)
    raw_result = stdout.getvalue().strip()
    print('ACTUAL_SEGMENT_ENTRY', path.name, raw_result)
    result = json.loads(raw_result)
    if expected_refusal:
        assert code == train_entry.EXIT_CONFIG and not reached
        assert expected_refusal in result['refused'][0] and len(result['refused']) == 1
    else:
        assert code == 0 and reached == [digest]


check_entry(config_path)
check_entry(OLD / 'config.json', 'is outside write_domain')
bad_config = copy.deepcopy(config)
bad_config['fields']['write_domain']['value'] = str(task / 'other')
bad_path = RECORDS / 'one_field_refusal.json'
bad_path.write_bytes(sender.encode(bad_config))
check_entry(bad_path, 'is outside write_domain')

# Exercise the real mount-failure writer on a local mapping of the validated control path.
control = RECORDS / 'mapped-task/control'
control.mkdir(parents=True)
fault_path = control / 'mount_status.json'
fault_options = {**config['mtr'], 'mount_status_path': str(fault_path)}
fault_values = {'write_domain': str(control.parent), 'run_identity': config['fields']['run_identity']['value'],
                'mtr': fault_options}
train_entry.mtr_ordered_data.report_mount_error(fault_values, runtime.MountLost('synthetic mount interruption'))
assert json.loads(fault_path.read_bytes())['attempt'] == fault_values['run_identity']
escaped = RECORDS / 'out-of-domain.json'
fault_options['mount_status_path'] = str(escaped)
try:
    train_entry.mtr_ordered_data.report_mount_error(fault_values, runtime.MountLost('synthetic mount interruption'))
except ValueError as exc:
    assert 'leaves the admitted task write domain' in str(exc) and not escaped.exists()
    print('ACTUAL_MOUNT_REPORT_WRITER', fault_path.name, str(exc))
else:
    raise AssertionError('Mount failure reporter accepted an outside path')

legacy_checker = HERE / 'check_gpu_v4_r2_integration_local.py'
legacy_raw = legacy_checker.read_bytes()
assert sender.sha(legacy_raw) == '94e63d795ce0da5216dfc1f07e8274f4137e312fc7fb3b706044f8df2ac84436'
legacy = legacy_raw.decode()
for before, after in (
    ('import run_gpu_v4_r2_scope_118 as sender', 'import run_gpu_v4_r2_config_118 as sender'),
    ('records/gpu_v4_r2_integration_rehearsal', 'records/gpu_v4_r2_config_rehearsal/integration'),
    ("HERE / 'prepared_recovery_v1'", "HERE / 'prepared_gpu_boundary_v4_r2'"),
):
    assert legacy.count(before) == 1
    legacy = legacy.replace(before, after)
exec(compile(legacy, str(legacy_checker), 'exec'), {'__file__': str(legacy_checker)})
print('CL829_TARGET_CONFIG_LOCAL PASS no_runtime_imports_or_remote_calls')
