# CL514 section 3, check 3.1b: initial weights, M_X v2 against formal seed 2.  CPU only; read-only; prints to stdout and writes no file.
#
# Expected, written before the run (ruling CL514): the same key set, and 0 tensors that differ in shape, dtype or any element.
# Outcomes:
#   rc 0  EQUAL         both files exist and meet the expectation
#   rc 1  DIFFERENT     stop and report
#   rc 4  NOT_COMPARED  a file is absent: report which one and which branch the entry took; nothing is used in its place
#   other               error: stop and report
# Known before the run: train_entry.py:845 saves the file only for flow 'segment', so rc 4 is possible.  It is not a pass.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,utilization.gpu --format=csv,noheader
export LC_ALL=C
echo "start=$(date -Iseconds)"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c2 -n7 "$PY" -B -I - <<'PY_EOF'
import hashlib, io, json, os, stat, sys

NAME = 'initial_model_state.pt'
RUNS = {
    'mx_v2': ('/home/thsxw/cl417_exposure/mx_r2/runtime/cl417-mx-s20261007-v2',
              '419f3d89d8a64662975b40c5c7da31c9', '/home/thsxw/cl417_exposure/mx_r2/code/train_entry.py'),
    'seed2': ('/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1',
              '32f9d9371c094e85893cb4d83f001c13', '/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/train_entry.py'),
}
ENTRY_SHA = 'a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592'


def read(path):
    """O_RDONLY and O_NOATIME: the run directories are not changed, not even an access time."""
    fd = os.open(path, os.O_RDONLY | os.O_NOATIME)
    with os.fdopen(fd, 'rb') as handle:
        before = os.fstat(handle.fileno())
        data = handle.read()
        after = os.fstat(handle.fileno())
    key = lambda s: (s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_atime_ns)
    assert stat.S_ISREG(before.st_mode) and key(before) == key(after), 'changed while read: ' + path
    return data


found = {}
for tag, (root, run_id, entry) in RUNS.items():
    run_dir = root + '/runs/' + run_id
    rec = json.loads(read(run_dir + '/run_record.json'))
    src = read(entry)
    assert hashlib.sha256(src).hexdigest() == ENTRY_SHA, 'entry differs: ' + entry
    lines = src.decode('utf-8').split('\n')
    print('run', tag, 'dir', run_dir)
    print('  recorded mode=%s test_submode=%s' % (rec['mode'], rec['test_submode']))
    print('  recorded argv=%s' % json.dumps(rec['argv']))
    print('  runs_present=%s' % json.dumps(sorted(os.listdir(root + '/runs'))))
    flow = rec['test_submode'] if rec['mode'] == 'test' else rec['mode']
    print('  flow=%s  train_entry.py:931 | %s' % (flow, lines[930].strip()))
    for n in (845, 846, 848, 851, 853):
        print('  train_entry.py:%d | %s' % (n, lines[n - 1].strip()))
    print('  branch_at_845_taken=%s' % (flow == 'segment'))
    same_name = [os.path.join(d, NAME) for d, _, fs in os.walk(root) if NAME in fs]
    print('  same_name_under_runtime_root=%s' % json.dumps(same_name))
    path = run_dir + '/' + NAME
    found[tag] = path if os.path.lexists(path) else None
    print('  %s %s' % (NAME, 'present' if found[tag] else 'ABSENT'))

missing = sorted(t for t, p in found.items() if p is None)
if missing:
    print('RESULT NOT_COMPARED absent=%s keys_compared=0 tensors_compared=0' % ','.join(missing))
    sys.exit(4)

import torch

torch.set_num_threads(1)
assert not torch.cuda.is_available(), 'a GPU is visible'
states = {}
for tag, path in found.items():
    data = read(path)
    print('file', tag, 'bytes', len(data), 'sha256', hashlib.sha256(data).hexdigest())
    states[tag] = torch.load(io.BytesIO(data), map_location='cpu', weights_only=True)
    assert isinstance(states[tag], dict) and states[tag], 'not a non-empty state dict: ' + tag

x, s = states['mx_v2'], states['seed2']
only_x, only_s = sorted(set(x) - set(s)), sorted(set(s) - set(x))
differing, compared, elements = [], 0, 0
for k in sorted(set(x) & set(s)):
    a, b = x[k], s[k]
    compared += 1
    if not (torch.is_tensor(a) and torch.is_tensor(b)):
        differing.append((k, 'not a tensor'))
    elif a.shape != b.shape:
        differing.append((k, 'shape %s %s' % (tuple(a.shape), tuple(b.shape))))
    elif a.dtype != b.dtype:
        differing.append((k, 'dtype %s %s' % (a.dtype, b.dtype)))
    else:
        elements += a.numel()
        if not torch.equal(a, b) or a.contiguous().numpy().tobytes() != b.contiguous().numpy().tobytes():
            differing.append((k, 'elements differ'))
        print('tensor %s shape=%s dtype=%s' % (k, tuple(a.shape), a.dtype))
for k in only_x:
    print('only_in_mx_v2', k)
for k in only_s:
    print('only_in_seed2', k)
for k, why in differing:
    print('differs', k, why)
ok = not (only_x or only_s or differing)
print('RESULT %s keys=%d/%d tensors_compared=%d elements=%d differing=%d' % ('EQUAL' if ok else 'DIFFERENT', len(x), len(s), compared, elements, len(differing)))
sys.exit(0 if ok else 1)
PY_EOF
rc=$?
echo "check_rc=$rc"
echo "end=$(date -Iseconds)"
exit $rc
