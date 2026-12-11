"""CL471: write one run config (schema cl94-run-config-v2) for the Wayformer entry on 142; every SHA is computed here.
usage: python make_config.py KIND OUT.json key=value ...
KIND: imports | gate | formal.  Keys: tag, seed, run_identity, device (uuid), bus, pin (0/1), frozen_tag, out_root,
      controlled_stop (formal), application (formal: path), indices (gate: path), exceptions (json file of approved env exceptions or '-').
"""
import hashlib, json, os, sys

kind, out = sys.argv[1], sys.argv[2]
kv = dict(a.split('=', 1) for a in sys.argv[3:])
PENDING = '__PENDING_DECISION__'
ENTRY = kv.get('entry_dir', '/home/thsxw/wf_train/entry')  # CL471 supp03: entry_v2 for the DDP test
FROZEN = '/tmp3/thsxw_wf/formal_v3_2/frozen'
U = '/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'
VENV = '/home/thsxw/cl464/venv310'
PURELIB = VENV + '/lib/python3.10/site-packages'
SRC = '/home/thsxw/cl464/src'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


ENTRY_FILES = ['entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py']
BOUND_IMPORTS = ['lightning_fabric/connector.py', 'lightning_fabric/plugins/io/torch_io.py', 'lightning_fabric/plugins/precision/precision.py',
                 'lightning_fabric/utilities/data.py', 'lightning_fabric/utilities/seed.py', 'pytorch_lightning/callbacks/model_checkpoint.py',
                 'pytorch_lightning/plugins/precision/precision.py', 'pytorch_lightning/strategies/single_device.py', 'pytorch_lightning/strategies/strategy.py',
                 'pytorch_lightning/trainer/connectors/accelerator_connector.py', 'pytorch_lightning/trainer/connectors/callback_connector.py',
                 'pytorch_lightning/trainer/connectors/checkpoint_connector.py', 'pytorch_lightning/utilities/data.py', 'torch/optim/adam.py',
                 'torch/optim/adamw.py', 'torch/optim/lr_scheduler.py', 'torch/serialization.py', 'torch/utils/data/distributed.py', 'torch/utils/data/sampler.py']
BOUND_SOURCES = ['unitraj/configs/config.yaml', 'unitraj/configs/method/wayformer.yaml', 'unitraj/datasets/__init__.py', 'unitraj/datasets/wayformer_dataset.py',
                 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py', 'unitraj/models/__init__.py',
                 'unitraj/models/wayformer/__init__.py', 'unitraj/models/wayformer/wayformer.py', 'unitraj/models/wayformer/wayformer_utils.py',
                 'unitraj/models/base_model/__init__.py', 'unitraj/models/base_model/base_model.py', 'unitraj/train.py', 'unitraj/utils/__init__.py',
                 'unitraj/utils/utils.py', 'unitraj/utils/visualization.py']
PTH = ['__editable__.metadrive_simulator-0.4.3.pth', '__editable__.scenarionet-0.0.1.pth', '_cuda_bindings_redirector.pth', 'distutils-precedence.pth']
F7 = ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误']
GIB, MIB = 1 << 30, 1 << 20

seed = int(kv.get('seed', 1))
exceptions = []
if kv.get('exceptions', '-') != '-':
    exceptions = json.load(open(kv['exceptions'], encoding='utf-8'))
f = {
    'run_phase': 'formal' if kind == 'formal' else 'server_test',
    'stage_name': 'wayformer_training', 'stage_test_cap_bytes': 17179869184, 'accumulate_grad_batches': 1,
    'approved_environment_exceptions': exceptions,
    'run_identity': kv.get('run_identity', PENDING), 'ledger_endpoint': None, 'test_application': None,
    'interpreter_path': VENV + '/bin/python',
    'site_pth_bindings': {'purelib': PURELIB, 'files': {n: sha(os.path.join(PURELIB, n)) for n in PTH}},
    'entry_code_sha256': {n: sha(os.path.join(ENTRY, n)) for n in ENTRY_FILES},
    'bound_import_sha256': {r: sha(os.path.join(PURELIB, r)) for r in BOUND_IMPORTS},
    'approved_verification_rule_version': PENDING, 'parent_roots': PENDING, 'verification_roots': PENDING,
    'budget_verification_reserve_bytes': 16 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_recovery_copy_reserve_bytes': 256 * MIB,
    'budget_log_reserve_bytes': 2 * GIB, 'budget_save_hard_limit_bytes': 256 * MIB, 'budget_reservation_bytes': 40 * GIB,
    'formal_stage_cap_bytes': PENDING, 'formal_run_application': PENDING, 'controlled_stop': PENDING,
    'max_epochs': 150, 'remove_outliers': False, 'num_sanity_val_steps': 0, 'checkpoint_monitor': None,
    'seed_policy': {'first': 20261006, 'required_followups': [20261007, 20261008]},
    'seed': seed, 'first_seed_lineage_sha256': PENDING,
    'exp_name': 'cl471-%s' % kv.get('run_identity', 'imports'),
    'output_dir': os.path.join(kv.get('out_root', '/tmp3/thsxw_wf/train'), kv.get('run_identity', 'none')),
    'write_domain': kv.get('out_root', '/tmp3/thsxw_wf/train'),
    'debug': False, 'accelerator': 'cpu' if kind == 'imports' else 'gpu', 'devices': [0], 'strategy': 'auto',
    'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': '/tmp3/thsxw_wf/repack',
    'train_roots': PENDING, 'frozen_h_manifest': PENDING, 'frozen_root_record': PENDING,
    'load_num_workers': 8, 'logger': 'none', 'profiler': 'none', 'precision': '32-true', 'float32_matmul_precision': 'medium',
    'multistep_lr_adapter': 'none', 'gpu_allocator_limit_mib': None, 'lr_scale_with_batch': False, 'learning_rate': 0.0001, 'train_batch_size': 128,
    'required_process_env': {'CUBLAS_WORKSPACE_CONFIG': ':4096:8', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUDA_VISIBLE_DEVICES': kv.get('device', 'none'),
                             'PYTHONHASHSEED': str(seed), 'PYTHONPATH': '%s/MetaDrive:%s/ScenarioNet' % (SRC, SRC)},
    'upstream_config_yaml': {'path': U + '/unitraj/configs/config.yaml', 'sha256': sha(U + '/unitraj/configs/config.yaml')},
    'method_yaml': {'path': U + '/unitraj/configs/method/wayformer.yaml', 'sha256': sha(U + '/unitraj/configs/method/wayformer.yaml')},
    'unitraj_root': U, 'bound_source_sha256': {r: sha(os.path.join(U, r)) for r in BOUND_SOURCES},
    'preregistered_recovery_reasons': PENDING, 'segment': PENDING, 'coverage_declared': PENDING,
    'data_order_seed': seed,
    'h5_path_map': {'from_prefix': '/mnt/disk1/thsxw/cl447_wayformer_h5/h5', 'to_prefix': '/tmp3/thsxw_wf/repack/lzf'},
    'local_budget': {'quota_bytes': 40 * GIB, 'free_floor_bytes': 150000000000},
    'gpu_bus_id': kv.get('bus') or None,
    'deterministic': False, 'benchmark': True, 'pin_memory': kv.get('pin', '0') == '1',
}
if kv.get('num_nodes'):  # CL471 supp03 (entry_v2 only)
    f['num_nodes'] = int(kv['num_nodes'])
if kind == 'imports':
    f['required_process_env']['CUDA_VISIBLE_DEVICES'] = ''
    f['gpu_bus_id'] = None
if kv.get('frozen_tag'):
    t = kv['frozen_tag']
    f['train_roots'] = json.load(open(os.path.join(FROZEN, 'train_roots_%s.json' % t), encoding='utf-8'))
    m = os.path.join(FROZEN, 'frozen_h_manifest_%s.jsonl' % t)
    r = os.path.join(FROZEN, 'frozen_roots_%s.json' % t)
    f['frozen_h_manifest'] = {'path': m, 'sha256': sha(m)}
    f['frozen_root_record'] = {'path': r, 'sha256': sha(r)}
if kind == 'gate':
    f['segment'] = {'max_epochs': 3, 'max_steps': 300, 'final_checkpoint_name': 'pilot_last.ckpt', 'compare_checkpoint_epochs': [1, 2],
                    'sample_indices_file': {'path': kv['indices'], 'sha256': sha(kv['indices'])}}
    f['coverage_declared'] = {'purpose': 'CL471 gate: entry vs CL465 F1 pilot at step 300'}
if kind == 'formal':
    f['preregistered_recovery_reasons'] = F7
    f['test_application'] = PENDING  # the formal run application takes its place (entry_config.resolve)
    f['first_seed_lineage_sha256'] = None
    f['formal_stage_cap_bytes'] = 3 * 40 * GIB
    f['controlled_stop'] = {'control_path': kv['controlled_stop']}
    f['formal_run_application'] = {'path': kv['application'], 'sha256': sha(kv['application'])}
doc = {'schema': 'cl94-run-config-v2', 'status': 'CL471_%s' % kind.upper(),
       'notice': 'CL471 Wayformer run config on 142, generated by make_config.py; settings per RULINGS_2026-11-21_2026.',
       'fields': {k: {'value': v} for k, v in f.items()}}
with open(out, 'w', encoding='utf-8', newline='\n') as h:
    json.dump(doc, h, ensure_ascii=False, indent=1, sort_keys=True)
print(out, sha(out))
