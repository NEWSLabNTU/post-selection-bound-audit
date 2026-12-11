"""CL123 W4 (copied from CL117 make_payload_rev11.py, 82d8ee68..., and changed for 139): sandbox segment payloads for the rev11 entry on
10.4.42.139, generated from the authoritative job_payload.json of the seed-1 formal run.

  python -B make_payload_139.py --run S1 --seed 20261006 --data-order-seed 20261006 [--purpose entry|diag]
writes payloads/p_<run>_139.json next to this file, exclusively.  --purpose diag marks a payload that only the CL123 diagnostics read
(seed 20261007: the rev11 entry refuses it in server_test, entry_config.check_seed); entry payloads take seed 20261006 only.

Every 243-bound value is handled by the class PORT_DESIGN.md gives it: (a) written natively for the target, (b) the in-memory h5_path map,
(c) a {path, sha256} binding re-expressed for the target with the SHA unchanged, (d) not applicable on the target (the ledger), (e) unchanged.
The generator refuses to run if the sources differ from their bound SHAs or if any field of `common` is not handled below."""
import argparse
import base64
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK5 = os.path.dirname(HERE)
PAYLOAD_JSON = os.path.join(TASK5, 'cl107_formal_v3', 'evidence', 'formal', 'attempt_01', 'PAYLOAD.json')
PAYLOAD_JSON_SHA = 'e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af'
JOB_PAYLOAD_SHA = '384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363'
REV11_SRC = os.path.join(TASK5, 'cl117_port_entry', 'rev11', 'src')  # the CL117 delivery, read only
ENTRY_FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
PENDING = '__PENDING_DECISION__'

OLD = '/mnt/disk1/thsxw/unitraj_av2_v1'  # 243 project root, as the file_list.pkl h5_path values and job_payload.json name it
T139 = '/mnt/wd/thsxw/unitraj_av2_v1'  # 139: the CL118 copy, read only
SBX = '/mnt/wd/thsxw/cl123_sbx'  # 139: the CL123 sandbox, the only place written (no dev/val/validation segment: absolute paths pass)
SEG_ROOT = 'train-s02-batch-0001-autobot-full'  # root 0001 only (W7)
SEG_STEPS, SEG_BATCH = 123, 128
SEEDS = (20261006, 20261007)
QUOTA = 4_294_967_296  # = the seed-1 formal run reservation (job_payload runs[0].reservation), as for seed 1
FLOOR_139 = 150_000_000_000  # = the CL118 floor on the same /mnt/wd (PROMPT_CL123 W4)
GPU_139 = {'order': [0], 'bus_ids': {'0': '00000000:01:00.0'}, 'name': 'NVIDIA GeForce RTX 5090',
           'idle_rule': 'memory.used < 1000 MiB and no compute process on the card', 'source': 'CL123 sandbox_log #3 (nvidia-smi pci.bus_id on 139)'}
PYTHONPATH_139 = T139 + '/repos/MetaDrive:' + T139 + '/repos/ScenarioNet'  # ruling 2: the launcher sets it through required_process_env

# PORT_DESIGN.md classes of every field of job_payload common (the 243-bound ones are named there line by line)
COMMON_CLASS = {
    'accumulate_grad_batches': 'e', 'approved_environment_exceptions': 'c', 'bound_import_sha256': 'e', 'bound_source_sha256': 'e',
    'budget_failure_retention_reserve_bytes': 'e', 'budget_log_reserve_bytes': 'e', 'budget_recovery_copy_reserve_bytes': 'e',
    'budget_save_hard_limit_bytes': 'e', 'budget_verification_reserve_bytes': 'e', 'cache_path': 'a', 'debug': 'e', 'drop_last': 'e',
    'entry_code_sha256': 'a', 'exp_name': 'a', 'first_seed_lineage_sha256': 'e', 'float32_matmul_precision': 'e', 'formal_stage_cap_bytes': 'd',
    'gpu_allocator_limit_mib': 'e', 'interpreter_path': 'a', 'learning_rate': 'e', 'ledger_endpoint': 'd', 'load_num_workers': 'e', 'logger': 'e',
    'lr_scale_with_batch': 'e', 'method_yaml': 'c', 'multistep_lr_adapter': 'e', 'precision': 'e', 'preregistered_recovery_reasons': 'e',
    'profiler': 'e', 'run_phase': 'e', 'seed': 'e', 'site_pth_bindings': 'c', 'strategy': 'e', 'train_shuffle': 'e', 'unitraj_root': 'a',
    'upstream_config_yaml': 'c', 'use_cache': 'e', 'write_domain': 'a'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    with open(path, 'rb') as handle:
        return sha(handle.read())


def load_sources():
    with open(PAYLOAD_JSON, 'rb') as handle:
        data = handle.read()
    if sha(data) != PAYLOAD_JSON_SHA:
        sys.exit('STOP: PAYLOAD.json differs from %s' % PAYLOAD_JSON_SHA)
    start = json.loads(data)
    fields = start['payload_fields']
    job_bytes = base64.b64decode(fields['static']['job_payload.json']['b64'])
    if sha(job_bytes) != JOB_PAYLOAD_SHA:
        sys.exit('STOP: job_payload.json differs from %s' % JOB_PAYLOAD_SHA)
    return start, json.loads(job_bytes.decode('utf-8'))


def reexpress(path, new_prefix):
    """(a)/(c): the same file under the target's copy of the project root."""
    if not (path == OLD or path.startswith(OLD + '/')):
        raise ValueError('not under %s: %s' % (OLD, path))
    return new_prefix + path[len(OLD):]


def reexpress_binding(binding, new_prefix):
    """(c): path re-expressed, SHA unchanged by construction."""
    out = {'path': reexpress(binding['path'], new_prefix), 'sha256': binding['sha256']}
    assert out['sha256'] == binding['sha256']
    return out


def reexpress_exceptions(entries, new_prefix):
    """(c), ruling 2: each approved environment exception keeps kind, module, SHA and version fields; only real_path moves."""
    out = []
    for entry in entries:
        moved = dict(entry, real_path=reexpress(entry['real_path'], new_prefix))
        if {k: v for k, v in moved.items() if k != 'real_path'} != {k: v for k, v in entry.items() if k != 'real_path'}:
            raise ValueError('re-expression changed more than real_path')
        out.append(moved)
    return out


def check_common_classes(common):
    missing = sorted(set(common) - set(COMMON_CLASS))
    extra = sorted(set(COMMON_CLASS) - set(common))
    if missing or extra:
        sys.exit('STOP: common fields without a class %s, classes without a field %s' % (missing, extra))


def entry_code():
    return {name: sha_file(os.path.join(REV11_SRC, name)) for name in ENTRY_FILES}


def rev11_template():
    sys.path.insert(0, REV11_SRC)
    import entry_config
    return entry_config.template()


def b64_static(data, directory):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': sha(data), 'dir': directory}


def seg_payload(start, job, run, seed, data_order_seed, purpose):
    """One 139 sandbox segment run: root 0001 only, 4 workers, batch 128, 123 steps, local budget; seed and data_order_seed per run."""
    common = job['common']
    check_common_classes(common)
    root = [r for r in job['roots'] if r['root_id'] == SEG_ROOT][0]
    if root['h_count'] < SEG_STEPS * SEG_BATCH:
        sys.exit('STOP: root 0001 holds %d samples, fewer than %d' % (root['h_count'], SEG_STEPS * SEG_BATCH))
    if seed not in SEEDS or data_order_seed not in SEEDS:
        sys.exit('STOP: seed and data_order_seed must be one of %s' % (SEEDS,))
    if purpose == 'entry' and seed != 20261006:
        sys.exit('STOP: an entry payload takes seed 20261006 only (rev11 check_seed refuses another seed in server_test)')
    deploy = '%s/code_rev11' % SBX  # one deployment of rev11 (W4), shared by every run; configs/ holds one file per run identity
    frozen = deploy + '/frozen/'
    addendum = base64.b64decode(start['payload_fields']['static']['FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md']['b64'])
    if sha(addendum) != root['basis']['sha256']:
        sys.exit('STOP: the signed addendum in PAYLOAD.json is not the bound basis')
    indices = (json.dumps(list(range(SEG_STEPS * SEG_BATCH)), separators=(',', ':')) + '\n').encode('ascii')
    seg_root = {'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'train_data_path': root['train_data_path'],
                'h5_dir': reexpress(root['h5_dir'], T139), 'h5_dir_243': root['h5_dir'], 'h_count': root['h_count'], 'file_list_sha256': root['file_list_sha256'],
                'key_pattern': root['key_pattern'], 'acceptance_state': root['acceptance_state'],
                'basis': {'path': frozen + 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md', 'sha256': root['basis']['sha256']}}
    run_env = dict(job['runs'][0]['env'])
    run_env['CUDA_VISIBLE_DEVICES'] = None  # written at run time by the server tool from the card it picks
    run_env['PYTHONPATH'] = PYTHONPATH_139
    if seed != 20261006:
        run_env['PYTHONHASHSEED'] = str(seed)  # diag payload only; the seed-1 runs keep job_payload's value
    name = 'cl123-%s-139-s%d-o%d' % (run.lower(), seed, data_order_seed)
    domain = '%s/runtime/%s' % (SBX, run.lower())
    fields = {
        # (e) unchanged numerics and ruled values, taken from the seed-1 formal payload
        **{k: common[k] for k, c in COMMON_CLASS.items() if c == 'e' and k not in ('run_phase', 'first_seed_lineage_sha256', 'preregistered_recovery_reasons')},
        # (a) native on 139
        'cache_path': T139 + '/data', 'interpreter_path': reexpress(common['interpreter_path'], T139), 'unitraj_root': reexpress(common['unitraj_root'], T139),
        'entry_code_sha256': entry_code(), 'exp_name': name,
        'write_domain': domain,  # absolute: /mnt/wd/thsxw/cl123_sbx has no dev/val/validation segment (CL117 D03 does not arise)
        # (c) re-expressed bindings, SHA unchanged
        'approved_environment_exceptions': reexpress_exceptions(common['approved_environment_exceptions'], T139),
        'method_yaml': reexpress_binding(common['method_yaml'], T139), 'upstream_config_yaml': reexpress_binding(common['upstream_config_yaml'], T139),
        'site_pth_bindings': {'purelib': reexpress(common['site_pth_bindings']['purelib'], T139), 'files': dict(common['site_pth_bindings']['files'])},
        # (d) no ledger on 139: local budget mode instead
        'ledger_endpoint': None, 'test_application': None,
        'local_budget': {'quota_bytes': QUOTA, 'free_floor_bytes': FLOOR_139},
        # the segment run itself (a server_test segment: the formal branch runs only train/resume)
        'run_phase': 'server_test', 'run_identity': name, 'output_dir': '%s/%s' % (domain, name),
        'accelerator': 'gpu', 'devices': [0], 'budget_reservation_bytes': QUOTA, 'train_batch_size': job['batch'],
        'train_roots': [{'root_id': seg_root['root_id'], 'artifact_sha256': seg_root['artifact_sha256'], 'train_data_path': seg_root['train_data_path'],
                         'h5_dir': seg_root['h5_dir'], 'h_count': seg_root['h_count'], 'max_data_num': None, 'starting_frame': 0}],
        'segment': {'max_epochs': 1, 'sample_indices_file': {'path': frozen + 'segment_indices.json', 'sha256': sha(indices)}, 'compare_checkpoint_epochs': [1]},
        'coverage_declared': {'cl123_139_%s' % run.lower(): ['epoch 1 batches 0-%d of root 0001, dataset indices 0-%d, data_order_seed %d' % (SEG_STEPS - 1, SEG_STEPS * SEG_BATCH - 1, data_order_seed)]},
        # rev11 fields
        'data_order_seed': data_order_seed, 'h5_path_map': {'from_prefix': OLD, 'to_prefix': T139}, 'gpu_bus_id': None,  # gpu_bus_id: at run time
    }
    if fields['load_num_workers'] != 4 or fields['train_batch_size'] != SEG_BATCH or common['seed'] != 20261006:
        sys.exit('STOP: workers, batch or seed of the source payload are not the ruled 4 / 128 / 20261006')
    fields['seed'] = seed
    runtime = ['required_process_env', 'gpu_bus_id', 'frozen_h_manifest', 'frozen_root_record']
    return {
        'schema': 'cl123-seg-payload-139-v1', 'attempt': run.lower(), 'run': run, 'purpose': purpose,
        'source': {'payload_json_sha256': PAYLOAD_JSON_SHA, 'job_payload_sha256': JOB_PAYLOAD_SHA},
        'host': '10.4.42.139', 'account': 'thsxw', 'hostname': 'newslab-server139',
        'project_root_readonly': T139, 'sandbox_root': SBX, 'cwd': SBX, 'deploy_dir': deploy, 'write_domain_abs': domain,
        'interpreter': fields['interpreter_path'], 'h5_source_prefix': OLD, 'root': seg_root, 'samples': root['h_count'],
        'steps': SEG_STEPS, 'batch': SEG_BATCH, 'run_env': run_env, 'gpu_selection': GPU_139,
        'reference_frozen_manifest': T139 + '/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl',
        'local_budget_basis': {'quota_bytes': 'job_payload runs[0].reservation of the seed-1 formal run (4 GiB), as for seed 1',
                               'free_floor_bytes': 'the CL118 floor 150,000,000,000 B on the same /mnt/wd (PROMPT_CL123 W4)'},
        'runtime_fields': runtime, 'fields': fields, 'template': rev11_template(),
        'static': {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': b64_static(addendum, 'frozen/'), 'segment_indices.json': b64_static(indices, 'frozen/')}}


def write_new(name, doc):
    path = os.path.join(HERE, 'payloads', name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    with open(path, 'xb') as handle:
        handle.write(data)
    print('%s %s %d' % (sha(data), name, len(data)))
    return sha(data)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--data-order-seed', type=int, required=True)
    ap.add_argument('--purpose', choices=('entry', 'diag'), default='entry')
    args = ap.parse_args(argv)
    start, job = load_sources()
    write_new('p_%s_139.json' % args.run.lower(), seg_payload(start, job, args.run, args.seed, args.data_order_seed, args.purpose))


if __name__ == '__main__':
    main()
