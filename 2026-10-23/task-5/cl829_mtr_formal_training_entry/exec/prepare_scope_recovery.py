"""Prepare reviewable PC-only repair/config/packet artifacts. Never contacts a server."""

import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = '/home/thsxw/mtr_formal_118/scope_recovery_v1'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v1'
PYTHON = '/home/thsxw/cl820/cl823/venv/bin/python'
BASE_SHA = 'c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c'
CODE = ('recovery_scope_guard.py', 'recovery_scope_child_probe.py')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()


def environment():
    return {key: ROOT + '/isolation/' + suffix for key, suffix in {
        'HOME': 'home', 'TMPDIR': 'tmp', 'TMP': 'tmp_win_compat', 'TEMP': 'temp_win_compat',
        'XDG_CACHE_HOME': 'xdg_cache', 'XDG_CONFIG_HOME': 'xdg_config', 'XDG_DATA_HOME': 'xdg_data',
        'MPLCONFIGDIR': 'matplotlib', 'TORCH_HOME': 'torch', 'TORCH_EXTENSIONS_DIR': 'torch_extensions',
        'CUDA_CACHE_PATH': 'cuda_cache'}.items()}


def normalized(document):
    result = copy.deepcopy(document)
    for key in ('run_identity', 'output_dir'):
        result['fields'][key]['value'] = '<bookkeeping>'
    for key in ('registered_identity', 'registration', 'mount_status_path'):
        result['mtr'][key] = '<bookkeeping>'
    result['mtr']['replica']['path'] = '<bookkeeping>'
    return result


def main():
    source = HERE / 'records/formal_basis_118_r2/base_config.json'
    raw = source.read_bytes()
    if sha(raw) != BASE_SHA:
        raise ValueError('The exact prior native smoke configuration differs')
    base = json.loads(raw)
    config = copy.deepcopy(base)
    config['fields']['run_identity']['value'] = 'cl829-scope-recovery-a'
    config['fields']['output_dir']['value'] = ROOT + '/runs/native_a'
    registration = {'identity': 'cl829-scope-recovery-118', 'dataset': 'nuplan', 'seed': 20261006,
                    'purpose': 'smoke', 'attempt_ids': ['cl829-scope-recovery-a'], 'approved_restart_bases': []}
    registration_raw = encoded(registration)
    config['mtr'].update(registered_identity='cl829-scope-recovery-118',
                         registration={'path': ROOT + '/registration.json', 'sha256': sha(registration_raw)},
                         mount_status_path=ROOT + '/control/mount_status.json')
    config['mtr']['replica']['path'] = REPLICA
    if normalized(base) != normalized(config) or config['mtr']['reference_backward'] is not False:
        raise ValueError('The proposed isolation repair changed scientific fields')
    bound = {'/home/thsxw/mtr_formal_118/smoke_v1/entry/' + name: value
             for name, value in config['fields']['entry_code_sha256']['value'].items()}
    code_raw = {name: (HERE / name).read_bytes() for name in CODE}
    policy = {'schema': 'cl829-write-scope-v1', 'write_roots': [ROOT, REPLICA], 'environment': environment(),
              'minimum_landlock_abi': 3, 'entry_flags': ['-I', '-S', '-B'], 'interpreter': PYTHON,
              'launcher': '/home/thsxw/mtr_formal_118/smoke_v1/entry/entry_launcher.py',
              'child_probe': ROOT + '/code/recovery_scope_child_probe.py',
              'denied_probe': '/home/thsxw/mtr_formal_118/scope_recovery_denied_probe_v1',
              'forbidden_prefix': '/home/thsxw/.nv',
              'source_sha256': dict(bound, **{ROOT + '/code/' + name: sha(data) for name, data in code_raw.items()}),
              'character_devices': ['/dev/null', '/dev/zero', '/dev/random', '/dev/urandom', '/dev/nvidiactl',
                                    '/dev/nvidia1', '/dev/nvidia-uvm', '/dev/nvidia-uvm-tools']}
    files = dict(code_raw, **{'config.json': encoded(config), 'registration.json': registration_raw,
                             'policy.json': encoded(policy)})
    packet = {'schema': 'cl829-scope-packet-v1', 'write_roots': [ROOT, REPLICA], 'max_seconds': 400,
              'gpu_uuid': base['fields']['required_process_env']['value']['CUDA_VISIBLE_DEVICES'],
              'denied_probe': policy['denied_probe'],
              'science_environment': dict(base['fields']['required_process_env']['value'],
                                          OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1'),
              'preexisting_sha256': dict(bound, **{'/home/thsxw/mtr_formal_118/smoke_v1/configs/segment_a_supp05.json': BASE_SHA}),
              'files': {name: {'sha256': sha(data), 'base64': base64.b64encode(data).decode()}
                        for name, data in files.items()}}
    destination = HERE / 'prepared_recovery_v1'
    destination.mkdir()
    for name, data in dict(files, **{'packet.json': encoded(packet)}).items():
        with (destination / name).open('xb') as handle:
            handle.write(data)
    with (destination / 'config.diff').open('x', encoding='utf-8') as handle:
        handle.write(''.join(difflib.unified_diff(raw.decode().splitlines(True), encoded(config).decode().splitlines(True),
                                               fromfile='bound_native_smoke', tofile='isolated_candidate')))
    manifest = {path.name: sha(path.read_bytes()) for path in sorted(destination.iterdir()) if path.is_file()}
    with (destination / 'manifest.json').open('xb') as handle:
        handle.write(encoded(manifest))
    print('RECOVERY_PREPARED', json.dumps({'files': manifest, 'science_equal_after_bookkeeping_projection': True,
          'science_projection_sha256': sha(encoded(normalized(config))), 'base_config_sha256': BASE_SHA,
          'server_execution': False, 'path': str(destination)}, sort_keys=True))


if __name__ == '__main__':
    main()
