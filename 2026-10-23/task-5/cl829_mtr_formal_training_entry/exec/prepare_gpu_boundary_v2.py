"""Build a digest-bound candidate locally from the exact prior 118 native config."""

import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path

from gpu_boundary_v2_layout import DEVICES, ENVIRONMENT, LEGACY, PYTHON, REPLICA, TASK, command
from prepare_scope_recovery import normalized


HERE = Path(__file__).resolve().parent
BASE_SHA = 'c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + '\n').encode()


def main():
    raw = (HERE / 'records/formal_basis_118_r2/base_config.json').read_bytes()
    if sha(raw) != BASE_SHA:
        raise ValueError('Prior applied native smoke config differs')
    base = json.loads(raw)
    config = copy.deepcopy(base)
    attempt = 'cl829-scope-recovery-v2-a'
    identity = 'cl829-scope-recovery-v2-118'
    registration = encode({'identity': identity, 'dataset': 'nuplan', 'seed': 20261006,
                           'purpose': 'smoke', 'attempt_ids': [attempt], 'approved_restart_bases': []})
    config['fields']['run_identity']['value'] = attempt
    config['fields']['output_dir']['value'] = TASK + '/runs/native_a'
    config['mtr'].update(registered_identity=identity, mount_status_path=TASK + '/control/mount_status.json',
                         registration={'path': TASK + '/registration.json', 'sha256': sha(registration)})
    config['mtr']['replica']['path'] = REPLICA
    if normalized(base) != normalized(config) or config['mtr']['reference_backward'] is not False:
        raise ValueError('The scientific configuration projection differs')
    config_raw = encode(config)
    layout = (HERE / 'gpu_boundary_v2_layout.py').read_bytes()
    target = (HERE / 'gpu_boundary_v2_target.py').read_bytes()
    files = {'config.json': config_raw, 'registration.json': registration, 'gpu_boundary_v2_layout.py': layout,
             'gpu_boundary_v2_probe.py': (HERE / 'gpu_boundary_v2_probe.py').read_bytes()}
    existing = {LEGACY + '/entry/' + name: value for name, value in base['fields']['entry_code_sha256']['value'].items()}
    existing[LEGACY + '/configs/segment_a_supp05.json'] = BASE_SHA
    environment = {'PATH': '/usr/bin:/bin', 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1',
                   'PYTHONDONTWRITEBYTECODE': '1', **ENVIRONMENT, **base['fields']['required_process_env']['value']}
    packet = {'files': {name: {'sha256': sha(data), 'base64': base64.b64encode(data).decode()} for name, data in files.items()},
              'environment': environment, 'existing_sources': existing}
    request = target + ('\nrun(json.loads(' + repr(json.dumps(packet)) + '), ' + repr(layout.decode()) + ')\n').encode()
    compile(request, 'candidate_remote_program.py', 'exec')
    output = HERE / 'prepared_gpu_boundary_v2'
    output.mkdir()
    previous = HERE / 'prepared_recovery_v1'
    diff = {}
    for old, new, data in (
        (previous / 'config.json', 'config.json', config_raw),
        (HERE / 'supervise_scope_validation_118.py', 'gpu_boundary_v2_target.py', target),
        (HERE / 'recovery_scope_guard.py', 'gpu_boundary_v2_probe.py', files['gpu_boundary_v2_probe.py']),
        (HERE / 'check_recovery_trace.py', 'audit_gpu_boundary_v2.py', (HERE / 'audit_gpu_boundary_v2.py').read_bytes()),
    ):
        diff[new + '.diff'] = ''.join(difflib.unified_diff(
            old.read_text(encoding='utf-8').splitlines(True), data.decode().splitlines(True),
            fromfile=old.name, tofile=new)).encode()
    rendered_argv = command(environment, sha(config_raw), set(DEVICES))
    artifacts = {**files, **diff, 'candidate_remote_program.py': request, 'packet.json': encode(packet),
                 'candidate_outer_argv.json': encode([PYTHON, '-I', '-S', '-B', '-']),
                 'candidate_inner_argv.json': encode(rendered_argv)}
    manifest = {name: sha(contents) for name, contents in sorted(artifacts.items())}
    output.mkdir()
    for name, data in {**artifacts, 'manifest.json': encode(manifest)}.items():
        with (output / name).open('xb') as file:
            file.write(data)
    print('GPU_BOUNDARY_V2_PREPARED', json.dumps({'base_sha256': BASE_SHA,
          'science_projection_sha256': sha(encode(normalized(config))),
          'source_code_unchanged': True, 'file_manifest_sha256': sha(encode(manifest)),
          'rendered_target_sha256': manifest['candidate_remote_program.py'],
          'config_sha256': manifest['config.json'], 'target_invocations': 0}, sort_keys=True))


if __name__ == '__main__':
    main()
