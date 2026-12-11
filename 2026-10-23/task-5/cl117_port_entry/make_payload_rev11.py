"""CL117 P3: target payloads for the rev11 entry, generated from the authoritative job_payload.json of the seed-1 formal run.

  python -B make_payload_rev11.py [--attempt a01]
writes p_seg_241.json (or p_seg_241_<attempt>.json for a later attempt) and formal_template_rev11.json next to this file, exclusively.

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
REV11_SRC = os.path.join(HERE, 'rev11', 'src')
ENTRY_FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
PENDING = '__PENDING_DECISION__'

OLD = '/mnt/disk1/thsxw/unitraj_av2_v1'  # 243 project root, as the file_list.pkl h5_path values and job_payload.json name it
T241 = '/mnt/evo/thsxw/unitraj_av2_v1'  # 241: the CL116 copy, read only
DEV = '/mnt/evo/thsxw/cl117_dev'  # 241: the CL117 sandbox, the only place written
SEG_ROOT = 'train-s02-batch-0001-autobot-full'  # the one complete root on 241 (0002 is truncated and never used)
SEG_STEPS, SEG_BATCH, SEG_SEED = 123, 128, 20261006
QUOTA = 4_294_967_296  # = the seed-1 formal run reservation (job_payload runs[0].reservation)
FLOOR_241 = 50_000_000_000  # = the CL116 low-space guard threshold on the same /mnt/evo (tool_guard/guard_install_241.sh THRESH)
GPU_241 = {'order': [1, 0], 'bus_ids': {'1': '00000000:04:00.0', '0': '00000000:02:00.0'}, 'name': 'NVIDIA GeForce RTX 5090',
           'idle_rule': 'memory.used < 1000 MiB and no compute process on the card', 'source': 'REPORT_CL120.md / REPORT_CL121.md'}
PYTHONPATH_241 = T241 + '/repos/MetaDrive:' + T241 + '/repos/ScenarioNet'  # ruling 2: the launcher sets it through required_process_env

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


def seg_payload(start, job, attempt):
    """The 241 segment run: root 0001 only, seed 20261006, data_order_seed 20261006, 4 workers, batch 128, 123 steps, local budget."""
    common = job['common']
    check_common_classes(common)
    root = [r for r in job['roots'] if r['root_id'] == SEG_ROOT][0]
    if root['h_count'] < SEG_STEPS * SEG_BATCH:
        sys.exit('STOP: root 0001 holds %d samples, fewer than %d' % (root['h_count'], SEG_STEPS * SEG_BATCH))
    deploy = '%s/code/rev11_%s' % (DEV, attempt)
    frozen = deploy + '/frozen/'
    addendum = base64.b64decode(start['payload_fields']['static']['FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md']['b64'])
    if sha(addendum) != root['basis']['sha256']:
        sys.exit('STOP: the signed addendum in PAYLOAD.json is not the bound basis')
    indices = (json.dumps(list(range(SEG_STEPS * SEG_BATCH)), separators=(',', ':')) + '\n').encode('ascii')
    seg_root = {'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'train_data_path': root['train_data_path'],
                'h5_dir': reexpress(root['h5_dir'], T241), 'h5_dir_243': root['h5_dir'], 'h_count': root['h_count'], 'file_list_sha256': root['file_list_sha256'],
                'key_pattern': root['key_pattern'], 'acceptance_state': root['acceptance_state'],
                'basis': {'path': frozen + 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md', 'sha256': root['basis']['sha256']}}
    run_env = dict(job['runs'][0]['env'])
    run_env['CUDA_VISIBLE_DEVICES'] = None  # written at run time by the server tool from the card it picks
    run_env['PYTHONPATH'] = PYTHONPATH_241
    fields = {
        # (e) unchanged numerics and ruled values, taken from the seed-1 formal payload
        **{k: common[k] for k, c in COMMON_CLASS.items() if c == 'e' and k not in ('run_phase', 'first_seed_lineage_sha256', 'preregistered_recovery_reasons')},
        # (a) native on 241
        'cache_path': T241 + '/data', 'interpreter_path': reexpress(common['interpreter_path'], T241), 'unitraj_root': reexpress(common['unitraj_root'], T241),
        'entry_code_sha256': entry_code(), 'exp_name': 'cl117-seg-241-s%d' % SEG_SEED,
        'write_domain': 'runtime/seg_%s' % attempt,  # relative to the cwd /mnt/evo/thsxw/cl117_dev (DECISIONS D03)
        # (c) re-expressed bindings, SHA unchanged
        'approved_environment_exceptions': reexpress_exceptions(common['approved_environment_exceptions'], T241),
        'method_yaml': reexpress_binding(common['method_yaml'], T241), 'upstream_config_yaml': reexpress_binding(common['upstream_config_yaml'], T241),
        'site_pth_bindings': {'purelib': reexpress(common['site_pth_bindings']['purelib'], T241), 'files': dict(common['site_pth_bindings']['files'])},
        # (d) no ledger on 241: local budget mode instead
        'ledger_endpoint': None, 'test_application': None,
        'local_budget': {'quota_bytes': QUOTA, 'free_floor_bytes': FLOOR_241},
        # the segment run itself (a server_test segment: the formal branch runs only train/resume)
        'run_phase': 'server_test', 'run_identity': 'cl117-seg-241-s%d' % SEG_SEED, 'output_dir': 'runtime/seg_%s/cl117-seg-241-s%d' % (attempt, SEG_SEED),
        'accelerator': 'gpu', 'devices': [0], 'budget_reservation_bytes': QUOTA, 'train_batch_size': job['batch'],
        'train_roots': [{'root_id': seg_root['root_id'], 'artifact_sha256': seg_root['artifact_sha256'], 'train_data_path': seg_root['train_data_path'],
                         'h5_dir': seg_root['h5_dir'], 'h_count': seg_root['h_count'], 'max_data_num': None, 'starting_frame': 0}],
        'segment': {'max_epochs': 1, 'sample_indices_file': {'path': frozen + 'segment_indices.json', 'sha256': sha(indices)}, 'compare_checkpoint_epochs': [1]},
        'coverage_declared': {'cl117_cross_host': ['epoch 1 batches 0-%d of root 0001, dataset indices 0-%d, in the seed-1 order' % (SEG_STEPS - 1, SEG_STEPS * SEG_BATCH - 1)]},
        # rev11 fields
        'data_order_seed': SEG_SEED, 'h5_path_map': {'from_prefix': OLD, 'to_prefix': T241}, 'gpu_bus_id': None,  # gpu_bus_id: at run time
    }
    if fields['seed'] != SEG_SEED or fields['load_num_workers'] != 4 or fields['train_batch_size'] != SEG_BATCH:
        sys.exit('STOP: seed, workers or batch of the source payload are not the ruled 20261006 / 4 / 128')
    runtime = ['required_process_env', 'gpu_bus_id', 'frozen_h_manifest', 'frozen_root_record']
    return {
        'schema': 'cl117-seg-payload-v1', 'attempt': attempt,
        'source': {'payload_json_sha256': PAYLOAD_JSON_SHA, 'job_payload_sha256': JOB_PAYLOAD_SHA},
        'host': '10.4.42.241', 'account': 'thsxw', 'hostname': 'newslab-server-241',
        'project_root_readonly': T241, 'sandbox_root': DEV, 'cwd': DEV, 'deploy_dir': deploy, 'write_domain_abs': DEV + '/runtime/seg_' + attempt,
        'interpreter': fields['interpreter_path'], 'h5_source_prefix': OLD, 'root': seg_root, 'samples': root['h_count'],
        'steps': SEG_STEPS, 'batch': SEG_BATCH, 'run_env': run_env, 'gpu_selection': GPU_241,
        'reference_frozen_manifest': T241 + '/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl',
        'local_budget_basis': {'quota_bytes': 'job_payload runs[0].reservation of the seed-1 formal run (4 GiB)',
                               'free_floor_bytes': 'CL116 tool_guard THRESH=50000000000 on the same /mnt/evo; the addendum also stops new writes below 50 GB'},
        'runtime_fields': runtime, 'fields': fields, 'template': rev11_template(),
        'static': {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': b64_static(addendum, 'frozen/'), 'segment_indices.json': b64_static(indices, 'frozen/')}}


def formal_template(start, job):
    """Seeds 2 and 3: host, data_order_seed and the GPU fields null; paths written under ${project_root} for the host to fill; ledger fields as (d)."""
    common = job['common']
    check_common_classes(common)
    pr = '${project_root}'
    fields = {k: common[k] for k, c in COMMON_CLASS.items() if c == 'e'}
    fields.update({
        'cache_path': reexpress(common['cache_path'], pr), 'interpreter_path': reexpress(common['interpreter_path'], pr),
        'unitraj_root': reexpress(common['unitraj_root'], pr), 'write_domain': reexpress(common['write_domain'], pr).replace('task_CL107_formal_v3', 'task_formal_rev11'),
        'entry_code_sha256': entry_code(), 'exp_name': None,
        'approved_environment_exceptions': reexpress_exceptions(common['approved_environment_exceptions'], pr),
        'method_yaml': reexpress_binding(common['method_yaml'], pr), 'upstream_config_yaml': reexpress_binding(common['upstream_config_yaml'], pr),
        'site_pth_bindings': {'purelib': reexpress(common['site_pth_bindings']['purelib'], pr), 'files': dict(common['site_pth_bindings']['files'])},
        'ledger_endpoint': None, 'formal_stage_cap_bytes': common['formal_stage_cap_bytes'],
        'local_budget': {'quota_bytes': job['runs'][0]['reservation'], 'free_floor_bytes': None},
        'seed': None, 'first_seed_lineage_sha256': None, 'data_order_seed': None, 'gpu_bus_id': None,
        'h5_path_map': {'from_prefix': OLD, 'to_prefix': pr}})
    run_env = dict(job['runs'][0]['env'], CUDA_VISIBLE_DEVICES=None, PYTHONHASHSEED=None, PYTHONPATH=pr + '/repos/MetaDrive:' + pr + '/repos/ScenarioNet')
    return {
        'schema': 'cl117-formal-template-rev11-v1', 'status': 'TEMPLATE_NOT_RUNNABLE',
        'source': {'payload_json_sha256': PAYLOAD_JSON_SHA, 'job_payload_sha256': JOB_PAYLOAD_SHA},
        'host': None, 'project_root': None, 'hostname': None,
        'null_means': 'to be written for one host and one seed by its own approval; data_order_seed waits for D2; nothing here is a default',
        'roots': [dict({k: r[k] for k in ('root_id', 'artifact_sha256', 'train_data_path', 'h_count', 'file_list_sha256', 'key_pattern', 'acceptance_state', 'batch')},
                       h5_dir=reexpress(r['h5_dir'], pr), basis={'path': '${deploy_dir}/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md', 'sha256': r['basis']['sha256']})
                  for r in job['roots']],
        'samples': job['samples'], 'batch': job['batch'], 'target_epochs': job['target_epochs'],
        'runs': [{'id': None, 'mode': 'train', 'accelerator': 'gpu', 'devices': [0], 'env': run_env, 'reservation': job['runs'][0]['reservation'],
                  'control_path': '${deploy_dir}/control/${run_id}.stop_request.json'}],
        'gpu_target': {'index': None, 'bus_id': None, 'name': None, 'visible': None, 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc',
                       'unattributed_mib': job['gpu_target']['unattributed_mib']},
        'decisions': job['decisions'], 'wait': job['wait'], 'caps': job['caps'], 'mps_name': job['mps_name'], 'rng_sources': job['rng_sources'],
        'ledger': None, 'ledger_note': '(d) no ledger on the target: the local budget mode (quota = the seed-1 reservation, floor per host) replaces it; job_formal.py ledger_problems/ledger_after need a ledger-free counterpart before a formal run',
        'fields': fields, 'template': rev11_template()}


def write_new(name, doc):
    path = os.path.join(HERE, name)
    data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    with open(path, 'xb') as handle:
        handle.write(data)
    print('%s %s %d' % (sha(data), name, len(data)))
    return sha(data)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--attempt', default='a01')
    ap.add_argument('--only', choices=('seg', 'formal'))
    args = ap.parse_args(argv)
    start, job = load_sources()
    if args.only in (None, 'seg'):
        write_new('p_seg_241.json' if args.attempt == 'a01' else 'p_seg_241_%s.json' % args.attempt, seg_payload(start, job, args.attempt))
    if args.only in (None, 'formal'):
        write_new('formal_template_rev11.json', formal_template(start, job))


if __name__ == '__main__':
    main()
