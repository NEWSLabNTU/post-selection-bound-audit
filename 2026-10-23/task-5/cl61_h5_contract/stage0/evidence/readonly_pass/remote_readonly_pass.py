"""CL v0.61 stage 0 read-only pass. Sent on stdin to `python -B -I -S -`; writes no server files.
REQUEST (first-batch scene paths + expected SHA) is prepended locally. No SDK import: scene
pickles are read with a restricted unpickler that resolves only numpy/collections/builtins globals."""
import base64
import collections
import hashlib
import io
import json
import os
import pickle
import stat
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
SITE = P + '/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages'
CBOUND = P + '/runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/train-s02-batch-0001.cbound.json'
DEV = P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1'
HELD_ROOT = P + '/data/h5/train-s02-batch-0001-autobot-sample-gate'
ISO_NEW = P + '/isolation/cl61_shell_a1'


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, ensure_ascii=False, default=str) + '\n')
    sys.stdout.flush()


gpu = subprocess.run(['nvidia-smi'], capture_output=True, text=True, stdin=subprocess.DEVNULL)
emit('nvidia_smi', returncode=gpu.returncode, stdout=gpu.stdout, stderr=gpu.stderr)
sys.path.append(SITE)
import numpy  # noqa: E402  (read-only import; no SDK)
emit('env', python=sys.executable, version=sys.version, numpy=numpy.__version__, numpy_file=numpy.__file__)

ALLOWED = {
    ('numpy.core.multiarray', '_reconstruct'), ('numpy.core.multiarray', 'scalar'), ('numpy', 'ndarray'),
    ('numpy', 'dtype'), ('numpy.core.numeric', '_frombuffer'), ('numpy._core.numeric', '_frombuffer'),
    ('numpy._core.multiarray', '_reconstruct'), ('numpy._core.multiarray', 'scalar'),
    ('collections', 'OrderedDict'), ('collections', 'defaultdict'),
    ('builtins', 'int'), ('builtins', 'float'), ('builtins', 'str'), ('builtins', 'list'), ('builtins', 'dict'),
    ('builtins', 'tuple'), ('builtins', 'set'), ('builtins', 'frozenset'), ('builtins', 'bool'),
    ('builtins', 'bytes'), ('builtins', 'complex'),
}


class Restricted(pickle.Unpickler):
    seen = collections.Counter()

    def find_class(self, module, name):
        if (module, name) not in ALLOWED:
            raise pickle.UnpicklingError('global not allowed: %s.%s' % (module, name))
        Restricted.seen[module + '.' + name] += 1
        return super().find_class(module, name)


def snap(path):
    s = os.lstat(path)
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def read_scene(path):
    before = snap(path)
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise RuntimeError('not a regular file')
    with open(path, 'rb') as handle:
        raw = handle.read()
    after = snap(path)
    row = {'path': path, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'stable': before == after}
    try:
        obj = Restricted(io.BytesIO(raw)).load()
        md = obj['metadata']
        row.update(scenario_id=str(md['scenario_id']), log_name=str(md.get('log_name')),
                   sdc_id=str(md.get('sdc_id')), top_type=type(obj).__name__)
    except Exception as exc:
        row['load_error'] = type(exc).__name__ + ': ' + str(exc)
    return row


# 1. first-batch binding list (bytes returned for local SHA/joins)
try:
    raw = open(CBOUND, 'rb').read()
    emit('cbound', path=CBOUND, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), stat=snap(CBOUND),
         b64=base64.b64encode(raw).decode('ascii'))
except Exception as exc:
    emit('cbound', path=CBOUND, error=repr(exc))

# 2. first-batch 1,416 scenes
for i, item in enumerate(REQUEST['first_batch']):
    try:
        row = read_scene(item['path'])
    except Exception as exc:
        row = {'path': item['path'], 'error': repr(exc)}
    row['expected_sha256'] = item['sha256']
    emit('first_batch_scene', ordinal=i, **row)
emit('first_batch_globals', seen=dict(Restricted.seen))
Restricted.seen.clear()

# 3. dev 2,915 scenes
names = sorted(os.listdir(DEV + '/scenarios'))
emit('dev_listing', count=len(names))
for i, name in enumerate(names):
    path = DEV + '/scenarios/' + name
    try:
        row = read_scene(path)
    except Exception as exc:
        row = {'path': path, 'error': repr(exc)}
    emit('dev_scene', ordinal=i, name=name, **row)
emit('dev_globals', seen=dict(Restricted.seen))

# 4. old 1 GiB HELD output root (read-only; mirrors _tree_state inputs)
info = {'path': HELD_ROOT, 'exists': os.path.lexists(HELD_ROOT)}
if info['exists']:
    s = os.lstat(HELD_ROOT)
    info['is_symlink'] = stat.S_ISLNK(s.st_mode)
    info['is_dir'] = stat.S_ISDIR(s.st_mode)
    entries = []
    for root, dirs, files in os.walk(HELD_ROOT, followlinks=False):
        for name in sorted(dirs) + sorted(files):
            full = os.path.join(root, name)
            t = os.lstat(full)
            entries.append({'rel': os.path.relpath(full, HELD_ROOT), 'mode': oct(t.st_mode), 'size': t.st_size,
                            'allocated': t.st_blocks * 512, 'mtime_ns': t.st_mtime_ns})
    info['root_allocated'] = s.st_blocks * 512
    info['entries'] = entries
    info['tree_allocated_bytes'] = info['root_allocated'] + sum(e['allocated'] for e in entries)
parent = os.path.dirname(HELD_ROOT)
info['parent_exists'] = os.path.isdir(parent)
info['parent_names'] = sorted(os.listdir(parent)) if os.path.isdir(parent) else None
emit('old_held_root', **info)

# 5. sources needed for the writer guard (read-only)
for rel in ('scenarionet/common_utils.py', 'h5py/version.py'):
    path = SITE + '/' + rel
    try:
        raw = open(path, 'rb').read()
        emit('source', path=path, sha256=hashlib.sha256(raw).hexdigest(), text=raw.decode('utf-8', 'replace'))
    except Exception as exc:
        emit('source', path=path, error=repr(exc))
emit('isolation_target', path=ISO_NEW, exists=os.path.lexists(ISO_NEW),
     parent_writable_check='not tested (read-only pass)')
emit('done')
