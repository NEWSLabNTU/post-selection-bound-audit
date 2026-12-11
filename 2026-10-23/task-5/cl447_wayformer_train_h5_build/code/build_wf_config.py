#!/usr/bin/env python3
"""CL447 local config builder.  Every per-batch input binding is copied from the configs that built AutoBot's 20 roots:
19 batches from serial_config_c2r_v4_1.json (0dc9a652..., the C-2R config that built 0003-r2 and lists the others)
and batch 0006 from task_CL65_h5_batch0006_r2/stage1r2_config.json (built 0006-r2).  Nothing is typed by hand except
the CL447 paths, the space constants of protocol 1.9 and the provisional per-target unit.
usage: build_wf_config.py <ref_root> <code_dir> <out.json> <read_config_out.json> [--gate-h5 SHA --gate-file-list SHA --unit N --dev-reserve N]"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

S = '/mnt/disk1/thsxw/cl447_wayformer_h5'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
WF_FILES = ('wf_native.py', 'run_full_wayformer_h5.py', 'verify_full_h5_wf.py', 'wf_xcheck.py', 'wf_driver.py')
AB_NEEDED = ('d_parent.py', 'serial_driver.py', 'v4_rules.py', 'expected_set.py', 'dev_filter_confirm.py', 'supervisor.py',
             'verify_full_h5.py')
GATE_SAMPLE = {'path': P + '/code/task_D_batch6_recovery_v0_5/inputs/by_sha/'
                       '82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb/sample.json',
               'sha256': '82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb'}


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ref_root')
    ap.add_argument('code_dir')
    ap.add_argument('out')
    ap.add_argument('read_config_out')
    ap.add_argument('--gate-h5')
    ap.add_argument('--gate-file-list')
    ap.add_argument('--unit', type=int, default=2_000_000)
    ap.add_argument('--gate-unit', type=int, default=2_000_000)
    ap.add_argument('--dev-reserve', type=int, default=65_000_000_000)
    ap.add_argument('--retry', nargs='*', default=[])
    ap.add_argument('--gate-product', default=S + '/h5/gate-train-s02-batch-0001-wayformer-sample')
    a = ap.parse_args()
    ref = Path(a.ref_root)
    c2r = json.loads((ref / 'runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json').read_bytes())
    c65 = json.loads((ref / 'runtime/task_CL65_h5_batch0006_r2/stage1r2_config.json').read_bytes())

    # Wayformer read config = W.CONFIG with the four model fields (wf_native.make_config on the local W copy)
    sys.path[:0] = [str(ref / 'code/task_D_batch6_recovery_v0_5/E'), a.code_dir]
    import run_dynamic_autobot_sample as W
    import wf_native as WF
    cfg = WF.make_config(W)
    rc = json.dumps(cfg, sort_keys=True, indent=1).encode('utf-8')
    Path(a.read_config_out).write_bytes(rc)

    batches = []
    for e in c2r['sequence']:
        if e['kind'] != 'TRAIN':
            continue
        batches.append({k: e.get(k) for k in ('batch_id', 'a_targets', 'scene_manifest', 'conversion_binding', 'start_tokens',
                                              'dataset_mapping', 'scenario_root', 'targets', 'anchors', 'output_root')})
    b6 = {k: c65.get(k) for k in ('batch_id', 'a_targets', 'scene_manifest', 'conversion_binding', 'start_tokens',
                                  'dataset_mapping', 'scenario_root', 'targets', 'output_root')}
    b6['anchors'] = c65['expected_scene_count']
    batches.append(b6)
    batches.sort(key=lambda x: x['batch_id'])
    for b in batches:
        b['autobot_root'] = b.pop('output_root')
        b['autobot_trainorder_root'] = P + '/data/h5_trainorder/' + Path(b['autobot_root']).name
        b['source_config'] = ('task_CL65_h5_batch0006_r2/stage1r2_config.json' if b['batch_id'] == 'train-s02-batch-0006'
                              else 'task_CL75_h5_serial/serial_config_c2r_v4_1.json')
    assert len(batches) == 20 and len({b['batch_id'] for b in batches}) == 20
    assert sum(b['targets'] for b in batches) == 705826 and sum(b['anchors'] for b in batches) == 69149
    uss = dict(c2r['unitraj_source_sha256'])
    uss['unitraj/datasets/wayformer_dataset.py'] = 'd2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490'
    uss['unitraj/datasets/common_utils.py'] = c2r['code_sha256']['unitraj/datasets/common_utils.py']
    code = Path(a.code_dir)
    out = {
        'schema': 'cl447-wf-config-v1',
        'note': 'per-batch inputs copied from the AutoBot build configs (source_config per batch); see build_wf_config.py',
        'source_configs_sha256': {
            'serial_config_c2r_v4_1.json': sha_bytes((ref / 'runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json').read_bytes()),
            'stage1r2_config.json': sha_bytes((ref / 'runtime/task_CL65_h5_batch0006_r2/stage1r2_config.json').read_bytes())},
        'project_root': P, 'runtime_dir': S + '/runtime', 'h5_dir': S + '/h5',
        'wf_code': {n: {'path': S + '/code/' + n, 'sha256': sha_bytes((code / n).read_bytes())} for n in WF_FILES},
        'autobot_code_dir': P + '/code/task_CL83_h5_serial_v4_1',
        'autobot_code_sha256': {n: c2r['code_sha256'][n] for n in AB_NEEDED},
        'c_dir': c2r['c_dir'] if 'c_dir' in c2r else P + '/code/task_C_cross_stage_ledger_v1_2',
        'cross_stage_ledger_sha256': c2r['cross_stage_ledger_sha256'],
        'python': c2r['python'], 'e_dir': c2r['e_dir'], 'e_sha256': c2r['e_sha256'], 'unitraj_root': c2r['unitraj_root'],
        'unitraj_source_sha256': uss, 'provenance_base_dataset': c2r['provenance_base_dataset'],
        'read_config': {'path': S + '/inputs/wayformer_read_config.json', 'sha256': sha_bytes(rc)},
        'tmpfs_bytes': c2r['tmpfs_bytes'], 'rlimit_as_bytes': c2r['rlimit_as_bytes'], 'wall_seconds': c2r['wall_seconds'],
        'memory_max_bytes': c2r['memory_max_bytes'], 'checker_timeout_seconds': c2r['checker_timeout_seconds'],
        'metadrive_sha256': c2r['metadrive_sha256'], 'a_ego_exclusions': c2r['a_ego_exclusions'],
        'floor_bytes': 4_000_000_000_000, 'cap_bytes': 2_250_000_000_000, 'dev_reserve_bytes': a.dev_reserve,
        'second_lane_min_mem_available': 20 * 1024 ** 3,
        'gate_batch_id': 'train-s02-batch-0001', 'gate_sample': GATE_SAMPLE, 'gate_targets': 292,
        'gate_unit_per_target': a.gate_unit, 'wf_unit_per_target': a.unit,
        'gate_product': a.gate_product,
        'gate_h5_sha256': a.gate_h5, 'gate_file_list_sha256': a.gate_file_list,
        'retry': a.retry,
        'batches': batches,
    }
    data = json.dumps(out, sort_keys=True, indent=1).encode('utf-8')
    Path(a.out).write_bytes(data)
    print(sha_bytes(data), len(batches), sum(b['targets'] for b in batches))


if __name__ == '__main__':
    main()
