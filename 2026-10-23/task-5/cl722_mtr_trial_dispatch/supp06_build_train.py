"""Run the bound CL680 nuPlan builder and the Supplement 04 WOMD training route."""

import collections
import contextlib
import hashlib
import json
import os
import pickle
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from supp06_pack_training import facts, file_sha, keys, pack, put


MOUNTS = {'nuplan': '/mnt/disk1', 'womd': '/home'}
ROOTS = {'nuplan': '/mnt/disk1/thsxw/cl722_supp06_20261129', 'womd': '/home/thsxw/cl722_supp06_20261129'}
WOMD = Path('/mnt/evo/thsxw/womd_train')
WOMD_CODE = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
CONFIG_SHA = 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b'
ENTRY_SHA = '88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6'
CL211_SHA = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'


def emit(marker, value):
    print(marker, json.dumps(value, sort_keys=True), flush=True)


def checked(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f'File does not match bound SHA-256: {path.name}')
    return raw


def verified_config(root):
    cfg = json.loads(checked(root / 'mtr_read_config.json', CONFIG_SHA))
    expected = dict(past_len=21, future_len=60, trajectory_sample_interval=1, max_num_agents=32,
                    max_num_roads=768, starting_frame=0, load_data_workers=1, only_train_on_ego=False)
    if any(cfg[key] != value for key, value in expected.items()):
        raise ValueError('Fixed MTR configuration differs')
    return cfg


def manifest_comparison(raw, spec):
    ours = keys(raw / 'file_list.pkl')
    reference = Path(spec['wayformer']['path'])
    checked(reference, spec['wayformer']['sha256'])
    expected = keys(reference)
    only_ours, only_wf = set(ours) - set(expected), set(expected) - set(ours)
    result = {'mtr_count': len(ours), 'wayformer_count': len(expected), 'only_mtr': len(only_ours), 'only_wayformer': len(only_wf),
              'wayformer_manifest_sha256': spec['wayformer']['sha256']}
    emit('SUPP06_NUPLAN_KEYS', {'batch': spec['batch'], **result})
    if only_ours or only_wf or len(set(ours)) != len(ours) or len(expected) != spec['reference_rows']:
        put(raw / 'key_mismatch.json', {'summary': result, 'only_mtr': sorted(only_ours), 'only_wayformer': sorted(only_wf)})
        raise ValueError('MTR and accepted Wayformer batch key sets differ')
    return result


def run_nuplan(root, raw, work, spec, shared):
    for field in ('scene_manifest', 'dataset_mapping'):
        binding = spec[field]
        checked(Path(binding['path']), binding['sha256'])
    plan = dict(shared, batch_id=spec['batch'], scenario_root=spec['scene_root'],
                scene_manifest=spec['scene_manifest'], dataset_mapping=spec['dataset_mapping'],
                expected_scene_count=spec['scenes'], output_root=str(raw), work_dir=str(work),
                read_config={'path': str(root / 'mtr_read_config.json'), 'sha256': CONFIG_SHA})
    plan_file = raw.parent / 'plan.json'
    put(plan_file, plan)
    measurement = raw.parent / 'measurement'
    argv = [sys.executable, '-B', str(root / 'run_measured.py'), str(measurement), str(raw), '21600', '--',
            sys.executable, '-B', str(root / 'mtr_build.py'), str(plan_file), file_sha(plan_file)]
    with (raw.parent / 'runner.log').open('xb') as out:
        subprocess.run(argv, stdout=out, stderr=subprocess.STDOUT, check=True, timeout=21690)
    receipt = json.loads((raw / 'build_receipt.json').read_bytes())
    measure = json.loads((measurement / 'measure.json').read_bytes())
    if (receipt['status'], receipt['scenes'], receipt['scene_reads_verified'], measure['exit_code']) != ('BUILT', spec['scenes'], spec['scenes'], 0):
        raise ValueError('CL680 entry or observed scene scope differs')
    return {**manifest_comparison(raw, spec), 'native_seconds': receipt['native_seconds'],
            'build_wall_seconds': measure['wall_seconds'], 'raw_h5_bytes': receipt['h5_bytes'],
            'raw_h5_sha256': receipt['h5_sha256'], 'raw_manifest_sha256': receipt['file_list_sha256']}


def run_womd(root, raw, work, spec, cfg, route):
    shard = spec['shard']
    converted = WOMD / 'converted_v2' / shard
    if converted.resolve(strict=True) != converted:
        raise ValueError('WOMD training source is not canonical')
    maps = pickle.loads((converted / 'dataset_mapping.pkl').read_bytes())
    names = list(pickle.loads((converted / 'dataset_summary.pkl').read_bytes()))
    state = json.loads((converted / 'conversion_stats.json').read_bytes())
    if len(names) != len(set(names)) or set(names) != set(maps) or not len(names) == state['converted'] == spec['scenes'] or state['failures'] or state['stop']:
        raise ValueError('WOMD conversion metadata differs')
    base, dataset_type, OmegaConf = route

    seen = set()
    original = base.read_scenario

    def guard(data_path, mapping, name):
        if data_path != str(converted) or name in seen or name not in maps:
            raise ValueError('Native builder requested an unauthorized or repeated scene')
        scene = (converted / mapping[name] / name).resolve(strict=True)
        if converted not in scene.parents or scene.suffix != '.pkl':
            raise ValueError('Native scene path escapes the WOMD training split shard')
        result = original(data_path, mapping, name)
        if 'tracks_to_predict' in result['metadata']:
            raise ValueError('Existing CL211 WOMD conversion target branch differs')
        seen.add(name)
        return result

    (work / 'tmp').mkdir(mode=0o700)
    with (work / 'tmp/0.pkl').open('xb') as stream:
        pickle.dump((str(converted), maps, names, 'womd_training_' + shard), stream, protocol=pickle.HIGHEST_PROTOCOL)
    data = dataset_type.__new__(dataset_type)
    data.config, data.is_validation, data.starting_frame = OmegaConf.create(cfg), False, 0
    data.cache_path, data.data_loaded_memory, data.file_cache = str(raw), [], {}
    base.read_scenario = guard
    start = time.monotonic()
    os.chdir(work)
    try:
        with (raw.parent / 'native.log').open('x', encoding='utf-8') as out, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            produced = data.process_data_chunk(0)
    finally:
        base.read_scenario = original
        os.chdir(root)
    native_seconds = time.monotonic() - start
    if not produced or seen != set(names):
        raise ValueError('Native build does not account for every designated WOMD training scene')
    with (raw / 'file_list.pkl').open('xb') as out:
        pickle.dump(produced, out, protocol=pickle.HIGHEST_PROTOCOL)
    warnings = sum(line.startswith('Warning:') for line in (raw.parent / 'native.log').read_text().splitlines())
    return {'scenes_visited': len(seen), 'mtr_count': len(produced), 'identity_rows': spec['identity_rows'],
            'delta_rows': len(produced) - spec['identity_rows'], 'native_warning_lines': warnings,
            'native_seconds': native_seconds, 'build_wall_seconds': time.monotonic() - start,
            'raw_h5_bytes': (raw / '0.h5').stat().st_size, 'raw_manifest_sha256': file_sha(raw / 'file_list.pkl')}


def main():
    mode, manifest_sha, = sys.argv[1:]
    root = Path(ROOTS[mode])
    if Path.cwd() != root or root.resolve() != root or os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
        raise ValueError('Wrong task root, GPU visibility, or CPU priority')
    priority = subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip()
    if priority != 'idle':
        raise ValueError('Expected Linux idle-class I/O')
    manifest = json.loads(checked(root / 'build_bindings.json', manifest_sha))
    cfg = verified_config(root)
    checked(root / 'mtr_build.py', ENTRY_SHA)
    if mode == 'womd':
        for rel, dig in manifest['shared']['unitraj_source_sha256'].items():
            checked(WOMD_CODE / rel, dig)
        expected = collections.Counter(r['root_id'].removeprefix('training-') for line in
                                       checked(WOMD / 'cl211_logs/full_sample_identity_manifest.jsonl', CL211_SHA).splitlines()
                                       if (r := json.loads(line)))
        if expected != {r['shard']: r['identity_rows'] for r in manifest['work']}:
            raise ValueError('Current training manifest differs from the 100 bound shards')
        from mtr_build import stub_and_import
        from omegaconf import OmegaConf
        route = (*stub_and_import(WOMD_CODE), OmegaConf)
    emit('SUPP06_BUILD_START', {'mode': mode, 'pid': os.getpid(), 'manifest_sha256': manifest_sha,
          'source_sha256': ENTRY_SHA, 'config_sha256': CONFIG_SHA, 'io': priority, 'count': len(manifest['work'])})
    totals = 15772 if mode == 'nuplan' else 0
    for item in manifest['work']:
        label = item['batch'] if mode == 'nuplan' else item['shard']
        if not re.fullmatch(r'(?:train-s02-batch-\d{4}|\d{5})', label):
            raise ValueError('Invalid task product label')
        if shutil.disk_usage(MOUNTS[mode]).free < 300_000_000_000:
            raise ValueError('Free space below task floor')
        product = root / 'products' / label
        done = product / 'complete.json'
        if done.is_file():
            old = json.loads(done.read_bytes())
            if old['scope_sha256'] != manifest_sha or any(facts(product / 'lzf' / name) != meta
                                                          for name, meta in old['pack']['files'].items()):
                raise ValueError('Completed batch certificate differs on resume')
            totals += old['build']['mtr_count']
            emit('SUPP06_BUILD_RESUME_SKIP', {'label': label, 'records': old['build']['mtr_count']})
            continue
        product.mkdir(mode=0o700)
        raw, work = product / 'raw', product / 'work'
        raw.mkdir(mode=0o700)
        work.mkdir(mode=0o700)
        emit('SUPP06_BATCH_START', {'label': label, 'scenes': item['scenes'], 'mode': mode})
        if mode == 'nuplan':
            built = run_nuplan(root, raw, work, item, manifest['shared'])
        else:
            built = run_womd(root, raw, work, item, cfg, route)
        put(product / 'built.json', built)
        emit('SUPP06_BATCH_BUILT', {'label': label, **built})
        packed = pack(raw, product / 'lzf')
        if packed['records'] != built['mtr_count']:
            raise ValueError('Pack count differs from the completed native build')
        result = {'scope_sha256': manifest_sha, 'label': label, 'build': built, 'pack': packed}
        put(done, result)
        totals += built['mtr_count']
        emit('SUPP06_BATCH_COMPLETE', result)
    if mode == 'nuplan' and totals != 705832:
        raise ValueError(f'Total keys differs from Wayformer, observed {totals}')
    emit('SUPP06_BUILD_COMPLETE', {'mode': mode, 'records': totals})


if __name__ == '__main__':
    main()
