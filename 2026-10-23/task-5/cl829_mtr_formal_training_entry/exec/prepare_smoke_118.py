"""Prepare the fixed CL829 smoke segment on the authorized 118 sample."""

import base64
import hashlib
import json
import os
import pickle
import re
import shutil
import subprocess
import sys
import sysconfig
from pathlib import Path

import h5py


LOCAL = Path('/home/thsxw/mtr_formal_118')
SHARE = Path('/home/thsxw/labdrive_home')
SAMPLE = SHARE / 'cl820_sample1024'
CL823 = Path('/home/thsxw/cl820/cl823')
SOURCE = CL823 / 'src'
PYTHON = CL823 / 'venv/bin/python'
SMOKE = LOCAL / 'smoke_v1'
MOUNT = {'path': str(SHARE), 'fstype': 'fuse.sshfs', 'source': 'thsxw@140.112.28.100:/home'}
SEED = 20261006
GIB = 1 << 30


def sha(path):
    hash_object = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            hash_object.update(block)
    return hash_object.hexdigest()


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write('\n')
    return {'path': str(path), 'sha256': sha(path)}


def manifest(path, rows):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n')
    return {'path': str(path), 'sha256': sha(path)}


def fixed_card():
    result = subprocess.check_output(['nvidia-smi', '--query-gpu=index,uuid,name,pci.bus_id',
                                     '--format=csv,noheader'], text=True)
    cards = [tuple(part.strip() for part in row.split(',')) for row in result.splitlines()]
    if len(cards) != 2 or any(name != 'NVIDIA GeForce RTX 4090' for _, _, name, _ in cards):
        raise ValueError('118 GPU inventory differs')
    apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid', '--format=csv,noheader'], text=True)
    busy = set(apps.split())
    available = [card for card in cards if card[1] not in busy]
    if not available:
        raise ValueError('Both of the 118 GPUs have compute processes')
    return available[-1]


def identity(field):
    value = field[()]
    if getattr(value, 'shape', None) in ((), (1,)):
        value = value.item()
    return value.decode() if isinstance(value, bytes) else str(value)


def install(packet):
    if os.uname().nodename != 'newslab-118-server' or os.getuid() != 1000090:
        raise ValueError('CL829 smoke must run on the authorized 118 account')
    if Path(sys.executable) != PYTHON:
        raise ValueError('Smoke interpreter differs from the CL823 binding')
    mount = Path('/proc/self/mountinfo').read_text()
    if not any(f' {SHARE} ' in row and f" - {MOUNT['fstype']} {MOUNT['source']} " in row for row in mount.splitlines()):
        raise OSError('lab drive mount unavailable')
    card = fixed_card()
    outshare = SHARE / 'mtr_formal'
    if SMOKE.exists() or (outshare / 'smoke_v1_a').exists() or (outshare / 'smoke_v1_b').exists():
        raise ValueError('The fresh smoke output scope already exists')
    for rel, expected in packet['files'].items():
        path = SAMPLE / rel
        if rel not in ('0.h5', 'file_list.pkl') or path.resolve(strict=True) != path or sha(path) != expected:
            raise ValueError('CL820 smoke sample differs from the CL823 certified input')

    h5 = SAMPLE / '0.h5'
    listing = SAMPLE / 'file_list.pkl'
    rows = []
    with listing.open('rb') as stream:
        keys = list(pickle.load(stream))
    if len(keys) != 1024:
        raise ValueError('Expected exactly 1024 fixture rows')
    with h5py.File(h5, 'r') as data:
        if set(data.keys()) != set(keys):
            raise ValueError('Fixture keys and manifest differ')
        for key in keys:
            row = {'root_id': 'cl820_sample1024', 'h5_name': '0.h5', 'artifact_sha256': packet['files']['0.h5'],
                   'record_key': key}
            row.update({field: identity(data[key][field]) for field in ('scenario_id', 'center_objects_id')})
            rows.append(row)

    LOCAL.mkdir(exist_ok=True)
    SMOKE.mkdir()
    for name in ('entry', 'cache', 'tmp', 'configs', 'runs', 'control', 'input'):
        (SMOKE / name).mkdir()
    outshare.mkdir(exist_ok=True)
    for name in ('smoke_v1_a', 'smoke_v1_b'):
        (outshare / name).mkdir()
    entry_hashes = {}
    for name, info in packet['bundle'].items():
        if not re.fullmatch(r'[a-z0-9_]+\.py', name):
            raise ValueError('Unexpected deployed module name')
        path = SMOKE / 'entry' / name
        raw = base64.b64decode(info['base64'], validate=True)
        if hashlib.sha256(raw).hexdigest() != info['sha256']:
            raise ValueError('Transferred entry bytes differ')
        with path.open('xb') as handle:
            handle.write(raw)
        entry_hashes[name] = sha(path)

    order = manifest(SMOKE / 'input/ordered.jsonl', rows)
    projected = ({key: value for key, value in row.items() if key not in ('scenario_id', 'center_objects_id')} for row in rows)
    member = manifest(SMOKE / 'input/membership.jsonl', projected)
    acceptance = write(SMOKE / 'input/subset_basis.json', {'scope': 'CL823 certified CL820 training subset', 'files': packet['files']})
    root = {'root_id': 'cl820_sample1024', 'artifact_sha256': packet['files']['0.h5'], 'h5_dir': str(SAMPLE),
            'train_data_path': str(SAMPLE), 'h_count': len(rows), 'max_data_num': None, 'starting_frame': 0}
    rooted = write(SMOKE / 'input/root_record.json', {'roots': [{**root, 'h5_name': '0.h5',
                   'file_list_sha256': packet['files']['file_list.pkl'],
                   'acceptance': {'state': 'ACCEPTED', 'basis': acceptance}}]})
    indices = write(SMOKE / 'input/indices.json', list(range(512)))
    registration = write(SMOKE / 'control/registration.json', {'identity': 'cl829-smoke-118', 'dataset': 'nuplan',
                         'seed': SEED, 'purpose': 'smoke', 'attempt_ids': ['cl829-smoke-118-a', 'cl829-smoke-118-b'],
                         'approved_restart_bases': ['planned_smoke_boundary']})
    purelib = Path(sysconfig.get_paths()['purelib'])
    extra_purelib = Path('/home/thsxw/cl820/venv/lib/python3.10/site-packages')
    source_files = [path for path in (SOURCE / 'unitraj').rglob('*') if path.is_file()
                    and path.suffix in ('.py', '.cu', '.cpp', '.h', '.so')
                    and 'build' not in path.relative_to(SOURCE).parts]
    source_hashes = {path.relative_to(SOURCE).as_posix(): sha(path) for path in source_files}
    anchor = SOURCE / 'unitraj/models/mtr/cluster_64_center_dict_6s.pkl'
    base = SOURCE / 'unitraj/configs/config.yaml'
    method = SOURCE / 'unitraj/configs/method/MTR.yaml'
    for path in (anchor, base, method):
        source_hashes[path.relative_to(SOURCE).as_posix()] = sha(path)
    imported = {}
    for rel in ('torch/optim/adamw.py', 'torch/optim/lr_scheduler.py', 'torch/serialization.py',
                'pytorch_lightning/trainer/trainer.py', 'numpy/__init__.py', 'h5py/__init__.py'):
        path = next(path for path in (purelib / rel, extra_purelib / rel) if path.is_file())
        imported[rel] = sha(path)
    quota, floor = 8 * GIB, 0
    if shutil.disk_usage(SMOKE).free < quota + floor:
        raise ValueError('118 local space is below the bounded smoke reservation and floor')
    required_env = {'CUBLAS_WORKSPACE_CONFIG': ':4096:8', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID',
                    'CUDA_VISIBLE_DEVICES': card[1], 'PYTHONHASHSEED': str(SEED),
                    'PYTORCH_CUDA_ALLOC_CONF': 'expandable_segments:True'}
    attempt = 'cl829-smoke-118-a'
    f = {'run_phase': 'server_test', 'stage_name': 'mtr_training', 'stage_test_cap_bytes': 16 * GIB,
         'train_batch_size': 64, 'accumulate_grad_batches': 4, 'approved_environment_exceptions': [],
         'run_identity': attempt, 'ledger_endpoint': None, 'test_application': None, 'interpreter_path': str(PYTHON),
         'site_pth_bindings': {'purelib': str(purelib), 'files': {p.name: sha(p) for p in purelib.glob('*.pth')}},
         'entry_code_sha256': entry_hashes, 'bound_import_sha256': imported, 'approved_verification_rule_version': '__PENDING_DECISION__',
         'parent_roots': '__PENDING_DECISION__', 'verification_roots': '__PENDING_DECISION__',
         'budget_verification_reserve_bytes': 16 << 20, 'budget_failure_retention_reserve_bytes': 64 << 20,
         'budget_recovery_copy_reserve_bytes': 256 << 20, 'budget_log_reserve_bytes': 256 << 20,
         'budget_save_hard_limit_bytes': 2 * GIB, 'budget_reservation_bytes': quota,
         'formal_stage_cap_bytes': '__PENDING_DECISION__', 'formal_run_application': '__PENDING_DECISION__',
         'controlled_stop': '__PENDING_DECISION__', 'max_epochs': 40, 'remove_outliers': False,
         'num_sanity_val_steps': 0, 'checkpoint_monitor': None, 'seed_policy': {'first': SEED,
             'required_followups': [20261007, 20261008]}, 'seed': SEED, 'first_seed_lineage_sha256': None,
         'exp_name': 'cl829-smoke', 'output_dir': str(SMOKE / 'runs' / attempt), 'write_domain': str(SMOKE),
         'debug': False, 'accelerator': 'gpu', 'devices': [0], 'strategy': 'auto', 'train_shuffle': False,
         'drop_last': False, 'use_cache': True, 'cache_path': str(SAMPLE), 'train_roots': [root],
         'frozen_h_manifest': member, 'frozen_root_record': rooted, 'load_num_workers': 0,
         'logger': 'none', 'profiler': 'none', 'precision': '32-true', 'float32_matmul_precision': 'medium',
         'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': None,
         'lr_scale_with_batch': False, 'learning_rate': 0.0001, 'required_process_env': required_env,
         'upstream_config_yaml': {'path': str(base), 'sha256': sha(base)},
         'method_yaml': {'path': str(method), 'sha256': sha(method)}, 'unitraj_root': str(SOURCE),
         'bound_source_sha256': source_hashes, 'preregistered_recovery_reasons': '__PENDING_DECISION__',
         'segment': {'max_epochs': 1, 'sample_indices_file': indices, 'compare_checkpoint_epochs': [1]},
         'coverage_declared': {'purpose': 'two complete accumulation groups on the certified smoke subset'},
         'data_order_seed': SEED, 'h5_path_map': None, 'local_budget': {'quota_bytes': quota, 'free_floor_bytes': floor},
         'gpu_bus_id': None, 'deterministic': True, 'benchmark': False, 'pin_memory': False}
    mtr = {'purpose': 'smoke', 'dataset': 'nuplan', 'registered_identity': 'cl829-smoke-118',
           'registration': registration, 'restart': None, 'anchors': {'path': str(anchor), 'sha256': sha(anchor)},
           'order': order, 'mount': MOUNT, 'mount_status_path': str(SMOKE / 'control/mount_lost_a.json'),
           'replica': {'path': str(outshare / 'smoke_v1_a'), 'mount': MOUNT}, 'reference_backward': False,
           'extra_purelib': [str(extra_purelib)]}
    config = {'schema': 'cl94-run-config-v2', 'status': 'CL829_SMOKE_ONLY',
              'fields': {key: {'value': value} for key, value in f.items()}, 'mtr': mtr}
    fact = write(SMOKE / 'configs/segment_a.json', config)
    out = {'kind': 'CL829_SMOKE_PREPARED', 'config': fact, 'card': card, 'plan_sha256': packet['plan_sha256'],
           'checkpoint_images': {name: digest for name, digest in source_hashes.items() if name.endswith('.so')},
           'strace_path': shutil.which('strace'), 'rows': len(rows)}
    write(SMOKE / 'prepare_receipt.json', out)
    print(json.dumps(out, sort_keys=True), flush=True)
