set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
test ! -e /home/thsxw/cl722_supp06_20261129
mkdir -m 700 /home/thsxw/cl722_supp06_20261129
cd /home/thsxw/cl722_supp06_20261129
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
      "identity_rows": 4722,
      "scenes": 472,
      "shard": "00008"
    },
    {
      "identity_rows": 4948,
      "scenes": 500,
      "shard": "00020"
    },
    {
      "identity_rows": 4562,
      "scenes": 435,
      "shard": "00024"
    },
    {
      "identity_rows": 4750,
      "scenes": 477,
      "shard": "00031"
    },
    {
      "identity_rows": 4865,
      "scenes": 474,
      "shard": "00033"
    },
    {
      "identity_rows": 5081,
      "scenes": 510,
      "shard": "00041"
    },
    {
      "identity_rows": 4510,
      "scenes": 448,
      "shard": "00065"
    },
    {
      "identity_rows": 4869,
      "scenes": 502,
      "shard": "00073"
    },
    {
      "identity_rows": 5101,
      "scenes": 518,
      "shard": "00079"
    },
    {
      "identity_rows": 5009,
      "scenes": 484,
      "shard": "00082"
    },
    {
      "identity_rows": 5052,
      "scenes": 506,
      "shard": "00124"
    },
    {
      "identity_rows": 5373,
      "scenes": 520,
      "shard": "00128"
    },
    {
      "identity_rows": 4763,
      "scenes": 486,
      "shard": "00129"
    },
    {
      "identity_rows": 5000,
      "scenes": 474,
      "shard": "00139"
    },
    {
      "identity_rows": 5098,
      "scenes": 512,
      "shard": "00144"
    },
    {
      "identity_rows": 4404,
      "scenes": 470,
      "shard": "00168"
    },
    {
      "identity_rows": 5027,
      "scenes": 498,
      "shard": "00180"
    },
    {
      "identity_rows": 5030,
      "scenes": 492,
      "shard": "00196"
    },
    {
      "identity_rows": 4998,
      "scenes": 490,
      "shard": "00198"
    },
    {
      "identity_rows": 5161,
      "scenes": 502,
      "shard": "00218"
    },
    {
      "identity_rows": 5413,
      "scenes": 508,
      "shard": "00219"
    },
    {
      "identity_rows": 4731,
      "scenes": 476,
      "shard": "00225"
    },
    {
      "identity_rows": 5164,
      "scenes": 489,
      "shard": "00239"
    },
    {
      "identity_rows": 5137,
      "scenes": 498,
      "shard": "00250"
    },
    {
      "identity_rows": 4788,
      "scenes": 478,
      "shard": "00256"
    },
    {
      "identity_rows": 4699,
      "scenes": 463,
      "shard": "00268"
    },
    {
      "identity_rows": 5143,
      "scenes": 516,
      "shard": "00276"
    },
    {
      "identity_rows": 4980,
      "scenes": 481,
      "shard": "00279"
    },
    {
      "identity_rows": 4908,
      "scenes": 467,
      "shard": "00293"
    },
    {
      "identity_rows": 4744,
      "scenes": 462,
      "shard": "00300"
    },
    {
      "identity_rows": 4984,
      "scenes": 495,
      "shard": "00302"
    },
    {
      "identity_rows": 4645,
      "scenes": 457,
      "shard": "00309"
    },
    {
      "identity_rows": 5038,
      "scenes": 499,
      "shard": "00348"
    },
    {
      "identity_rows": 5194,
      "scenes": 509,
      "shard": "00351"
    },
    {
      "identity_rows": 4278,
      "scenes": 432,
      "shard": "00356"
    },
    {
      "identity_rows": 4800,
      "scenes": 483,
      "shard": "00378"
    },
    {
      "identity_rows": 4820,
      "scenes": 480,
      "shard": "00390"
    },
    {
      "identity_rows": 4688,
      "scenes": 474,
      "shard": "00417"
    },
    {
      "identity_rows": 4953,
      "scenes": 489,
      "shard": "00436"
    },
    {
      "identity_rows": 5013,
      "scenes": 511,
      "shard": "00444"
    },
    {
      "identity_rows": 4821,
      "scenes": 480,
      "shard": "00451"
    },
    {
      "identity_rows": 4943,
      "scenes": 498,
      "shard": "00458"
    },
    {
      "identity_rows": 4799,
      "scenes": 486,
      "shard": "00476"
    },
    {
      "identity_rows": 4909,
      "scenes": 496,
      "shard": "00530"
    },
    {
      "identity_rows": 4853,
      "scenes": 468,
      "shard": "00532"
    },
    {
      "identity_rows": 4492,
      "scenes": 452,
      "shard": "00534"
    },
    {
      "identity_rows": 4899,
      "scenes": 485,
      "shard": "00537"
    },
    {
      "identity_rows": 4448,
      "scenes": 455,
      "shard": "00541"
    },
    {
      "identity_rows": 4953,
      "scenes": 480,
      "shard": "00558"
    },
    {
      "identity_rows": 4872,
      "scenes": 477,
      "shard": "00570"
    },
    {
      "identity_rows": 4749,
      "scenes": 463,
      "shard": "00573"
    },
    {
      "identity_rows": 5351,
      "scenes": 531,
      "shard": "00578"
    },
    {
      "identity_rows": 4748,
      "scenes": 488,
      "shard": "00590"
    },
    {
      "identity_rows": 5198,
      "scenes": 521,
      "shard": "00598"
    },
    {
      "identity_rows": 5011,
      "scenes": 501,
      "shard": "00603"
    },
    {
      "identity_rows": 4470,
      "scenes": 459,
      "shard": "00604"
    },
    {
      "identity_rows": 4756,
      "scenes": 495,
      "shard": "00635"
    },
    {
      "identity_rows": 4652,
      "scenes": 476,
      "shard": "00644"
    },
    {
      "identity_rows": 4578,
      "scenes": 467,
      "shard": "00651"
    },
    {
      "identity_rows": 4471,
      "scenes": 469,
      "shard": "00658"
    },
    {
      "identity_rows": 4742,
      "scenes": 489,
      "shard": "00682"
    },
    {
      "identity_rows": 4875,
      "scenes": 488,
      "shard": "00688"
    },
    {
      "identity_rows": 5156,
      "scenes": 495,
      "shard": "00706"
    },
    {
      "identity_rows": 4444,
      "scenes": 444,
      "shard": "00720"
    },
    {
      "identity_rows": 4731,
      "scenes": 481,
      "shard": "00736"
    },
    {
      "identity_rows": 4829,
      "scenes": 481,
      "shard": "00739"
    },
    {
      "identity_rows": 4942,
      "scenes": 510,
      "shard": "00743"
    },
    {
      "identity_rows": 4799,
      "scenes": 487,
      "shard": "00751"
    },
    {
      "identity_rows": 4805,
      "scenes": 449,
      "shard": "00753"
    },
    {
      "identity_rows": 4577,
      "scenes": 461,
      "shard": "00779"
    },
    {
      "identity_rows": 5177,
      "scenes": 497,
      "shard": "00780"
    },
    {
      "identity_rows": 5286,
      "scenes": 511,
      "shard": "00789"
    },
    {
      "identity_rows": 4623,
      "scenes": 474,
      "shard": "00795"
    },
    {
      "identity_rows": 4798,
      "scenes": 489,
      "shard": "00800"
    },
    {
      "identity_rows": 4669,
      "scenes": 471,
      "shard": "00821"
    },
    {
      "identity_rows": 5107,
      "scenes": 492,
      "shard": "00829"
    },
    {
      "identity_rows": 4465,
      "scenes": 466,
      "shard": "00844"
    },
    {
      "identity_rows": 4551,
      "scenes": 476,
      "shard": "00849"
    },
    {
      "identity_rows": 4997,
      "scenes": 494,
      "shard": "00854"
    },
    {
      "identity_rows": 4803,
      "scenes": 518,
      "shard": "00859"
    },
    {
      "identity_rows": 4708,
      "scenes": 471,
      "shard": "00874"
    },
    {
      "identity_rows": 4763,
      "scenes": 471,
      "shard": "00883"
    },
    {
      "identity_rows": 4193,
      "scenes": 414,
      "shard": "00885"
    },
    {
      "identity_rows": 4996,
      "scenes": 503,
      "shard": "00887"
    },
    {
      "identity_rows": 4816,
      "scenes": 473,
      "shard": "00894"
    },
    {
      "identity_rows": 5125,
      "scenes": 525,
      "shard": "00900"
    },
    {
      "identity_rows": 4638,
      "scenes": 464,
      "shard": "00904"
    },
    {
      "identity_rows": 5072,
      "scenes": 482,
      "shard": "00906"
    },
    {
      "identity_rows": 4858,
      "scenes": 493,
      "shard": "00910"
    },
    {
      "identity_rows": 4853,
      "scenes": 455,
      "shard": "00926"
    },
    {
      "identity_rows": 5191,
      "scenes": 500,
      "shard": "00931"
    },
    {
      "identity_rows": 4930,
      "scenes": 482,
      "shard": "00939"
    },
    {
      "identity_rows": 5129,
      "scenes": 495,
      "shard": "00953"
    },
    {
      "identity_rows": 4883,
      "scenes": 498,
      "shard": "00959"
    },
    {
      "identity_rows": 5221,
      "scenes": 521,
      "shard": "00960"
    },
    {
      "identity_rows": 4920,
      "scenes": 499,
      "shard": "00970"
    },
    {
      "identity_rows": 4793,
      "scenes": 469,
      "shard": "00975"
    },
    {
      "identity_rows": 4481,
      "scenes": 433,
      "shard": "00980"
    },
    {
      "identity_rows": 4786,
      "scenes": 467,
      "shard": "00987"
    },
    {
      "identity_rows": 5336,
      "scenes": 507,
      "shard": "00994"
    }
  ]
}
SUPP06_BUILD_BINDINGS_JSON
printf '%s  %s\n' 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f build_bindings.json | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache"
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
ulimit -v 16777216
setsid nohup timeout 160h ionice -c3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp06_build_train.py womd 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f > build.log 2>&1 < /dev/null &
printf '%s\n' "$!" > build.pid
printf 'SUPP06_BUILD_LAUNCH_REQUESTED %s %s\n' "$!" 'womd'
date -Ins
