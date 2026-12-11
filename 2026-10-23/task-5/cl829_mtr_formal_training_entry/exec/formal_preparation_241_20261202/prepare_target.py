"""Install real formal inputs and exercise the existing pre-runtime parsers on 241."""

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path('/home/thsxw/mtr_formal_241')
ENTRY = ROOT / 'womd_accept_20261202_01/archive_entry_r2'
sys.path.insert(0, str(ENTRY))
import entry_config
import entry_ledger
import mtr_runtime


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def write(path, raw):
    assert path.is_relative_to(ROOT)
    path.parent.mkdir(parents=True, exist_ok=True)
    assert path.parent.resolve(strict=True) == path.parent
    with path.open('xb') as stream:
        stream.write(raw)
    return {'path': str(path), 'sha256': sha(path)}


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def main():
    packet = json.loads((HERE / 'packet.json').read_bytes())
    application = HERE / 'candidates/FORMAL_RUN_APPLICATION.json'
    original_app = write(ROOT / 'control/womd_formal_application.json', application.read_bytes())
    output = HERE / 'final'
    output.mkdir()
    (ROOT / 'runs').mkdir(exist_ok=True)
    failures, results, differences, files = [], [], [], []
    checked_bindings = {}

    def check(binding):
        key = binding['path'], binding['sha256']
        if key not in checked_bindings:
            path = mtr_runtime.bound(binding)
            checked_bindings[key] = {'path': str(path), 'sha256': key[1], 'bytes': path.stat().st_size}
        return Path(key[0])

    fixed_app = None
    for seed in (20261006, 20261007, 20261008):
        name = f'MTR_WOMD_S{seed}_CANDIDATE.json'
        candidate_path = HERE / 'candidates' / name
        assert sha(candidate_path) == packet['candidate_sha256'][name]
        doc = json.loads(candidate_path.read_bytes())
        v = doc['fields']
        options = doc['mtr']
        control = Path(options['registration']['path']).parent
        control.mkdir(parents=True, exist_ok=True)
        for key in ('request_dir', 'ack_dir'):
            path = Path(options['replica'][key])
            assert path.is_relative_to(control)
            path.mkdir(exist_ok=True)
        registration = HERE / 'candidates' / f'REGISTRATION_S{seed}.json'
        assert sha(registration) == options['registration']['sha256']
        files.append(write(Path(options['registration']['path']), registration.read_bytes()))
        ready = HERE / 'receiver_ready' / f'RECEIVER_READY_S{seed}.json'
        ready_binding = write(Path(options['replica']['receiver_ready']['path']), ready.read_bytes())
        options['replica']['receiver_ready'] = ready_binding
        assert v['formal_run_application']['value'] == original_app

        def resolve():
            core = {key: value for key, value in doc.items() if key != 'mtr'}
            values = entry_config.resolve(core, 'train')
            entry_config.check_flow(values, 'train', 'train')
            values['mtr'] = mtr_runtime.check_options(values, options, 'train', {})
            return values

        if fixed_app is not None:
            v['formal_run_application']['value'] = fixed_app
        values = resolve()
        try:
            entry_ledger.load_formal_application(values)
        except Exception as exc:
            # The real application loader exposes the legacy stage label, before runtime initialization.
            failure = {'seed': seed, 'check': 'load_formal_application', 'error_type': type(exc).__name__,
                       'error': str(exc), 'candidate_application': original_app,
                       'entry_stage_name': entry_ledger.STAGE_NAME}
            failures.append(failure)
            print('CL829_FORMAL_PREPARATION_FIRST_FAILURE', json.dumps(failure, sort_keys=True), flush=True)
            app = json.loads(application.read_bytes())
            assert app['stage_name'] == 'mtr_training'
            assert all(row['budget_reservation_bytes'] == 64 * (1 << 30) for row in app['runs'])
            assert app['formal_stage_cap_bytes'] == 192 * (1 << 30)
            app['stage_name'] = entry_ledger.STAGE_NAME
            fixed_app = write(ROOT / 'control/womd_formal_application_r2.json', encode(app))
            v['formal_run_application']['value'] = fixed_app
            values = resolve()
            entry_ledger.load_formal_application(values)
        if fixed_app is not None:
            v['formal_run_application']['value'] = fixed_app
            values = resolve()
            entry_ledger.load_formal_application(values)

        for relative, digest in values['entry_code_sha256'].items():
            check({'path': str(ENTRY / relative), 'sha256': digest})
        for relative, digest in values['bound_source_sha256'].items():
            check({'path': str(Path(values['unitraj_root']) / relative), 'sha256': digest})
        for key in ('frozen_h_manifest', 'frozen_root_record', 'upstream_config_yaml', 'method_yaml'):
            check(values[key])
        for key in ('anchors', 'order', 'registration'):
            check(options[key])
        check(values['formal_run_application'])
        check(ready_binding)
        purelib = Path(values['site_pth_bindings']['purelib'])
        for relative, digest in values['site_pth_bindings']['files'].items():
            check({'path': str(purelib / relative), 'sha256': digest})
        for relative, digest in values['bound_import_sha256'].items():
            locations = [Path(path) / relative for path in [str(purelib), *options['extra_purelib']]]
            location = next(path for path in locations if path.is_file())
            check({'path': str(location), 'sha256': digest})
        frozen = json.loads(Path(values['frozen_root_record']['path']).read_bytes())
        for item in frozen['roots']:
            check(item['acceptance']['basis'])
        for row in values['train_roots']:
            path = Path(row['h5_dir'])
            assert path.resolve(strict=True) == path and path.is_relative_to(Path('/home/thsxw/cl722_supp06_20261129/products'))
            assert (path / '0.h5').is_file()
        run_root = Path(values['output_dir'])
        assert not run_root.exists() and run_root.resolve() == run_root
        interpreter = Path(values['interpreter_path'])
        assert interpreter.is_file()
        free = shutil.disk_usage(ROOT).free
        assert free >= values['formal_stage_cap_bytes']
        final_name = f'MTR_WOMD_S{seed}_FINAL.json'
        final = write(output / final_name, encode(doc))
        files.append(final)
        changes = {'mtr.replica.receiver_ready.sha256': {'before': '__PENDING_DECISION__', 'after': ready_binding['sha256']}}
        if fixed_app:
            changes['fields.formal_run_application.value'] = {'before': original_app, 'after': fixed_app}
        differences.append({'seed': seed, 'changes': changes})
        record = {'seed': seed, 'config': final, 'resolve': 'PASS', 'check_flow': 'PASS',
                  'mtr_check_options': 'PASS', 'formal_application_loader': 'PASS',
                  'output_root_absent': True, 'available_bytes': free,
                  'per_seed_quota_bytes': values['local_budget']['quota_bytes'],
                  'shared_formal_cap_bytes': values['formal_stage_cap_bytes'],
                  'train_roots': len(values['train_roots']), 'training_members': sum(row['h_count'] for row in values['train_roots']),
                  'interpreter': str(interpreter), 'interpreter_realpath': str(interpreter.resolve()),
                  'gpu_uuid': values['required_process_env']['CUDA_VISIBLE_DEVICES'], 'gpu_bus_id': values['gpu_bus_id']}
        results.append(record)
        print('CL829_FORMAL_TARGET_PARSE', json.dumps(record, sort_keys=True), flush=True)
    assert not any(name in sys.modules for name in ('torch', 'numpy', 'pytorch_lightning', 'h5py'))
    gpu = subprocess.check_output(['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,memory.total,memory.used,memory.free',
                                  '--format=csv,noheader,nounits'], text=True)
    card, = [line.split(', ') for line in gpu.splitlines()
             if 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' in line]
    assert card[0] == '0' and card[2].lower() == '00000000:02:00.0'
    result = {'status': 'TARGET_PRE_RUNTIME_PARSE_PASSED', 'results': results, 'first_failures': failures,
              'changes': differences, 'files': files, 'final_application': fixed_app or original_app,
              'entry_path': str(ENTRY), 'checked_bindings': list(checked_bindings.values()),
              'heavy_runtime_modules_loaded': [], 'training_started': False, 'gpu_snapshot': gpu,
              'observed_utc': datetime.now(timezone.utc).isoformat()}
    write(output / 'TARGET_PARSE_RESULTS.json', encode(result))
    print('CL829_FORMAL_PREPARATION_COMPLETE', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
