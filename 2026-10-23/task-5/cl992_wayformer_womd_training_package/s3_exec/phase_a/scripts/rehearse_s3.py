#!/usr/bin/env python3
"""CL992-S3 phase A: stand-in rehearsal of every acceptance check that can run on the PC.

Each case below is written before the run with its plan row, its kind (must-pass / must-fail / info) and, for a
must-fail, the single field it violates and the category of the injected fault.  The driver builds the stand-ins under
s3_exec/phase_a/rehearsal/ (which must not exist yet), runs each check as `python -I -B s3checks.py ...`, and records
rc and output.  A must-pass case is satisfied by rc 0, a must-fail case by rc 3 (the check detected the violation).
Run:  python -I -B rehearse_s3.py <phase_a dir> <path of Git bash.exe>
"""
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

PA = Path(sys.argv[1]).resolve()
BASH = sys.argv[2]
SC = PA / 'scripts' / 's3checks.py'
RH = PA / 'rehearsal'
OUTD = PA / 'records' / 'rehearsal_out'
RH.mkdir(exist_ok=False)
OUTD.mkdir(exist_ok=False)
results = []

# id, row, kind, injected field / category (written before the run)
CASES = [
    ('P1-pass', 'P1', 'must-pass', '-'),
    ('P1-fail-serial', 'P1', 'must-fail', 'one serial changed in a copy of the shard list / input identity'),
    ('P1-fail-rawbyte', 'P1', 'must-fail', 'one raw file has one byte changed / input content'),
    ('P2agg-pass', 'P2', 'must-pass', '-'),
    ('P2agg-fail-size', 'P2', 'must-fail', 'one byte appended to one sd_*.pkl / conversion source content'),
    ('P2agg-fail-identity', 'P2', 'must-fail', 'one raw_identity.jsonl row altered / conversion record'),
    ('P2agg-info-blindspot', 'P2', 'info (expected rc 0)', 'same-size byte flip inside one sd_*.pkl: the substitute cannot see it'),
    ('P3-pass', 'P3', 'must-pass', '-'),
    ('P3-fail-hashseed', 'P3', 'must-fail', 'receipt shows PYTHONHASHSEED unset / environment'),
    ('P3-fail-byte', 'P3', 'must-fail', 'one byte of one reconverted sd_*.pkl differs / conversion determinism'),
    ('P4-relay-standin', 'P4', 'producer run (expected DONE_RELAY)', '-'),
    ('P4-pass', 'P4', 'must-pass', '-'),
    ('P4-fail-trunc', 'P4', 'must-fail', 'one relayed file truncated by one byte / relay integrity'),
    ('P5-pass', 'P5', 'must-pass', '-'),
    ('P5-fail-roads', 'P5', 'must-fail', 'max_num_roads left at 256 / writer config'),
    ('P5-fail-pastlen', 'P5', 'must-fail', 'past_len changed to 22 / writer config'),
    ('P6loc-pass', 'P6', 'must-pass', '-'),
    ('P6loc-fail-moved', 'P6', 'must-fail', 'one line inserted at the top of common_utils.py / moved location'),
    ('P6-pass', 'P6', 'must-pass', '-'),
    ('P6-fail-third', 'P6', 'must-fail', 'injected ValueError not of the two classes / skip rule'),
    ('P6-fail-filter', 'P6', 'must-fail', 'trajectory_filter counted 6 times for 5 scenes / target rule'),
    ('P7-pass', 'P7', 'must-pass', '-'),
    ('P7-fail-swap', 'P7', 'must-fail', 'two file_list.pkl entries swapped / write determinism'),
    ('P8-pass', 'P8', 'must-pass', '-'),
    ('P8-fail-swap', 'P8', 'must-fail', 'one target swapped in one root, counts unchanged / identity'),
    ('P8-fail-dup', 'P8', 'must-fail', 'one identity duplicated / multiplicity'),
    ('P8-fail-unmappable', 'P8', 'must-fail', 'one record without scenario_id / mappability'),
    ('P9-pass', 'P9', 'must-pass', '-'),
    ('P9-fail-element', 'P9', 'must-fail', 'one array element changed / lossless repack'),
    ('P9-fail-dtype', 'P9', 'must-fail', 'one field float32 -> float64 with equal values / dtype'),
    ('P9-fail-swap', 'P9', 'must-fail', 'two lzf file_list.pkl entries swapped / record order'),
    ('P10-pass', 'P10', 'must-pass', '-'),
    ('P10-fail-omit', 'P10', 'must-fail', 'last root omitted from the read / missing root'),
    ('P10-fail-raw', 'P10', 'must-fail', 'one root list points at the raw cache / input path'),
    ('P11-guard-pass', 'P11', 'must-pass', '-'),
    ('P11-guard-fail', 'P11', 'must-fail', 'guard configured so that the stand-in outside write is allowed / isolation'),
    ('P11-meta-pass', 'P11', 'must-pass', '-'),
    ('P11-meta-fail', 'P11', 'must-fail', 'a file added to a protected stand-in tree / no write outside write paths'),
    ('P12-pass', 'P12', 'must-pass', '-'),
    ('P12-fail-noline', 'P12', 'must-fail', 'reading below the /tmp3 line followed by CONTINUE / disk line'),
    ('P12-fail-nobase', 'P12', 'must-fail', 'no throttle baseline but CONTINUE / throttle rule'),
    ('P13-pass', 'P13', 'must-pass', '-'),
    ('P13-fail-total', 'P13', 'must-fail', 'reported total = per-root sum + 1 / counts'),
    ('X1-pass', 'X1', 'must-pass', '-'),
    ('X1-fail-pycache', 'X1', 'must-fail', '__pycache__ written into the stand-in bound tree / bound tree unchanged'),
    ('X2-pass', 'X2', 'must-pass', '-'),
    ('X2-fail-writable', 'X2', 'must-fail', 'one input file left writable / input pinning'),
    ('X3-pass', 'X3', 'must-pass', '-'),
    ('X3-fail-partial', 'X3', 'must-fail', 'a root with 0.h5 but no DONE.json / resume integrity'),
]
KIND = {c[0]: c for c in CASES}
print('CASES (written before the run):')
for c in CASES:
    print('  %-22s %-4s %-36s %s' % c)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(case, args, env_extra=None, want=None):
    env = dict(os.environ)
    env['PYTHONIOENCODING'] = 'utf-8'
    env.update(env_extra or {})
    cmd = [sys.executable, '-I', '-B', str(SC)] + [str(x) for x in args]
    p = subprocess.run(cmd, capture_output=True, text=True, env=env, encoding='utf-8')
    kind = KIND[case][2]
    if want is None:
        want = 0 if kind.startswith('must-pass') or kind.startswith('info') else 3
    ok = p.returncode == want
    (OUTD / (case + '.txt')).write_text('$ ' + ' '.join(cmd[3:]) + '\n' + p.stdout + p.stderr + '\nrc=%d\n' % p.returncode, encoding='utf-8')
    results.append((case, KIND[case][1], kind, p.returncode, want, 'SATISFIED' if ok else 'NOT SATISFIED'))
    print('%-22s rc=%d want=%d %s' % (case, p.returncode, want, 'SATISFIED' if ok else 'NOT SATISFIED'))
    if not ok:
        print(p.stdout[-3000:], p.stderr[-3000:])


def wbytes(p, b):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)


def wjson(p, o):
    wbytes(p, json.dumps(o, indent=1).encode())


def copytree(a, b):
    shutil.copytree(a, b)


# ---------------------------------------------------------------- P1
d = RH / 'p1'
wbytes(d / 'TRAIN_SHARDS.txt', b'# stand-in\n00008\n00020\n00024\n')
for s in ('00008', '00020', '00024'):
    wbytes(d / 'raw' / ('training.tfrecord-%s-of-01000' % s), ('raw ' + s).encode() * 1000)
wbytes(d / 'raw' / 'SHA256SUMS.txt', ''.join('%s  training.tfrecord-%s-of-01000\n' % (sha(d / 'raw' / ('training.tfrecord-%s-of-01000' % s)), s) for s in ('00008', '00020', '00024')).encode())
LSHA, RSHA = sha(d / 'TRAIN_SHARDS.txt'), sha(d / 'raw' / 'SHA256SUMS.txt')
base = ['p1', '--shard-list', d / 'TRAIN_SHARDS.txt', '--shard-list-sha', LSHA, '--raw-list', d / 'raw' / 'SHA256SUMS.txt', '--raw-list-sha', RSHA, '--raw-dir', d / 'raw', '--expect-n', 3]
run('P1-pass', base)
wbytes(d / 'TRAIN_SHARDS_altered.txt', b'# stand-in\n00008\n00021\n00024\n')
run('P1-fail-serial', ['p1', '--shard-list', d / 'TRAIN_SHARDS_altered.txt'] + base[3:])
copytree(d / 'raw', d / 'raw_bad')
b = bytearray((d / 'raw_bad' / 'training.tfrecord-00020-of-01000').read_bytes()); b[10] ^= 1
wbytes(d / 'raw_bad' / 'training.tfrecord-00020-of-01000', bytes(b))
run('P1-fail-rawbyte', base[:7] + ['--raw-list-sha', RSHA, '--raw-dir', d / 'raw_bad', '--expect-n', 3])

# ---------------------------------------------------------------- P2agg
d = RH / 'p2'
PREF = '/mnt/evo/thsxw/womd_train/converted_v2'


def make_converted(root, shard, nscen=3, prefix=PREF):
    out = root / shard
    rows = []
    for i in range(nscen):
        name = 'sd_waymo_v1.1_%s%02d.pkl' % (shard, i)
        wbytes(out / name, pickle.dumps({'scene': shard, 'i': i, 'x': list(range(50 + i))}, protocol=4))
        rows.append(json.dumps({'scenario_id': '%s%02d' % (shard, i), 'converted_file': '%s/%s/%s' % (prefix, shard, name)}))
    wbytes(out / 'raw_identity.jsonl', ('\n'.join(rows) + '\n').encode())
    wbytes(out / 'conversion_failures.jsonl', b'')
    wbytes(out / 'dataset_summary.pkl', pickle.dumps({'n': nscen, 'shard': shard}, protocol=4))
    wbytes(out / 'dataset_mapping.pkl', pickle.dumps({'m': shard}, protocol=4))
    files = [p for p in out.iterdir() if p.is_file()]
    stats = dict(shard=int(shard), scenarios=nscen, converted=nscen, failures=0,
                 output_bytes=sum(p.stat().st_size for p in files),
                 scenario_pickle_bytes=sum(p.stat().st_size for p in files if p.name.startswith('sd_')),
                 raw_identity_sha256=sha(out / 'raw_identity.jsonl'), elapsed_seconds=1.5, stop=False)
    wjson(out / 'conversion_stats.json', stats)
    return stats


agg = {'shards': []}
for s in ('00008', '00020'):
    agg['shards'].append({'shard': s, 'conversion': make_converted(d / 'conv', s)})
wjson(d / 'final_aggregate.json', agg)
wbytes(d / 'TRAIN_SHARDS.txt', b'# stand-in\n00008\n00020\n')
p2 = ['p2agg', '--aggregate', d / 'final_aggregate.json', '--shard-list', d / 'TRAIN_SHARDS.txt', '--recorded-prefix', PREF]
run('P2agg-pass', p2 + ['--converted-root', d / 'conv'])
copytree(d / 'conv', d / 'conv_size')
f = d / 'conv_size' / '00020' / 'sd_waymo_v1.1_0002001.pkl'; wbytes(f, f.read_bytes() + b'\0')
run('P2agg-fail-size', p2 + ['--converted-root', d / 'conv_size'])
copytree(d / 'conv', d / 'conv_id')
f = d / 'conv_id' / '00008' / 'raw_identity.jsonl'; wbytes(f, f.read_bytes().replace(b'0000801', b'0000899'))
run('P2agg-fail-identity', p2 + ['--converted-root', d / 'conv_id'])
copytree(d / 'conv', d / 'conv_flip')
f = d / 'conv_flip' / '00008' / 'sd_waymo_v1.1_0000800.pkl'; b = bytearray(f.read_bytes()); b[-5] ^= 1; wbytes(f, bytes(b))
run('P2agg-info-blindspot', p2 + ['--converted-root', d / 'conv_flip'])

# ---------------------------------------------------------------- P3
d = RH / 'p3'
CPREF = '/mnt/evo/thsxw/womd_train/cl992_s3/reconvert'
ref_stats = make_converted(d / 'ref', '00008', 4)
cand_stats = make_converted(d / 'cand', '00008', 4, prefix=CPREF)
cs = json.loads((d / 'cand' / '00008' / 'conversion_stats.json').read_text())
cs['elapsed_seconds'] = 2.25
wjson(d / 'cand' / '00008' / 'conversion_stats.json', cs)
rcpt = dict(PYTHONHASHSEED='0', CUDA_VISIBLE_DEVICES='', PYTHONPATH='', interpreter='/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python', tool_sha256='a' * 64, exit_code=0)
wjson(d / 'receipt.json', rcpt)
wjson(d / 'receipt_nohash.json', dict(rcpt, PYTHONHASHSEED='<unset>'))
p3 = ['p3', '--reference', d / 'ref' / '00008', '--reference-prefix', PREF + '/00008', '--candidate-prefix', CPREF + '/00008',
      '--expect-scenes', 4, '--expect-interpreter', rcpt['interpreter'], '--expect-tool-sha', 'a' * 64]
run('P3-pass', p3 + ['--candidate', d / 'cand' / '00008', '--receipt', d / 'receipt.json'])
run('P3-fail-hashseed', p3 + ['--candidate', d / 'cand' / '00008', '--receipt', d / 'receipt_nohash.json'])
copytree(d / 'cand', d / 'cand_byte')
f = d / 'cand_byte' / '00008' / 'sd_waymo_v1.1_0000802.pkl'; b = bytearray(f.read_bytes()); b[-5] ^= 1; wbytes(f, bytes(b))
run('P3-fail-byte', p3 + ['--candidate', d / 'cand_byte' / '00008', '--receipt', d / 'receipt.json'])

# ---------------------------------------------------------------- P4 (relay stand-in + manifest)
d = RH / 'p4'
for s in ('00008', '00020'):
    make_converted(d / 'src', s, 3)
(d / 'dst').mkdir(parents=True)
wbytes(d / 'list.txt', b'# stand-in\n00008\n00020\n')
env = dict(os.environ, S3_STANDIN='1', SRC_PARENT=(d / 'src').as_posix(), DST_PARENT=(d / 'dst').as_posix(), S3_RETRY_SLEEP='1')
p = subprocess.run([BASH, (PA / 'scripts' / 's3_relay.sh').as_posix(), (d / 'list.txt').as_posix(), (d / 'ledger').as_posix()],
                   capture_output=True, text=True, env=env)
okrelay = p.returncode == 0 and 'DONE_RELAY' in p.stdout
(OUTD / 'P4-relay-standin.txt').write_text(p.stdout + p.stderr + '\nrc=%d\n' % p.returncode, encoding='utf-8')
results.append(('P4-relay-standin', 'P4', 'producer run', p.returncode, 0, 'SATISFIED' if okrelay else 'NOT SATISFIED'))
print('%-22s rc=%d %s' % ('P4-relay-standin', p.returncode, 'SATISFIED' if okrelay else 'NOT SATISFIED'))
for s in ('00008', '00020'):
    subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmanifest', '--root', str(d / 'src' / s), '--out', str(d / ('%s.sha256' % s))], check=True, capture_output=True)
run('P4-pass', ['manifest', '--row', 'P4', '--manifest', d / '00020.sha256', '--root', d / 'dst' / '00020', '--manifest-sha', sha(d / '00020.sha256')])
f = d / 'dst' / '00008' / 'raw_identity.jsonl'; wbytes(f, f.read_bytes()[:-1])
run('P4-fail-trunc', ['manifest', '--row', 'P4', '--manifest', d / '00008.sha256', '--root', d / 'dst' / '00008', '--manifest-sha', sha(d / '00008.sha256')])

# ---------------------------------------------------------------- P5
d = RH / 'p5'
prep = {'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1, 'only_train_on_ego': False, 'object_type': ['VEHICLE'],
        'line_type': ['lane', 'road_edge'], 'masked_attributes': ['z_axis', 'size'], 'center_offset_of_map': [30.0, 0.0],
        'map_range': 100, 'manually_split_lane': False, 'point_sampled_interval': 1, 'num_points_each_polyline': 20,
        'vector_break_dist_thresh': 1.0}
wf_base_res = dict(prep, exp_name='nuplan-s20261008', cache_path='/tmp3/x', train_data_path=['/n/0001', '/n/0002'], max_data_num=[10, 10],
                   starting_frame=[0, 0], max_num_agents=32, max_num_roads=384, max_points_per_lane=30, model_name='wayformer',
                   method={'model_name': 'wayformer', 'hidden_size': 256, 'max_epochs': 150}, hidden_size=256, max_epochs=150, seed=20261008)
wf_new_res = dict(wf_base_res, exp_name='womd-s3', cache_path='/tmp3/thsxw_wf/womd_v1', train_data_path=['/w/00008'], max_data_num=[1000000000], starting_frame=[0])
cl211_res = dict(prep, exp_name='cl206-training-00008-pilot', cache_path='/mnt/evo/thsxw/womd_train', train_data_path=['/mnt/evo/c/00008'],
                 max_data_num=[1000000000], starting_frame=[0], max_num_agents=15, max_num_roads=256, max_points_per_lane=20, model_name='autobot',
                 method={'model_name': 'autobot', 'hidden_size': 128, 'max_epochs': 100}, hidden_size=128, max_epochs=100, seed=20261008)
base_raw = {'fields': {k: {'value': v} for k, v in dict(cache_path='/tmp3/r', exp_name='n', h5_path_map={'a': 'b'}, output_dir='/o', run_identity='n',
                                                          train_roots=[1, 2], write_domain='/w', max_epochs=150, seed=20261008).items()}}
new_raw = {'fields': {k: {'value': v} for k, v in dict(cache_path='/tmp3/thsxw_wf/womd_v1', exp_name='womd-s3', h5_path_map=None, output_dir='/tmp3/thsxw_wf/womd_v1/o',
                                                         run_identity='womd-s3', train_roots=[3], write_domain='/tmp3/thsxw_wf/womd_v1', max_epochs=150, seed=20261008).items()}}
wjson(d / 'base_raw.json', base_raw); wjson(d / 'new_raw.json', new_raw)
wjson(d / 'base_res.json', wf_base_res); wjson(d / 'new_res.json', wf_new_res); wjson(d / 'cl211_res.json', cl211_res)
wbytes(d / 'prep_keys.txt', ('\n'.join(sorted(prep) + ['max_num_agents', 'max_num_roads', 'max_points_per_lane', 'method.model_name', 'starting_frame']) + '\n').encode())
wjson(d / 'new_res_roads.json', dict(wf_new_res, max_num_roads=256))
wjson(d / 'new_res_past.json', dict(wf_new_res, past_len=22))
p5 = ['p5', '--base-raw', d / 'base_raw.json', '--new-raw', d / 'new_raw.json', '--base-resolved', d / 'base_res.json', '--cl211-resolved', d / 'cl211_res.json', '--prep-keys', d / 'prep_keys.txt']
run('P5-pass', p5 + ['--new-resolved', d / 'new_res.json'])
run('P5-fail-roads', p5 + ['--new-resolved', d / 'new_res_roads.json'])
run('P5-fail-pastlen', p5 + ['--new-resolved', d / 'new_res_past.json'])

# ---------------------------------------------------------------- P6
d = RH / 'p6'
cu = ['# stand-in common_utils'] + ['x = %d' % i for i in range(2, 190)]
cu += ['def find_true_segments(mask):', '    indices = []', '    a = 1', '    b = 2', '    c = 3', '    d = 4', '    e = 5',
       '    segments = [list(range(indices[i], indices[i + 1])) for i in range(len(indices) - 1) if mask[indices[i]]]', '    return segments']
cu += ['y = %d' % i for i in range(len(cu) + 1, 345)] + ['def get_kalman_difficulty(output):', '    r = []', '    s = 0', '    t = 1', '    for data_sample in output:', '        r.append(data_sample)', '    return r']
assert cu[196].strip().startswith('segments') and cu[348].strip().startswith('for data_sample'), (cu[196], cu[348])
wbytes(d / 'common_utils.py', ('\n'.join(cu) + '\n').encode())
bd = ['# stand-in base_dataset'] + ['z = %d' % i for i in range(2, 111)] + ['    def process_data_chunk(self, worker_index):'] + ['        w = %d' % i for i in range(112, 124)]
bd += ['        try:', '            output = self.preprocess(i)'] + ['            v = %d' % i for i in range(126, 131)]
bd += ['        except Exception as e:', "            print('Warning: {} in {}'.format(e, file_name))", '            output = None', '        k = 0', '        if output is None: continue', '        return 1']
assert bd[123].strip() == 'try:' and bd[131].strip().startswith('print(') and bd[134].strip() == 'if output is None: continue', (bd[123], bd[131], bd[134])
wbytes(d / 'base_dataset.py', ('\n'.join(bd) + '\n').encode())
wbytes(d / 'moved' / 'common_utils.py', ('# inserted line\n' + '\n'.join(cu) + '\n').encode())
loc = ['locations', '--base-dataset', d / 'base_dataset.py', '--base-dataset-sha', sha(d / 'base_dataset.py'), '--common-utils-sha', sha(d / 'common_utils.py')]
run('P6loc-pass', loc + ['--common-utils', d / 'common_utils.py'])
run('P6loc-fail-moved', loc + ['--common-utils', d / 'moved' / 'common_utils.py'])
UR = '/stand/in/UniTraj'
CUF = UR + '/unitraj/datasets/common_utils.py'
exc_ok = dict(type='IndexError', message='index 0 is out of bounds for axis 0 with size 0',
              location=[dict(file=UR + '/unitraj/datasets/base_dataset.py', line=125, function='process_data_chunk'),
                        dict(file=CUF, line=197, function='find_true_segments'), dict(file=CUF, line=197, function='<listcomp>')])
rec = dict(scenes=5, trajectory_filter_calls=5, scene_reads=5, exceptions=[exc_ok], skipped=1, successful_scenes=4, records=17, records_from_scenes=17)
wjson(d / 'receipt.json', rec)
wjson(d / 'receipt_third.json', dict(rec, exceptions=[exc_ok, dict(type='ValueError', message='injected', location=[dict(file=CUF, line=10, function='f')])], skipped=2, successful_scenes=3))
wjson(d / 'receipt_filter.json', dict(rec, trajectory_filter_calls=6))
run('P6-pass', ['p6', '--receipt', d / 'receipt.json', '--unitraj-root', UR])
run('P6-fail-third', ['p6', '--receipt', d / 'receipt_third.json', '--unitraj-root', UR])
run('P6-fail-filter', ['p6', '--receipt', d / 'receipt_filter.json', '--unitraj-root', UR])

# ---------------------------------------------------------------- P7
d = RH / 'p7'


def file_list(root, keys):
    return {k: {'h5_path': '%s/0.h5' % root, 'kalman_difficulty': np.array([1.0, 2.0, -1.0]), 'trajectory_type': 1} for k in keys}


keys = ['womd_training_00008_sample-0-%d-%d' % (i, j) for i in range(3) for j in range(2)]
for name in ('a', 'b'):
    wbytes(d / name / '0.h5', b'H5 stand-in bytes' * 100)
    wbytes(d / name / 'file_list.pkl', pickle.dumps(file_list('/tmp3/thsxw_wf/womd_v1/rehearse_%s/training-00008' % name, keys), protocol=pickle.HIGHEST_PROTOCOL))
sw = keys[:]; sw[1], sw[2] = sw[2], sw[1]
wbytes(d / 'c' / '0.h5', b'H5 stand-in bytes' * 100)
wbytes(d / 'c' / 'file_list.pkl', pickle.dumps(file_list('/tmp3/thsxw_wf/womd_v1/rehearse_c/training-00008', sw), protocol=pickle.HIGHEST_PROTOCOL))
pa = ['p7', '--root-a', d / 'a', '--prefix-a', '/tmp3/thsxw_wf/womd_v1/rehearse_a/training-00008']
run('P7-pass', pa + ['--root-b', d / 'b', '--prefix-b', '/tmp3/thsxw_wf/womd_v1/rehearse_b/training-00008'])
run('P7-fail-swap', pa + ['--root-b', d / 'c', '--prefix-b', '/tmp3/thsxw_wf/womd_v1/rehearse_c/training-00008'])

# ---------------------------------------------------------------- P8
d = RH / 'p8'
ab, wf, ref = [], [], []
for rt in ('training-00008', 'training-00020'):
    for sc in range(3):
        for ob in ('0', '1', '7'):
            k = 'womd_training_%s_sample-0-%d-%s' % (rt[-5:], sc, ob)
            ref.append(dict(artifact_sha256='x', h5_name='0.h5', record_key=k, root_id=rt))
            ab.append(dict(root_id=rt, record_key=k, scenario_id='%s_scen%d' % (rt, sc), center_objects_id=ob))
            wf.append(dict(root_id=rt, record_key='wf-' + k, scenario_id='%s_scen%d' % (rt, sc), center_objects_id=ob))


def wl(p, rows):
    wbytes(p, ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode())


wl(d / 'ref.jsonl', ref); wl(d / 'ab.jsonl', ab); wl(d / 'wf.jsonl', wf)
wsw = [dict(x) for x in wf]; wsw[4]['center_objects_id'] = '9'
wl(d / 'wf_swap.jsonl', wsw)
wl(d / 'wf_dup.jsonl', wf + [dict(wf[3])])
wun = [dict(x) for x in wf]; del wun[5]['scenario_id']
wl(d / 'wf_unmappable.jsonl', wun)
p8 = ['p8', '--ref', d / 'ref.jsonl', '--ref-sha', sha(d / 'ref.jsonl'), '--ab-keys', d / 'ab.jsonl']
run('P8-pass', p8 + ['--wf-keys', d / 'wf.jsonl'])
run('P8-fail-swap', p8 + ['--wf-keys', d / 'wf_swap.jsonl'])
run('P8-fail-dup', p8 + ['--wf-keys', d / 'wf_dup.jsonl'])
run('P8-fail-unmappable', p8 + ['--wf-keys', d / 'wf_unmappable.jsonl'])

# ---------------------------------------------------------------- P9 (pickle stand-in for the H5 adapter)
d = RH / 'p9'
rng = np.random.RandomState(0)
recs = {k: {'obj_trajs': rng.randn(32, 21, 39).astype(np.float32), 'obj_trajs_mask': (rng.rand(32, 21) > 0.5),
            'scenario_id': np.bytes_('scen'), 'kalman_difficulty': np.array([1.0, np.nan, -1.0])} for k in keys}


def put(root, records, kl, prefix):
    wbytes(root / '0.pkl', pickle.dumps(records, protocol=pickle.HIGHEST_PROTOCOL))
    wbytes(root / 'file_list.pkl', pickle.dumps(file_list(prefix, kl), protocol=pickle.HIGHEST_PROTOCOL))


put(d / 'raw', recs, keys, '/tmp3/thsxw_wf/womd_v1/raw/training-00008')
put(d / 'lzf', {k: {n: v.copy() for n, v in f.items()} for k, f in recs.items()}, keys, '/tmp3/thsxw_wf/womd_v1/lzf/training-00008')
e = {k: {n: v.copy() for n, v in f.items()} for k, f in recs.items()}; e[keys[3]]['obj_trajs'][5, 7, 2] += 1e-3
put(d / 'lzf_elem', e, keys, '/tmp3/thsxw_wf/womd_v1/lzf/training-00008')
t = {k: {n: v.copy() for n, v in f.items()} for k, f in recs.items()}; t[keys[0]]['obj_trajs'] = t[keys[0]]['obj_trajs'].astype(np.float64)
put(d / 'lzf_dtype', t, keys, '/tmp3/thsxw_wf/womd_v1/lzf/training-00008')
put(d / 'lzf_swap', recs, sw, '/tmp3/thsxw_wf/womd_v1/lzf/training-00008')
p9 = ['p9', '--format', 'pickle', '--raw-root', d / 'raw', '--raw-prefix', '/tmp3/thsxw_wf/womd_v1/raw/training-00008', '--lzf-prefix', '/tmp3/thsxw_wf/womd_v1/lzf/training-00008']
run('P9-pass', p9 + ['--lzf-root', d / 'lzf'])
run('P9-fail-element', p9 + ['--lzf-root', d / 'lzf_elem'])
run('P9-fail-dtype', p9 + ['--lzf-root', d / 'lzf_dtype'])
run('P9-fail-swap', p9 + ['--lzf-root', d / 'lzf_swap'])

# ---------------------------------------------------------------- P10
d = RH / 'p10'
L = '/tmp3/thsxw_wf/womd_v1/lzf'
roots = ['%s/training-%s' % (L, s) for s in ('00008', '00020', '00024')]
wbytes(d / 'roots.txt', ('\n'.join(roots) + '\n').encode())
wbytes(d / 'shards.txt', b'# stand-in\n00008\n00020\n00024\n')
written = {roots[0]: 10, roots[1]: 12, roots[2]: 9}
wjson(d / 'written.json', written)
rc_ok = dict(roots_in_order=roots, per_root=written, total_read=31, h5_paths_seen=[r + '/0.h5' for r in roots])
wjson(d / 'read_ok.json', rc_ok)
wjson(d / 'read_omit.json', dict(rc_ok, roots_in_order=roots[:2], per_root={roots[0]: 10, roots[1]: 12}, total_read=22, h5_paths_seen=[r + '/0.h5' for r in roots[:2]]))
wjson(d / 'read_raw.json', dict(rc_ok, h5_paths_seen=[roots[0] + '/0.h5', '/tmp3/thsxw_wf/womd_v1/raw/training-00020/0.h5', roots[2] + '/0.h5']))
p10 = ['p10', '--roots', d / 'roots.txt', '--shard-list', d / 'shards.txt', '--written-counts', d / 'written.json', '--raw-prefix', '/tmp3/thsxw_wf/womd_v1/raw', '--expect-n', 3]
run('P10-pass', p10 + ['--receipt', d / 'read_ok.json'])
run('P10-fail-omit', p10 + ['--receipt', d / 'read_omit.json'])
run('P10-fail-raw', p10 + ['--receipt', d / 'read_raw.json'])

# ---------------------------------------------------------------- P11
d = RH / 'p11'
(d / 'allowed').mkdir(parents=True)
wbytes(d / 'denied_root' / 'eval_file.txt', b'evaluation stand-in')
gt = ['guardtest', '--guard', PA / 'scripts' / 's3_guard.py', '--outside', d / 'outside.txt', '--deny-read', d / 'denied_root', '--deny-probe', d / 'denied_root' / 'eval_file.txt']
run('P11-guard-pass', gt + ['--allowed', d / 'allowed'], env_extra={'CUDA_VISIBLE_DEVICES': ''})
run('P11-guard-fail', gt + ['--allowed', d / 'allowed', d], env_extra={'CUDA_VISIBLE_DEVICES': ''})
make_converted(d / 'protected', '00008', 2)
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'protected'), '--out', str(d / 'before.txt')], check=True, capture_output=True)
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'protected'), '--out', str(d / 'after_same.txt')], check=True, capture_output=True)
run('P11-meta-pass', ['metadiff', '--row', 'P11', '--before', d / 'before.txt', '--after', d / 'after_same.txt'])
wbytes(d / 'protected' / '00008' / 'stray_write.txt', b'x')
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'protected'), '--out', str(d / 'after_write.txt')], check=True, capture_output=True)
run('P11-meta-fail', ['metadiff', '--row', 'P11', '--before', d / 'before.txt', '--after', d / 'after_write.txt'])

# ---------------------------------------------------------------- P12
d = RH / 'p12'
lines = dict(tmp3_line=510000000000, mem_reserve=90000000000)
wjson(d / 'lines.json', lines)
ok_row = dict(tmp3_avail=2.0e12, mem_avail=4.0e11, mtr_median=1.00, mtr_baseline=1.00, cert_tp=100.0, cert_baseline=100.0, action='CONTINUE')
rows = [ok_row, dict(ok_row, mtr_median=1.12, action='REDUCE'), dict(ok_row, cert_tp=89.0, action='REDUCE'),
        dict(ok_row, tmp3_avail=5.0e11, action='PAUSE'), dict(ok_row, mem_avail=8.0e10, action='PAUSE')]
wl(d / 'log_ok.jsonl', rows)
wl(d / 'log_noline.jsonl', rows + [dict(ok_row, tmp3_avail=5.0e11, action='CONTINUE')])
wl(d / 'log_nobase.jsonl', rows + [dict(ok_row, mtr_baseline=None, action='CONTINUE')])
run('P12-pass', ['p12', '--lines', d / 'lines.json', '--log', d / 'log_ok.jsonl'])
run('P12-fail-noline', ['p12', '--lines', d / 'lines.json', '--log', d / 'log_noline.jsonl'])
run('P12-fail-nobase', ['p12', '--lines', d / 'lines.json', '--log', d / 'log_nobase.jsonl'])

# ---------------------------------------------------------------- P13
d = RH / 'p13'
per = {'training-00008': dict(raw_scenes=472, kept_scenes=471, records=4722), 'training-00020': dict(raw_scenes=480, kept_scenes=480, records=4801)}
tot = 4722 + 4801
steps = -(-tot // 128)
wjson(d / 'per_root.json', per)
rep = dict(total_records=tot, raw_scenes=952, kept_scenes=951, steps_per_epoch=steps, updates_150=steps * 150)
wjson(d / 'reported_ok.json', rep)
wjson(d / 'reported_bad.json', dict(rep, total_records=tot + 1))
run('P13-pass', ['p13', '--per-root', d / 'per_root.json', '--reported', d / 'reported_ok.json'])
run('P13-fail-total', ['p13', '--per-root', d / 'per_root.json', '--reported', d / 'reported_bad.json'])

# ---------------------------------------------------------------- X1 (bound tree unchanged)
d = RH / 'x1'
for rel in ('unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/configs/config.yaml'):
    wbytes(d / 'tree' / rel, ('stand-in ' + rel).encode())
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'tree'), '--out', str(d / 'before.txt')], check=True, capture_output=True)
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'tree'), '--out', str(d / 'after_same.txt')], check=True, capture_output=True)
run('X1-pass', ['metadiff', '--row', 'X1', '--before', d / 'before.txt', '--after', d / 'after_same.txt'])
wbytes(d / 'tree' / 'unitraj' / 'datasets' / '__pycache__' / 'base_dataset.cpython-310.pyc', b'pyc')
subprocess.run([sys.executable, '-I', '-B', str(SC), 'mkmeta', '--root', str(d / 'tree'), '--out', str(d / 'after_pyc.txt')], check=True, capture_output=True)
run('X1-fail-pycache', ['metadiff', '--row', 'X1', '--before', d / 'before.txt', '--after', d / 'after_pyc.txt'])

# ---------------------------------------------------------------- X2 (input pinning)
d = RH / 'x2'
make_converted(d / 'pinned', '00008', 2)
make_converted(d / 'loose', '00008', 2)
for root in (d / 'pinned', d / 'loose'):
    for f in root.rglob('*'):
        if f.is_file():
            os.chmod(f, 0o444)
os.chmod(d / 'loose' / '00008' / 'dataset_summary.pkl', 0o666)
run('X2-pass', ['pinned', '--root', d / 'pinned'])
run('X2-fail-writable', ['pinned', '--root', d / 'loose'])

# ---------------------------------------------------------------- X3 (resume integrity)
d = RH / 'x3'
for name in ('ok', 'partial'):
    (d / name / 'training-00008').mkdir(parents=True)
    (d / name / 'training-00020').mkdir(parents=True)
    wbytes(d / name / 'training-00008' / '0.h5', b'h5')
    wbytes(d / name / 'training-00008' / 'file_list.pkl', b'fl')
    wjson(d / name / 'training-00008' / 'DONE.json', dict(h5_sha256=sha(d / name / 'training-00008' / '0.h5'), file_list_sha256=sha(d / name / 'training-00008' / 'file_list.pkl')))
wbytes(d / 'partial' / 'training-00020' / '0.h5', b'half')
run('X3-pass', ['resume', '--parent', d / 'ok'])
run('X3-fail-partial', ['resume', '--parent', d / 'partial'])

# ---------------------------------------------------------------- summary
lines_out = ['CL992-S3 phase A rehearsal on stand-ins (PC, %s)' % sys.version.split()[0], 'case | row | kind | rc | wanted rc | verdict']
lines_out += ['%s | %s | %s | %d | %d | %s' % r for r in results]
bad = [r for r in results if r[5] != 'SATISFIED']
lines_out.append('cases=%d satisfied=%d not_satisfied=%d' % (len(results), len(results) - len(bad), len(bad)))
lines_out.append('RESULT %s' % ('PASS' if not bad else 'FAIL'))
(PA / 'records' / 'REHEARSAL_S3.txt').write_text('\n'.join(lines_out) + '\n', encoding='utf-8')
print('\n'.join(lines_out[-2:]))
