"""Fill six scientific/runtime draft configurations while retaining every unresolved launch gate."""

import copy
import hashlib
import json
import socket
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'entry_r3'))
import entry_config
import mtr_runtime


PENDING = entry_config.PENDING


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    inventory_path = HERE / 'entry_r3/entry_derivation.json'
    if sha(inventory_path) != '0f5ee5a0c23b65df97a1de5ddd4da67a2c06e2632bf5dd4ae3078c4a802f33d4':
        raise ValueError('The derived entry inventory differs')
    inventory = json.loads(inventory_path.read_bytes())
    entry_hashes = {row['file']: row['entry_sha256'] for row in inventory}
    for name, digest in entry_hashes.items():
        if sha(HERE / 'entry_r3' / name) != digest:
            raise ValueError('A derived entry module changed')
    output = HERE / 'formal_drafts_v2'
    output.mkdir()
    mount = {'path': '/home/thsxw/labdrive_home', 'fstype': 'fuse.sshfs', 'source': 'thsxw@140.112.28.100:/home'}
    card142 = json.loads((HERE / 'records/formal_card1_142/card.json').read_bytes())
    report = []
    for dataset, host, basis_folder, expected_basis_sha in [
            ('womd', '118', 'formal_basis_118_r2', '1be2f4df9da59a066e5c36f9847228784037d7cbd307e5e4eb37072470e11c91'),
            ('nuplan', '142', 'formal_basis_142', 'ff91a29f574bc07a069dba8a6e85e99f542a7f24fe96a90ed6ae70e0ef49a4b5')]:
        basis_path = HERE / 'records' / basis_folder / 'basis.json'
        if sha(basis_path) != expected_basis_sha:
            raise ValueError('Captured formal-draft basis changed')
        basis = json.loads(basis_path.read_bytes())
        base = json.loads((basis_path.parent / 'base_config.json').read_bytes())
        if sha(basis_path.parent / 'base_config.json') != basis['reference_config']['sha256']:
            raise ValueError('Captured reference config changed')
        reference = {name: field['value'] for name, field in base['fields'].items()}
        source = basis['mtr_source_root']
        source_shas = basis['bound_source_sha256']
        work = '/home/thsxw/mtr_formal_118' if host == '118' else '/tmp3/thsxw_mtr_formal'
        data_root = '/home/thsxw/labdrive_home/mtr_womd_lzf_v1' if host == '118' else '/tmp3/thsxw_cl722_supp06_20261129'
        for seed in (20261006, 20261007, 20261008):
            identity = f'cl829-mtr-{dataset}-s{seed}'
            control = work + '/control/' + identity
            values = {name: field['value'] for name, field in entry_config.template()['fields'].items()}
            values.update(mtr_runtime.FIXED)
            for name in ('interpreter_path', 'site_pth_bindings', 'bound_import_sha256', 'approved_environment_exceptions'):
                values[name] = copy.deepcopy(reference[name])
            environment = copy.deepcopy(reference['required_process_env'])
            environment.update(PYTHONHASHSEED=str(seed), CUBLAS_WORKSPACE_CONFIG=':4096:8', CUDA_DEVICE_ORDER='PCI_BUS_ID')
            if host == '142':
                environment['CUDA_VISIBLE_DEVICES'] = card142['uuid']
            values.update(run_phase='formal', deterministic=True, seed=seed, data_order_seed=seed,
                run_identity=identity + '-a0001', output_dir=work + '/runs/' + identity + '-a0001', write_domain=work,
                seed_policy={'first': 20261006, 'required_followups': [20261007, 20261008]},
                first_seed_lineage_sha256=None if seed == 20261006 else PENDING,
                preregistered_recovery_reasons=entry_config.F7_RECOVERY_REASONS,
                exp_name='mtr-' + dataset, debug=False, accelerator='gpu', devices=[0], strategy='auto',
                use_cache=True, cache_path=data_root, h5_path_map=None, gpu_allocator_limit_mib=None,
                gpu_bus_id=card142['pci_bus_id'] if host == '142' else reference['gpu_bus_id'],
                load_num_workers=8, pin_memory=False, logger='none', profiler='none',
                entry_code_sha256=entry_hashes, bound_source_sha256=source_shas, unitraj_root=source,
                required_process_env=environment, multistep_lr_adapter='drop_verbose_keyword_v1',
                upstream_config_yaml={'path': source + '/unitraj/configs/config.yaml', 'sha256': source_shas['unitraj/configs/config.yaml']},
                method_yaml={'path': source + '/unitraj/configs/method/MTR.yaml', 'sha256': source_shas['unitraj/configs/method/MTR.yaml']},
                controlled_stop={'control_path': control + '/controlled_stop.json'},
                test_application=PENDING, formal_run_application=PENDING, formal_stage_cap_bytes=PENDING,
                ledger_endpoint=None, local_budget=PENDING)
            if host == '118':
                replica = {'mode': 'mounted', 'path': '/home/thsxw/labdrive_home/mtr_formal/womd/' + str(seed), 'mount': mount}
            else:
                replica = {'mode': 'attached_pc_archive', 'source_transport': '142', 'archive_host': socket.gethostname(),
                           'archive_root': str(HERE / 'checkpoint_archive/nuplan' / str(seed)),
                           'request_dir': control + '/requests', 'ack_dir': control + '/acks',
                           'receiver_ready': {'path': control + '/receiver_ready.json', 'sha256': PENDING},
                           'receiver_code_sha256': sha(HERE / 'pc_archive_one.py'), 'timeout_seconds': 1200, 'poll_seconds': 5}
            options = {'purpose': 'formal', 'dataset': dataset, 'registered_identity': identity,
                       'registration': {'path': control + '/registration.json', 'sha256': PENDING}, 'restart': None,
                       'anchors': {'path': work + '/artifacts/' + dataset + '_intention_points.pkl', 'sha256': PENDING},
                       'order': {'path': work + '/frozen/' + dataset + '/order_' + str(seed) + '.jsonl', 'sha256': PENDING},
                       'mount': mount if host == '118' else None, 'mount_status_path': control + '/mount_lost_a0001.json',
                       'replica': replica, 'reference_backward': False,
                       'extra_purelib': base['mtr']['extra_purelib'] if host == '118' else [],
                       'fixed_method_parameters': mtr_runtime.SCHEDULE, 'fixed_read_settings': mtr_runtime.READ_SETTINGS}
            document = {'schema': entry_config.SCHEMA, 'status': 'CL829_FORMAL_DRAFT_HOLD_NOT_LAUNCHABLE',
                        'notice': 'Draft only. Physical membership, new anchors, dataset/card acceptance, registration, archive readiness and formal application remain open. No launch is authorized.',
                        'fields': {name: {'value': value} for name, value in values.items()}, 'mtr': options}
            name = f'MTR_{dataset.upper()}_S{seed}_DRAFT.json'
            path = output / name
            with path.open('x', encoding='utf-8') as handle:
                json.dump(document, handle, sort_keys=True, ensure_ascii=False, indent=2)
                handle.write('\n')
            report.append({'file': name, 'sha256': sha(path), 'dataset': dataset, 'host': host, 'seed': seed,
                           'basis_sha256': expected_basis_sha, 'registered_identity_draft': identity,
                           'pending_core_fields': sorted(name for name, value in values.items() if value == PENDING)})
    with (output / 'DRAFT_MANIFEST.json').open('x', encoding='utf-8') as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('FORMAL_DRAFTS_CREATED', json.dumps({'count': len(report), 'expected_count': 6,
          'manifest_sha256': sha(output / 'DRAFT_MANIFEST.json'), 'files': report}, sort_keys=True))


if __name__ == '__main__':
    main()
