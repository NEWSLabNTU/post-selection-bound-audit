"""CL447 supplement 11: stream one batch's train-only build inputs from 243 as tar (stdout), read-only.

The file set is closed: what the WRITE plan of that batch binds (scenes by manifest, with SHA checked while reading;
mapping, A targets, tokens, E package, code, provenance base, read config) plus the UniTraj python sources it imports.
Nothing is discovered by listing data dirs.  stderr: one 'SHA <sha256> <path below /mnt/disk1>' line per file, 'PACK_DONE' last.
argv: <WRITE plan path on 243>
"""
import glob
import hashlib
import io
import json
import os
import sys
import tarfile

BASE = '/mnt/disk1/'
FORBIDDEN = ('confirm', 'sealed', 'womd', 'waymo_open', 'dev-v1', 'task_D_dev', 'dev_scene', 'dev_targets', 'truth')
plan_path = sys.argv[1]
plan = json.load(open(plan_path))
w = plan['writer']
if not w['batch_id'].startswith('train-s02-batch-'):
    raise SystemExit('not a train batch')
want = {}
for key in ('a_targets', 'scene_manifest', 'conversion_binding', 'start_tokens', 'dataset_mapping', 'read_config',
            'provenance_base_dataset', 'wf_native'):
    if w.get(key):
        want[w[key]['path']] = w[key]['sha256']
for name, digest in w['e_sha256'].items():
    want[os.path.join(w['e_dir'], name)] = digest
want[plan_path] = None
for path in plan['shell']['worker_argv'][3:4]:
    want[path] = None
code = '/mnt/disk1/thsxw/cl447_wayformer_h5/code/'
want[code + 'verify_full_h5_wf.py'] = None
for name in ('supervisor.py', 'verify_full_h5.py'):
    want[BASE + 'thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/' + name] = None
U = w['unitraj_root'] + '/unitraj/'
for path in sorted(glob.glob(U + 'datasets/*.py') + glob.glob(U + 'utils/*.py') + glob.glob(U + '*.py')):
    want[path] = None
want[U + 'configs/method/wayformer.yaml'] = None
for rel, digest in w['unitraj_source_sha256'].items():
    want[w['unitraj_root'] + '/' + rel] = digest
manifest = open(w['scene_manifest']['path'], 'rb').read()
if hashlib.sha256(manifest).hexdigest() != w['scene_manifest']['sha256']:
    raise SystemExit('scene manifest SHA mismatch')
scenes = json.loads(manifest)['scenes']
if len(scenes) != w['expected_scene_count']:
    raise SystemExit('scene count mismatch')
for row in scenes:
    want[row['path']] = row['sha256']
for path in want:
    if not path.startswith(BASE) or os.path.normpath(path) != path:
        raise SystemExit('path outside /mnt/disk1: ' + path)
    rel = path[len(BASE):].lower()
    if any(x.lower() in rel for x in FORBIDDEN):
        raise SystemExit('forbidden path: ' + path)
out = tarfile.open(fileobj=sys.stdout.buffer, mode='w|', format=tarfile.GNU_FORMAT)
for path in want:
    data = open(path, 'rb').read()
    digest = hashlib.sha256(data).hexdigest()
    if want[path] and digest != want[path]:
        raise SystemExit('SHA mismatch: ' + path)
    info = tarfile.TarInfo(path[len(BASE):])
    info.size, info.mode = len(data), 0o644
    out.addfile(info, io.BytesIO(data))
    sys.stderr.write('SHA %s %s\n' % (digest, path[len(BASE):]))
out.close()
sys.stderr.write('PACK_DONE %d\n' % len(want))
