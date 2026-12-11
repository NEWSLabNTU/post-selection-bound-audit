set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
test ! -e /mnt/disk1/thsxw/cl722_supp06_20261129
mkdir -m 700 /mnt/disk1/thsxw/cl722_supp06_20261129
cd /mnt/disk1/thsxw/cl722_supp06_20261129
set -C
mkdir -m 700 products tmp cache
cat > mtr_read_config.json <<'SUPP06_MTR_READ_CONFIG_JSON'
{
 "center_offset_of_map": [
  30.0,
  0.0
 ],
 "future_len": 60,
 "line_type": [
  "lane",
  "stop_sign",
  "road_edge",
  "road_line",
  "crosswalk",
  "speed_bump"
 ],
 "load_data_workers": 1,
 "manually_split_lane": true,
 "map_range": 100,
 "masked_attributes": [
  "z_axis",
  "size"
 ],
 "max_num_agents": 32,
 "max_num_roads": 768,
 "max_points_per_lane": 20,
 "method": {
  "model_name": "MTR"
 },
 "num_points_each_polyline": 20,
 "object_type": [
  "VEHICLE"
 ],
 "only_train_on_ego": false,
 "overwrite_cache": false,
 "past_len": 21,
 "point_sampled_interval": 1,
 "remove_outliers": false,
 "starting_frame": 0,
 "store_data_in_memory": false,
 "trajectory_sample_interval": 1,
 "use_cache": false,
 "vector_break_dist_thresh": 1.0
}
SUPP06_MTR_READ_CONFIG_JSON
printf '%s  %s\n' c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b mtr_read_config.json | sha256sum -c -
cat > mtr_build.py <<'SUPP06_MTR_BUILD_PY'
#!/usr/bin/env python3
"""CL680 MTR training-input build for one nuPlan batch (CL678 pilot, scheme B).

Derived from CL447 run_full_wayformer_h5.py (10f28c94...) + wf_native.py (cb660212...).  Per ruling CL679 item 6 the
scene -> sample processing is the deployed UniTraj code called as-is:
  unitraj.datasets.MTR_dataset.MTRDataset (empty subclass of BaseDataset), BaseDataset.process_data_chunk(0)
  -> read_scenario / preprocess / process / postprocess, native h5py.File(cache_path/0.h5, 'w').
Kept from CL447 unchanged in meaning: the package stubs for `unitraj` and `unitraj.datasets` (so the package
__init__ files that pull in the models are not executed), the tmp/0.pkl tuple (scenario_root, mapping, names,
batch_id + '_sample'), the allow-list from the bound scene manifest in manifest order, and the guarded reader
(scene SHA before the native read, scenario_id after it; the native read itself unchanged).
Dropped from CL447 (not data-producing): the E-package writer W (Quota/BoundedFile fileobj H5), the provenance copy
of base_dataset (8eb457b6, a modified copy, not allowed by CL679 item 6), the target checker and supervisor shell.
The sample set therefore comes from the scene files' own tracks_to_predict through the native filters, exactly as
in the Wayformer build; P1 compares it with the Wayformer batch file list.
usage: python -B mtr_build.py PLAN_JSON PLAN_SHA256      (exit 0 = built, 1 = failed after start, 2 = preflight)
"""
import collections
import contextlib
import hashlib
import io
import json
import os
import pickle
import sys
import time
import types
from pathlib import Path

sys.dont_write_bytecode = True
MANIFEST_FIELDS = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bound(b, label):
    p = Path(b['path'])
    got = sha_file(p)
    if got != b['sha256']:
        raise ValueError('%s SHA mismatch: %s' % (label, got))
    return p


def link_free(path):
    p = Path(os.path.abspath(path))
    if Path(os.path.realpath(p)) != p:
        raise ValueError('path is not link-free/normalized: %s' % path)
    return p


def allowlist(plan):
    doc = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if doc.get('batch_id') != plan['batch_id']:
        raise ValueError('scene manifest batch mismatch')
    rows, keys = collections.OrderedDict(), set()
    for row in doc['scenes']:
        if set(row) != MANIFEST_FIELDS:
            raise ValueError('unexpected scene manifest row')
        name = row['export_name']
        key = (row['recording_id'], row['actual_anchor_timestamp_us'])
        if name != 'sd_nuplan_v1.1_%s.pkl' % row['scenario_id'] or Path(row['path']).name != name:
            raise ValueError('export/scenario/path name mismatch')
        if key in keys or name in rows:
            raise ValueError('duplicate scene identity/name')
        keys.add(key)
        rows[name] = row
    if len(rows) != plan['expected_scene_count']:
        raise ValueError('allow-list size %d differs from plan' % len(rows))
    root = link_free(plan['scenario_root'])
    mapping_path = bound(plan['dataset_mapping'], 'dataset mapping')
    if mapping_path != root / 'dataset_mapping.pkl':
        raise ValueError('mapping must sit in the scenario root')
    mapping = pickle.loads(mapping_path.read_bytes())
    if not isinstance(mapping, dict) or set(mapping) != set(rows):
        raise ValueError('mapping keys differ from the allow-list')
    for name, row in rows.items():
        rel = mapping[name]
        if not isinstance(rel, str) or Path(rel).is_absolute():
            raise ValueError('mapping must hold relative directories')
        if Path(os.path.realpath(root / rel / name)) != Path(row['path']):
            raise ValueError('mapping target differs from allow-list path: ' + name)
    return root, mapping, rows


def guarded_reader(native_read, rows, counters):
    def read_scenario(data_path, mapping, file_name):
        row = rows[file_name]
        path = Path(os.path.realpath(Path(data_path) / mapping[file_name] / file_name))
        if path != Path(row['path']):
            raise ValueError('scene path differs from allow-list: ' + file_name)
        before = os.stat(path)
        if sha_file(path) != row['sha256']:
            raise ValueError('scene SHA differs from allow-list: ' + file_name)
        scenario = native_read(data_path, mapping, file_name)
        after = os.stat(path)
        if (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
            raise ValueError('scene changed during read: ' + file_name)
        if str(scenario['metadata']['scenario_id']) != row['scenario_id']:
            raise ValueError('metadata.scenario_id differs from allow-list: ' + file_name)
        counters['sha_and_scenario_id_verified'] += 1
        return scenario
    return read_scenario


def stub_and_import(root):
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.MTR_dataset import MTRDataset
    return base, MTRDataset


def imported_sources(root):
    """Every module file actually imported from the UniTraj tree, MetaDrive, ScenarioNet (path + SHA)."""
    out = {}
    for name, mod in sorted(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if not f:
            continue
        f = os.path.realpath(f)
        if f.startswith(str(root) + '/') or '/MetaDrive/' in f or '/ScenarioNet/' in f:
            out[name] = {'path': f, 'sha256': sha_file(f)}
    return out


def main(argv):
    t0 = time.time()
    try:
        plan_path = Path(argv[1])
        if sha_file(plan_path) != argv[2]:
            raise ValueError('plan SHA mismatch')
        plan = json.loads(plan_path.read_text(encoding='utf-8'))
        if Path(sys.executable).resolve() != Path(plan['python']).resolve():
            raise ValueError('must run under the bound python')
        root = link_free(plan['unitraj_root'])
        for rel, digest in plan['unitraj_source_sha256'].items():
            if sha_file(root / rel) != digest:
                raise ValueError('UniTraj source SHA mismatch: ' + rel)
        cfg = json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8'))
        output = link_free(plan['output_root'])
        if not output.is_dir() or any(output.iterdir()):
            raise ValueError('product dir must exist and be empty')
        work = link_free(plan['work_dir'])
        if not work.is_dir() or any(work.iterdir()) or output in work.parents or work in output.parents:
            raise ValueError('work dir must exist, be empty and sit outside the product dir')
        scenario_root, mapping, rows = allowlist(plan)
        names = list(rows)
    except Exception as exc:
        print(json.dumps({'status': 'PREFLIGHT_REJECTED', 'exit_code': 2, 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        return 2
    receipt = {'schema': 'cl680-mtr-build-receipt-v1', 'batch_id': plan['batch_id'], 'plan_sha256': argv[2],
               'entry_sha256': sha_file(__file__), 'read_config_sha256': plan['read_config']['sha256'], 'pid': os.getpid(),
               'scenes': len(names), 'mode': plan.get('mode', 'FULL')}
    try:
        if plan.get('smoke_scene_count'):
            names = names[:int(plan['smoke_scene_count'])]
            receipt['scenes'] = len(names)
        base, MTRDataset = stub_and_import(root)
        from omegaconf import OmegaConf
        (work / 'tmp').mkdir()
        counters = collections.Counter()
        native_read = base.read_scenario
        base.read_scenario = guarded_reader(native_read, rows, counters)
        ds = MTRDataset.__new__(MTRDataset)
        ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
        ds.cache_path, ds.data_loaded_memory, ds.file_cache = str(output), [], {}
        with open(work / 'tmp/0.pkl', 'xb') as f:
            pickle.dump((str(scenario_root), mapping, names, plan['batch_id'] + '_sample'), f, protocol=pickle.HIGHEST_PROTOCOL)
        log = io.StringIO()
        cwd = Path.cwd()
        t1 = time.time()
        try:
            os.chdir(work)
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = ds.process_data_chunk(0)
        finally:
            os.chdir(cwd)
            base.read_scenario = native_read
            with open(output / 'native.log', 'x', encoding='utf-8') as f:
                f.write(log.getvalue())
        receipt['native_seconds'] = round(time.time() - t1, 1)
        with open(output / 'file_list.pkl', 'xb') as f:
            pickle.dump(result, f, protocol=pickle.HIGHEST_PROTOCOL)
        warn = [l for l in log.getvalue().splitlines() if l.startswith('Warning')]
        receipt.update(records=len(result), scene_reads_verified=counters['sha_and_scenario_id_verified'],
                       native_warning_lines=len(warn), native_warning_head=warn[:20],
                       imported_sources=imported_sources(root),
                       h5_sha256=sha_file(output / '0.h5'), h5_bytes=os.path.getsize(output / '0.h5'),
                       file_list_sha256=sha_file(output / 'file_list.pkl'))
        if receipt['scene_reads_verified'] != len(names):
            raise RuntimeError('not every listed scene went through the guarded read')
        receipt['status'], receipt['exit_code'] = 'BUILT', 0
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, error='%s: %s' % (type(exc).__name__, exc))
    receipt['entry_seconds'] = round(time.time() - t0, 1)
    try:
        with open(output / 'build_receipt.json', 'x', encoding='utf-8') as f:
            json.dump(receipt, f, sort_keys=True, indent=1)
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, receipt_write_error='%s: %s' % (type(exc).__name__, exc))
    print(json.dumps({k: v for k, v in receipt.items() if k != 'imported_sources'}, sort_keys=True), flush=True)
    return receipt['exit_code']


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
SUPP06_MTR_BUILD_PY
printf '%s  %s\n' 88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6 mtr_build.py | sha256sum -c -
cat > run_measured.py <<'SUPP06_RUN_MEASURED_PY'
#!/usr/bin/env python3
"""CL680 P3 runner: run one build as a child process and record what P3 needs.

Records (server clock): start/end ISO time, wall seconds, load average and MemAvailable at start/end, a sample every
30 s (load, child niceness from /proc/<pid>/stat, child VmRSS/VmHWM, child threads), the child's rusage from wait4
(user/system CPU seconds, max RSS), product bytes and file count, exit status, and the number of build processes (1).
The process priority is set by the launcher (ionice -c2 -n7 nice -n 19); the observed values are recorded here.
If the child runs longer than --limit seconds it is terminated (own process only) and recorded as TIMEOUT.
usage: python -B run_measured.py RECORD_DIR PRODUCT_DIR LIMIT_SECONDS -- CMD...
"""
import datetime
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def loadavg():
    return open('/proc/loadavg').read().split()[:3]


def mem_available_kb():
    for line in open('/proc/meminfo'):
        if line.startswith('MemAvailable:'):
            return int(line.split()[1])


def proc_sample(pid):
    s = {}
    try:
        stat = open('/proc/%d/stat' % pid).read()
        fields = stat[stat.rindex(')') + 2:].split()
        s['nice'] = int(fields[16])
        s['threads'] = int(fields[17])
        for line in open('/proc/%d/status' % pid):
            if line.startswith(('VmRSS:', 'VmHWM:')):
                s[line.split(':')[0]] = int(line.split()[1])
    except (FileNotFoundError, ProcessLookupError, ValueError):
        pass
    return s


def tree_size(path):
    total, files = 0, 0
    for d, _, names in os.walk(path):
        for n in names:
            total += os.path.getsize(os.path.join(d, n))
            files += 1
    return total, files


def main(argv):
    rec, product, limit = Path(argv[1]), Path(argv[2]), int(argv[3])
    cmd = argv[argv.index('--') + 1:]
    rec.mkdir()
    r = {'schema': 'cl680-p3-record-v1', 'cmd': cmd, 'limit_seconds': limit, 'build_processes': 1,
         'runner_pid': os.getpid(), 'runner_nice': os.nice(0),
         'ionice_runner': subprocess.run(['ionice', '-p', str(os.getpid())], capture_output=True, text=True).stdout.strip(),
         'env_threads': {k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')},
         'start': now(), 'loadavg_start': loadavg(), 'mem_available_kb_start': mem_available_kb()}
    t0 = time.monotonic()
    out = open(rec / 'child_stdout.txt', 'xb')
    child = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    r['child_pid'] = child.pid
    samples = open(rec / 'samples.jsonl', 'x', encoding='utf-8')
    status, rusage, timed_out, last = None, None, False, -1e9
    while True:
        pid, st, ru = os.wait4(child.pid, os.WNOHANG)
        if pid == child.pid:
            status, rusage = st, ru
            break
        el = time.monotonic() - t0
        if el - last >= 30:
            last = el
            samples.write(json.dumps({'t': now(), 'elapsed': round(el, 1), 'loadavg': loadavg(),
                                      'mem_available_kb': mem_available_kb(), **proc_sample(child.pid)}) + '\n')
            samples.flush()
        if el > limit and not timed_out:
            timed_out = True
            child.send_signal(signal.SIGTERM)
        time.sleep(2)
    samples.close()
    out.close()
    r.update(end=now(), wall_seconds=round(time.monotonic() - t0, 1), loadavg_end=loadavg(),
             mem_available_kb_end=mem_available_kb(), timed_out=timed_out,
             exit_code=os.waitstatus_to_exitcode(status),
             cpu_user_seconds=round(rusage.ru_utime, 2), cpu_system_seconds=round(rusage.ru_stime, 2),
             max_rss_kb=rusage.ru_maxrss)
    r['product_bytes'], r['product_files'] = tree_size(product)
    with open(rec / 'measure.json', 'x', encoding='utf-8') as f:
        json.dump(r, f, indent=1, sort_keys=True)
    print(json.dumps(r, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
SUPP06_RUN_MEASURED_PY
printf '%s  %s\n' 19f78dadd01e527184cde0dee4541c0ec06a4711abc21df2244de0898952ba23 run_measured.py | sha256sum -c -
cat > supp06_build_train.py <<'SUPP06_SUPP06_BUILD_TRAIN_PY'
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
SUPP06_SUPP06_BUILD_TRAIN_PY
printf '%s  %s\n' 6de9f356410739ebab3365decb81c120c12498a186ed3cb4a589d519d9219c8b supp06_build_train.py | sha256sum -c -
cat > supp06_pack_training.py <<'SUPP06_SUPP06_PACK_TRAINING_PY'
"""Pack one bound MTR training product with CL465 whole-field LZF and verify it."""

import hashlib
import json
import pickle
import shutil
import time
from pathlib import Path

import h5py
import numpy as np


def file_sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(4 * 2**20), b''):
            h.update(chunk)
    return h.hexdigest()


def facts(path):
    size = path.stat().st_size
    return {'bytes': size, 'sha256': file_sha(path)}


def put(path, value):
    with path.open('x', encoding='utf-8') as out:
        json.dump(value, out, indent=2, sort_keys=True)
        out.write('\n')


def keys(manifest):
    data = pickle.loads(manifest.read_bytes())
    if not isinstance(data, dict) or not data or any(Path(item['h5_path']).name != '0.h5' for item in data.values()):
        raise ValueError('Unexpected existing training manifest')
    return list(data)


def attrs(src, dest):
    for name, value in src.attrs.items():
        dest.attrs[name] = value


def payload(ds):
    if ds.dtype.hasobject:
        raise ValueError('Variable-length fields require a new digest convention')
    return np.asarray(ds[()], dtype=ds.dtype).reshape(ds.shape)


def record(group, dest=None):
    h = hashlib.sha256()
    for name in sorted(group):
        src = group[name]
        value = payload(src)
        h.update(json.dumps([name, src.dtype.str, src.shape, value.nbytes], separators=(',', ':')).encode('ascii') + b'\n')
        h.update(value.tobytes(order='C'))
        if dest is not None:
            cfg = {'compression': 'lzf', 'chunks': src.shape} if src.shape else {}
            attrs(src, dest.create_dataset(name, data=value, dtype=src.dtype, **cfg))
        elif src.shape and (src.compression != 'lzf' or src.chunks != src.shape):
            raise ValueError('Packed field does not use one whole-array LZF chunk')
    return h.hexdigest()


def pack(raw, target):
    raw, target = Path(raw), Path(target)
    if not h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF) or not target.parent.is_dir():
        raise ValueError('Missing LZF or target parent')
    order = keys(raw / 'file_list.pkl')
    raw_bytes = (raw / '0.h5').stat().st_size
    if shutil.disk_usage(target.parent).free < raw_bytes + 150_000_000_000:
        raise ValueError('Free space cannot accommodate the bound product and reserve')
    start = time.monotonic()
    target.mkdir(mode=0o700)
    proof = target / 'record_digests.jsonl'
    with h5py.File(raw / '0.h5', 'r') as src, h5py.File(target / '0.h5', 'x') as dst, proof.open('x', encoding='utf-8') as out:
        if set(src) != set(order):
            raise ValueError('Raw HDF5 keys diverge from the bound training manifest')
        attrs(src, dst)
        for key in order:
            src_row = src[key]
            dst_row = dst.create_group(key)
            attrs(src_row, dst_row)
            out.write(json.dumps({'record_key': key, 'sha256': record(src_row, dst_row)}, sort_keys=True) + '\n')
    written_seconds = time.monotonic() - start
    with h5py.File(target / '0.h5', 'r') as packed, proof.open(encoding='utf-8') as check:
        if set(packed) != set(order):
            raise ValueError('Packed HDF5 keys diverge from the bound training manifest')
        for key, line in zip(order, check, strict=True):
            observed = json.loads(line)
            if observed != {'record_key': key, 'sha256': record(packed[key])}:
                raise ValueError('Packed row digest differs from the raw training input')
    with (target / 'file_list.pkl').open('xb') as out:
        out.write((raw / 'file_list.pkl').read_bytes())
    result = {'records': len(order), 'raw_h5_bytes': raw_bytes, 'wall_seconds': time.monotonic() - start,
              'write_seconds': written_seconds, 'files': {name: facts(target / name) for name in
              ('0.h5', 'file_list.pkl', 'record_digests.jsonl')}}
    result['verified_wall_seconds'] = time.monotonic() - start
    result['raw_to_lzf_ratio'] = raw_bytes / result['files']['0.h5']['bytes']
    put(target / 'pack_receipt.json', result)
    return result
SUPP06_SUPP06_PACK_TRAINING_PY
printf '%s  %s\n' 34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475 supp06_pack_training.py | sha256sum -c -
cat > build_bindings.json <<'SUPP06_BUILD_BINDINGS_JSON'
{
  "files": {
    "mtr_build.py": "88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6",
    "mtr_read_config.json": "c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b",
    "run_measured.py": "19f78dadd01e527184cde0dee4541c0ec06a4711abc21df2244de0898952ba23",
    "supp06_build_train.py": "6de9f356410739ebab3365decb81c120c12498a186ed3cb4a589d519d9219c8b",
    "supp06_pack_training.py": "34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475"
  },
  "shared": {
    "mode": "FULL",
    "python": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python",
    "unitraj_root": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch",
    "unitraj_source_sha256": {
      "unitraj/configs/method/MTR.yaml": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74",
      "unitraj/datasets/MTR_dataset.py": "4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c",
      "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
      "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
      "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
      "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
    }
  },
  "work": [
    {
      "batch": "train-s02-batch-0002",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/dataset_mapping.pkl",
        "sha256": "5c4b1328e279f62ebcfd9d08c48773dec49ca01c5f24bab2eb2eac32a138ceca"
      },
      "reference_rows": 37292,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/scene_manifest.json",
        "sha256": "934aee9a04e743e9b8cc71d27124c38bd28f00104df66c669783539281027f34"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index",
      "scenes": 3622,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0002-wayformer-full/file_list.pkl",
        "sha256": "e5ce9901a2ed40d901d76f2326801545b2e8c1b2afc57b8948f4511da378cfbc"
      }
    },
    {
      "batch": "train-s02-batch-0003",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/dataset_mapping.pkl",
        "sha256": "4b71f60b75aac4ca767a76a2c77aaaca25d53815498d7e48e68918a56ea5063b"
      },
      "reference_rows": 37194,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/scene_manifest.json",
        "sha256": "e687704a7629ca89be5f83693a9f1efb8487522f0d0621139b2a7cf6b8b4bff1"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index",
      "scenes": 3826,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0003-wayformer-full/file_list.pkl",
        "sha256": "43ecb410480dbd4505684dd45df705229a31c65798c7bc74e9e7db0f976de7ba"
      }
    },
    {
      "batch": "train-s02-batch-0004",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/dataset_mapping.pkl",
        "sha256": "e3987a8f5120ff018a12190b4cdf53d213698fca2d7fe01dfdc2fbae90512f77"
      },
      "reference_rows": 33900,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/scene_manifest.json",
        "sha256": "49458cf7b01a38101e6c37d1749a005c8b664d747e61f630193ce8ca228d8c86"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index",
      "scenes": 3501,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0004-wayformer-full/file_list.pkl",
        "sha256": "bbcc1543a708ca1792d8c6846d70c54672b6907e93251bde8651683ff8670e62"
      }
    },
    {
      "batch": "train-s02-batch-0005",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/dataset_mapping.pkl",
        "sha256": "397819eff386125d7fe48d828dcdb7545af1643b4304e732f90380cff615551a"
      },
      "reference_rows": 34287,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/scene_manifest.json",
        "sha256": "17e7160c0eb661347a7d2f6b565b62b8023a58d838d8d25d3692464b22dfac43"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index",
      "scenes": 3501,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0005-wayformer-full/file_list.pkl",
        "sha256": "2a71e38b4bd2fb7e9c0bd4dd32038edfbd675656e0078fbbafc6f3bb834b436a"
      }
    },
    {
      "batch": "train-s02-batch-0006",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index/dataset_mapping.pkl",
        "sha256": "7d11d015ff87d9ed641a9e188781a3d1d59587a27d3d9e754cb5089b4bfa2829"
      },
      "reference_rows": 41600,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index/scene_manifest.json",
        "sha256": "cef7a10912eccda7b9580532aae17b95a664d9305c873402a0f21ce7f4451360"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index",
      "scenes": 3532,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0006-wayformer-full/file_list.pkl",
        "sha256": "cf8a47f13a9fa9c209fdde946d70efd7c5a7e885b256b51eeaebde0903793e8e"
      }
    },
    {
      "batch": "train-s02-batch-0007",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/dataset_mapping.pkl",
        "sha256": "c72bd2c7f6a87dd2cf468679ef21c19f56878c3c5094894e6ce4c378e7d62a06"
      },
      "reference_rows": 38063,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/scene_manifest.json",
        "sha256": "770be1e55f566bbfe72d86898448ce03f2239f0141f5b72fdf333d89e394e823"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index",
      "scenes": 3605,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0007-wayformer-full/file_list.pkl",
        "sha256": "737fb755f0258d4e9dd8807ddd9bda00f3100e6e56c4f8f209fd29d4c8e4a896"
      }
    },
    {
      "batch": "train-s02-batch-0008",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/dataset_mapping.pkl",
        "sha256": "a668c94ddbc512230d39a450f5f040e196c783ac76c728ce2e53e246cf27d5c7"
      },
      "reference_rows": 33590,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/scene_manifest.json",
        "sha256": "9f7c9ac3b841b36eaf4a6ab271ef5c6ab008cf169e31672e0f9b0d9792203493"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index",
      "scenes": 3617,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0008-wayformer-full/file_list.pkl",
        "sha256": "1f5950d18336575c9c2be69c5bdcf5da8ab14fca04e52ddb8a242a680cba95c6"
      }
    },
    {
      "batch": "train-s02-batch-0009",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/dataset_mapping.pkl",
        "sha256": "5f62545aa8d2ad7aea1ea4148fd0668b0bcb4d2741d6433e52111205d938e222"
      },
      "reference_rows": 35485,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/scene_manifest.json",
        "sha256": "eff5cda38a10bbed1c5cf33951dc659b1bb8b92edfebae41f40e4fd59e530b07"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index",
      "scenes": 3620,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0009-wayformer-full/file_list.pkl",
        "sha256": "3ade6f952f76d95a8aeb12b2a6c886095a082b698a372a94f757fd49c551dde3"
      }
    },
    {
      "batch": "train-s02-batch-0010",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/dataset_mapping.pkl",
        "sha256": "7684dde6ca56fcbf6cb2120f190344970280b853d3d0cdeb2a2ce0ec31c8bea7"
      },
      "reference_rows": 35179,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/scene_manifest.json",
        "sha256": "4bff4b2861785f266cbbe03dd4f65914b9d424be50ee8293966e0b60d7451300"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index",
      "scenes": 3538,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0010-wayformer-full/file_list.pkl",
        "sha256": "3f9efdc8fba3870fa8eb6d5bff9c539edf240a0d0c91f1ed77fde79666e81d57"
      }
    },
    {
      "batch": "train-s02-batch-0011",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/dataset_mapping.pkl",
        "sha256": "48c1b75acb840ab71d6172136fbf98827282f7dc42c5ede647c7929a28f36eb2"
      },
      "reference_rows": 34902,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/scene_manifest.json",
        "sha256": "344294978c84d8ec9092014055edf87aa6b13ec1ffd7973a7d71af9f3ee14dd6"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index",
      "scenes": 3731,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0011-wayformer-full-a3/file_list.pkl",
        "sha256": "35da788887840a2c6fd38cf0b9b9c3f231f8b7d81053e4bd961346c54300776b"
      }
    },
    {
      "batch": "train-s02-batch-0012",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/dataset_mapping.pkl",
        "sha256": "5c7c26763b30774bfd2729839bf34b31964bc344ef6ac29b30c0143e38594f93"
      },
      "reference_rows": 35005,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/scene_manifest.json",
        "sha256": "b9a71bf6aae9c64d3b1645945be1bfea38ade9860143ddbb79bf2f74626d91ef"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index",
      "scenes": 3563,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0012-wayformer-full/file_list.pkl",
        "sha256": "8d317ea19664cb7ccab8ef6d621f8083bed93897bdbf2c21e2130ed5c9cab70b"
      }
    },
    {
      "batch": "train-s02-batch-0013",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/dataset_mapping.pkl",
        "sha256": "fcd45098ca1a2a56e9bf222d946fedb66460c21a5157a9fcb23e599a4ac0b352"
      },
      "reference_rows": 33947,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/scene_manifest.json",
        "sha256": "a81da436d0663274e121b4bfadcb7caded3e600a1c138b55d5460e4179c4bd6b"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index",
      "scenes": 3509,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0013-wayformer-full/file_list.pkl",
        "sha256": "b6b554e3a4d0bd97b7f84d509763b31f0f81c5fa053eb832bce0f598c0974a92"
      }
    },
    {
      "batch": "train-s02-batch-0014",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/dataset_mapping.pkl",
        "sha256": "a729a42b391bcb7b42009727b1850fafc817a49117f2c8668d929dc080ae8045"
      },
      "reference_rows": 35426,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/scene_manifest.json",
        "sha256": "99acf5edc6e391f764d1d6f1fee80026dba91d1312b52a86b779ba3c53f27ba6"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index",
      "scenes": 3744,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0014-wayformer-full/file_list.pkl",
        "sha256": "d05bc7284e61045c75ab47e3d3bbfb71f6854b035979a38d3d38b720171083a4"
      }
    },
    {
      "batch": "train-s02-batch-0015",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/dataset_mapping.pkl",
        "sha256": "3e4edb85a90085aaf4fee483b79a05d2b745b88ca3d399564c8a7211aba0d25b"
      },
      "reference_rows": 43764,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/scene_manifest.json",
        "sha256": "b776a1f4b22e165d46fe39c0391512bf129d46fd64f1038f2068acdfd6a3d033"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index",
      "scenes": 3708,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0015-wayformer-full/file_list.pkl",
        "sha256": "b9b76df76a19460a7c939c612b9741b8752ac805a616b760ee5f44b6b8f9e302"
      }
    },
    {
      "batch": "train-s02-batch-0016",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/dataset_mapping.pkl",
        "sha256": "ca73f7dfef76016c5a06649ccc206d41a54b2d53a1f014e5aded2fe20991f081"
      },
      "reference_rows": 31464,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/scene_manifest.json",
        "sha256": "337fdbd72c2e97236e3c1f565943f7fc08646be7cee0ba2cb32d0fc01804d7ab"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index",
      "scenes": 3605,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0016-wayformer-full/file_list.pkl",
        "sha256": "2db365461a7224384ae8b889323c2384eac35db28627efbec911026a7547132f"
      }
    },
    {
      "batch": "train-s02-batch-0017",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/dataset_mapping.pkl",
        "sha256": "494eb19b80ec88f49233b9a6124dd5f836d2c8cbb03684cf8e1f85dde5de4cfc"
      },
      "reference_rows": 42567,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/scene_manifest.json",
        "sha256": "962ec189d7a3246597f7706b862a377adec006734dc60e103780e83318246f20"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index",
      "scenes": 3782,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0017-wayformer-full/file_list.pkl",
        "sha256": "c2f8c237b2f5beab47c696557ee524145f0e179c719e363d4ec60719eb47f609"
      }
    },
    {
      "batch": "train-s02-batch-0018",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/dataset_mapping.pkl",
        "sha256": "44d9b1174de62419ac9a79235b1d1e6fa0dcc94e3e31d2c2c8898db412f5d7c4"
      },
      "reference_rows": 37754,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/scene_manifest.json",
        "sha256": "6f63846da483371266a80b8969950a700fdee33d236a732d29f140169e505800"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index",
      "scenes": 3502,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0018-wayformer-full/file_list.pkl",
        "sha256": "22fabbb3cc9271361de49f45e303a08f0530eabe75a253d3a8da136eceaec44f"
      }
    },
    {
      "batch": "train-s02-batch-0019",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/dataset_mapping.pkl",
        "sha256": "cb763c7758986f271e604ce33fa5b81de7cfd1bee35422374ead822394005c71"
      },
      "reference_rows": 37185,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/scene_manifest.json",
        "sha256": "5ac4bf42657dd2e06f21f8a501a79c6dcc9f515e32dcaaeb0a6f32db41499dda"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index",
      "scenes": 3538,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0019-wayformer-full/file_list.pkl",
        "sha256": "a6faf005b008f40339fa15f1106ec40bb349ac2cf87df11084625c29815c43e2"
      }
    },
    {
      "batch": "train-s02-batch-0020",
      "dataset_mapping": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/dataset_mapping.pkl",
        "sha256": "eeae3b0d1e047b33b675899efa79a847039158730291983ffa4c8e3fc640c687"
      },
      "reference_rows": 31456,
      "scene_manifest": {
        "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/scene_manifest.json",
        "sha256": "4d226ea8b9875935a51d09044fa453e84a63339d3a3385a36658483f96b9ed16"
      },
      "scene_root": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index",
      "scenes": 2689,
      "wayformer": {
        "path": "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0020-wayformer-full/file_list.pkl",
        "sha256": "0a3ee0be579479a6972145a7e6ad1c48e8528f662cb027e038f460440711b93c"
      }
    }
  ]
}
SUPP06_BUILD_BINDINGS_JSON
printf '%s  %s\n' 12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036 build_bindings.json | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache"
ulimit -v 16777216
setsid nohup timeout 160h ionice -c3 nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp06_build_train.py nuplan 12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036 > build.log 2>&1 < /dev/null &
printf '%s\n' "$!" > build.pid
printf 'SUPP06_BUILD_LAUNCH_REQUESTED %s %s\n' "$!" 'nuplan'
date -Ins
