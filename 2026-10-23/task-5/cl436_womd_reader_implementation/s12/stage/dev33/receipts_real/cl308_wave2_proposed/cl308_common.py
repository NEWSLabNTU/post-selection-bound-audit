"""CL308 shared constants, guards and the authenticated WOMD roster (spec v0.2 sections 1-3, 5).

Import this module first in every worker: it checks the thread limits and the sandbox marker before numpy is
imported, and blocks h5py / tensorflow / waymo_open_dataset imports for the life of the process.
"""
import hashlib
import json
import os
import shutil
import sys
import time

# ------------------------------------------------------------------------------------------------ process guards
THREAD_VARS = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')
BLOCKED = ('tensorflow', 'waymo_open_dataset')


class _Blocker:
    def find_spec(self, name, path=None, target=None):
        if name.split('.')[0] in BLOCKED:
            raise ImportError('CL308 worker: import of %s is blocked' % name)
        return None


def install_guards(require_sandbox=True):
    for v in THREAD_VARS:
        if os.environ.get(v) != '1':
            raise SystemExit('CL308: %s must be 1 before imports (found %r)' % (v, os.environ.get(v)))
    if require_sandbox and os.environ.get('CL308_SANDBOX') != 'bwrap':
        raise SystemExit('CL308: not running inside the bubblewrap sandbox')
    if not any(isinstance(m, _Blocker) for m in sys.meta_path):
        sys.meta_path.insert(0, _Blocker())
    for b in BLOCKED:
        if b in sys.modules:
            if sys.modules[b] is not None:
                raise SystemExit('CL308: %s already imported' % b)
        else:
            sys.modules[b] = None
    # h5py (dispatch RESUME4 section 2.1): the import is allowed (UniTraj imports it at module level), its use is not.
    # On import, h5py.File is replaced by a function that always raises; an audit hook refuses opening .h5/.hdf5/.hdf
    # files.  Counts are kept in H5_GUARD and written at exit to work/status/H5GUARD.jsonl and the stage log.
    if 'H5_GUARD' in globals():
        return
    counts = {'h5py_imported': False, 'h5py_file_calls': 0, 'h5_open_refused': 0}
    globals()['H5_GUARD'] = counts
    if 'h5py' in sys.modules and sys.modules['h5py'] is not None:
        raise SystemExit('CL308: h5py already imported before the guard')
    sys.modules.pop('h5py', None)

    def refused_file(*args, **kwargs):
        counts['h5py_file_calls'] += 1
        raise PermissionError('CL308 worker: h5py.File is disabled')

    class H5Patch:
        def find_spec(self, name, path=None, target=None):
            if name != 'h5py':
                return None
            for f in sys.meta_path:
                if f is self or not hasattr(f, 'find_spec'):
                    continue
                spec = f.find_spec(name, path, target)
                if spec is not None:
                    orig = spec.loader.exec_module

                    def exec_module(module, orig=orig):
                        orig(module)
                        module.File = refused_file
                        counts['h5py_imported'] = True
                    spec.loader.exec_module = exec_module
                    return spec
            return None

    sys.meta_path.insert(0, H5Patch())

    def audit(event, args):
        if event == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
            if os.fsdecode(args[0]).lower().endswith(('.h5', '.hdf5', '.hdf')):
                counts['h5_open_refused'] += 1
                raise PermissionError('CL308 worker: opening %s is refused' % os.fsdecode(args[0]))

    sys.addaudithook(audit)

    def report():
        rec = dict(counts, pid=os.getpid(), argv=sys.argv[1:], time=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
        sys.stderr.write('[CL308 H5GUARD] %s%s' % (json.dumps(rec, sort_keys=True), chr(10)))
        work = globals().get('WORK')
        if work and os.path.isdir(os.path.join(work, 'status')):
            with open(os.path.join(work, 'status', 'H5GUARD.jsonl'), 'a', encoding='utf-8') as f:
                f.write(json.dumps(rec, sort_keys=True) + chr(10))
    import atexit
    atexit.register(report)


install_guards(require_sandbox=os.environ.get('CL308_LOCAL_TEST') != '1')

import numpy as np  # noqa: E402

# ------------------------------------------------------------------------------------------------ paths and bindings
T = '/home/thsxw/cl131/cl308_womd_noise_w1'
WORK = T + '/work'
CODE = T + '/code'
TOOLS_PARENT = '/home/thsxw/cl131/formal_s20261008/code'
CACHE = '/mnt/evo/thsxw/womd_eval/formal_v1/cache'
LEDGER_ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3'
UNITRAJ = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
SCORER = '/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer'
if os.environ.get('CL308_LOCAL_TEST') == '1':              # local synthetic tests only
    T = os.environ['CL308_T']
    WORK, CODE = T + '/work', T + '/code'
    TOOLS_PARENT = os.environ['CL308_TOOLS_PARENT']
    CACHE = os.environ['CL308_CACHE']
    LEDGER_ROOT = os.environ['CL308_LEDGER_ROOT']
if TOOLS_PARENT not in sys.path:
    sys.path.insert(0, TOOLS_PARENT)

WINDOWS_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
TOOLS_SHA = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
SEEDS = ('20261006', '20261007', '20261008')                          # wave 1; 20261008 is a declared, pending slot
ALL_SEED_SLOTS = ('20261006', '20261007', '20261008')
LEDGER_SHA = {
    '20261006': {'HEADER.json': '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
                 'INDEX.json': 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                 'ACTION_IDENTITIES.jsonl': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'},
    '20261007': {'HEADER.json': 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307',
                 'INDEX.json': 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                 'ACTION_IDENTITIES.jsonl': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'},
    '20261008': {'HEADER.json': 'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c',
                 'INDEX.json': '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
                 'ACTION_IDENTITIES.jsonl': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'}}
CHECKPOINT = {
    '20261006': {'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261006-v2/runtime/womd-s20261006-v2/'
                         'checkpoints/epoch=100-bff8acaf18c8744c3.ckpt',
                 'sha256': '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
                 'lineage_sha256': '654a42b0f2b707d3c08919690122eb7a812d8a26f346c978d4ff27478043c3c2'},
    '20261007': {'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/runtime/womd-s20261007-v2/'
                         'checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt',
                 'sha256': '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
                 'lineage_sha256': 'bbd8a046e5e9f66c7bd4df4c910ee09c4fb614aff32583e14e95a1ef01aa94d0'},
    '20261008': {'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/'
                         'checkpoints/epoch=100-b84282ba2af3d479d.ckpt',
                 'sha256': '240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5',
                 'lineage_sha256': '15351907d85b6e4d44b6524a58ee2ce928fec58af863b3f6cd398d638a3d2e7a'}}
TRAIN_CONFIG = {
    '20261006': ('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261006-v2/configs/womd-s20261006-v2.json',
                 '9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa'),
    '20261007': ('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/configs/womd-s20261007-v2.json',
                 '78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4'),
    '20261008': ('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/configs/womd-s20261008-v2.json',
                 '2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61')}
# Approved scalar metadata projected from the bound INPUT_SUMMARY.json (d8d296a4...) and REPORT_CL250_PHASE_B.md.
EXPECT = {'windows': 5858, 'windows_before': 5867, 'excluded': 9, 'native': 5858, 'deletion': 77678,
          'replacement': 2344300, 'order': 77678, 'actions_per_seed': 2505514, 'sum_kL': 2344300,
          'n2_actions': 2427836, 'batch_size': 128, 'sum_k': 77678, 'sum_L': 167450,
          # consistency values measured on the authenticated roster in the inspection run (ssh_log #557)
          'replaceable': 4972, 'zero_draw_windows': 886, 'L_ge_32': 2046, 'aligned_rows': 916608, 'A': 20773,
          'C': 22165}

ROOT_SEED = 20261117
EXP = {'N1': 1, 'N2': 2, 'N1b': 3}
AMPS = {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)}
PARTITIONS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(len(AMPS[m]))]   # ten per seed
NPZ_FIELDS = {'N1': ('probs', 'top1', 'traj'), 'N1b': ('probs', 'top1', 'traj'),
              'N2': ('a_type', 'i_index', 'o_slot', 'probs', 'top1', 'traj')}
HOME_FLOOR = 10 ** 12
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
NPZ_KEYS = frozenset(['s0_' + f for f in AGENT_FIELDS] + ['cand_' + f for f in AGENT_FIELDS] +
                     ['w_map_polylines', 'w_map_polylines_mask', 'w_map_polylines_center', 'w_track_index_to_predict',
                      'w_center_objects_world', 'w_map_center', 'w_center_objects_type'])


class Stop(RuntimeError):
    """A stop condition (binding, disk, yield, mismatch)."""


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def log(msg):
    print('[%s] %s' % (now(), msg), flush=True)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(chunk)
            if not b:
                return h.hexdigest()
            h.update(b)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def write_new(path, data):
    """Private temp file, flush + fsync, atomic rename on the same filesystem; refuses to overwrite."""
    if os.path.exists(path):
        raise Stop('refusing to overwrite %s' % path)
    tmp = path + '.part'
    if os.path.exists(tmp):
        os.remove(tmp)                       # an orphan private temp file of this task's own writer
    with open(tmp, 'xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.rename(tmp, path)
    return sha256_bytes(data)


def write_json_new(path, obj):
    return write_new(path, (json.dumps(obj, indent=1, sort_keys=True, default=str) + '\n').encode('utf-8'))


def append_line(path, obj):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(canonical(obj) + '\n')
        f.flush()
        os.fsync(f.fileno())


def read_lines(path):
    """Committed JSON lines; a torn last line (no newline / not JSON) is not committed and is reported."""
    if not os.path.exists(path):
        return [], 0
    data = open(path, 'rb').read()
    rows, pos = [], 0
    while True:
        nl = data.find(b'\n', pos)
        if nl < 0:
            break
        line = data[pos:nl]
        try:
            rows.append(json.loads(line.decode('utf-8')))
        except ValueError:
            break
        pos = nl + 1
    return rows, len(data) - pos


def cut_torn_tail(path):
    rows, torn = read_lines(path)
    if torn:
        size = os.path.getsize(path)
        with open(path, 'r+b') as f:
            f.truncate(size - torn)
    return rows, torn


def home_free():
    return shutil.disk_usage(WORK).free


def disk_guard(need_bytes):
    free = home_free()
    if free - int(need_bytes) < HOME_FLOOR:
        raise Stop('disk: %d B free on /home, %d B to write, floor %d B' % (free, need_bytes, HOME_FLOOR))
    return free


def check_yield():
    """Host-side monitor writes work/status/YIELD (training protection, disk, stop request); honoured at shard
    boundaries.  Existing STOP files block every stage."""
    st = os.path.join(WORK, 'status')
    if os.path.exists(os.path.join(st, 'YIELD')):
        raise Stop('yield requested: %s' % open(os.path.join(st, 'YIELD'), encoding='utf-8').read().strip())


def thread_state():
    out = {v: os.environ.get(v) for v in THREAD_VARS}
    out['sandbox'] = os.environ.get('CL308_SANDBOX')
    out['nice'] = os.nice(0) if hasattr(os, 'nice') else None
    if 'torch' in sys.modules:
        torch = set_torch_threads()
        out['torch_threads'] = torch.get_num_threads()
        out['torch_interop_threads'] = torch.get_num_interop_threads()
    return out


def set_torch_threads():
    import torch
    torch.set_num_threads(1)
    try:
        torch.set_num_interop_threads(1)
    except RuntimeError:
        pass
    if torch.get_num_threads() != 1:
        raise Stop('torch threads %d' % torch.get_num_threads())
    return torch


def code_digests():
    names = sorted(n for n in os.listdir(CODE) if n.endswith('.py') or n.endswith('.sh') or n.endswith('.json'))
    out = {n: sha256_file(os.path.join(CODE, n)) for n in names}
    tdir = os.path.join(CODE, 'tests')
    if os.path.isdir(tdir):
        for n in sorted(os.listdir(tdir)):
            if n.endswith('.py'):
                out['tests/' + n] = sha256_file(os.path.join(tdir, n))
    return out


def tools_sha256():
    here = os.path.join(TOOLS_PARENT, 'cl131')
    h = hashlib.sha256()
    for name in sorted(os.listdir(here)):
        if name.endswith('.py'):
            with open(os.path.join(here, name), 'rb') as f:
                h.update(name.encode() + b'\0' + hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def runtime_identity():
    import platform
    out = {'python': sys.version.split()[0], 'numpy': np.__version__, 'platform': platform.platform(),
           'tools_sha256': tools_sha256(), 'code_sha256': code_digests(), 'threads': thread_state()}
    if 'torch' in sys.modules:
        import torch
        out.update(torch=torch.__version__, cuda=torch.version.cuda, cudnn=torch.backends.cudnn.version())
    return out


# ------------------------------------------------------------------------------------------------ roster
def fold_of(scenario_id):
    """CL279 port/features.py scenario_fold (lines 23-25): sha256('womd-fold-v1|' + id) mod 5."""
    return int(hashlib.sha256(('womd-fold-v1|' + scenario_id).encode('utf-8')).hexdigest(), 16) % 5


class Roster:
    """Authenticated cache roster: rows by scenario id, lexical ordinals w, per-window k and L."""

    def __init__(self, verify_files=False):
        p = os.path.join(CACHE, 'WINDOWS.jsonl')
        if sha256_file(p) != WINDOWS_SHA:
            raise Stop('WINDOWS.jsonl SHA differs')
        with open(p, encoding='utf-8') as f:
            rows = [json.loads(l) for l in f]
        ids = [r['scenario_id'] for r in rows]
        if len(rows) != EXPECT['windows'] or len(set(ids)) != len(ids):
            raise Stop('cache roster: %d rows, %d distinct ids' % (len(rows), len(set(ids))))
        if len(set(r['superset_index'] for r in rows)) != len(rows):
            raise Stop('duplicate superset_index')
        self.rows = {r['scenario_id']: r for r in rows}
        self.stored_order = ids
        self.lexical = sorted(ids, key=lambda s: s.encode('utf-8'))
        self.w = {sid: i for i, sid in enumerate(self.lexical)}
        self.by_index = sorted(ids, key=lambda s: self.rows[s]['superset_index'])
        self.meta = {}
        for sid in ids:
            r = self.rows[sid]
            if r['window_id'] != sid or r['status'] != 'cached':
                raise Stop('%s: window_id/status' % sid)
            mp = os.path.join(CACHE, r['meta_file'])
            data = open(mp, 'rb').read()
            if sha256_bytes(data) != r['meta_sha256']:
                raise Stop('%s: meta SHA' % sid)
            m = json.loads(data.decode('utf-8'))
            self.meta[sid] = m
        self.k, self.L = {}, {}
        for sid in ids:
            m = self.meta[sid]
            sl = m['slot_ids']
            nv = 0
            while nv < len(sl) and sl[nv] is not None:
                nv += 1
            if len(sl) != 15 or any(x is not None for x in sl[nv:]):
                raise Stop('%s: slot ids not contiguous' % sid)
            k, L = nv - 1, len(m['cand_ids'])
            if not (m['window_id'] == m['scenario_id'] == sid and m['superset_index'] == self.rows[sid]['superset_index']
                    and m['future_zero'] is True and all(m['t1'].values()) and m['status'] == 'cached'):
                raise Stop('%s: meta identity / history-only marker / native comparison flags' % sid)
            if m['n_occ'] != k or m['L_w'] != L or k > 14 or (L > 0 and k != 14):
                raise Stop('%s: k=%d L=%d n_occ=%d L_w=%d' % (sid, k, L, m['n_occ'], m['L_w']))
            r = self.rows[sid]
            if (r['native'], r['deletion'], r['replacement'], r['order']) != (1, k, 14 * L, k):
                raise Stop('%s: index counts' % sid)
            ids_all = [x for x in sl if x is not None] + list(m['cand_ids'])
            if len(set(ids_all)) != len(ids_all):
                raise Stop('%s: duplicate track ids across slots/candidates' % sid)
            self.k[sid], self.L[sid] = k, L
        self.verified_npz = False
        if verify_files:
            self.verify_npz()

    def load(self, sid):
        """Verified read of one cache NPZ: (meta, arrays)."""
        r = self.rows[sid]
        p = os.path.join(CACHE, r['npz_file'])
        data = open(p, 'rb').read()
        if sha256_bytes(data) != r['npz_sha256']:
            raise Stop('%s: cache NPZ SHA' % sid)
        import io
        with np.load(io.BytesIO(data), allow_pickle=False) as z:
            arrays = {k: z[k] for k in z.files}
        if set(arrays) != NPZ_KEYS:
            raise Stop('%s: NPZ keys %s' % (sid, sorted(set(arrays) ^ NPZ_KEYS)))
        if int(np.asarray(arrays['w_track_index_to_predict']).reshape(())) != 0:
            raise Stop('%s: track index to predict' % sid)
        return self.meta[sid], arrays

    def verify_npz(self):
        for sid in self.stored_order:
            self.load(sid)
        self.verified_npz = True

    def totals(self):
        k, L = self.k, self.L
        s = {'windows': len(k), 'sum_k': sum(k.values()), 'sum_L': sum(L.values()),
             'sum_kL': sum(k[x] * L[x] for x in k), 'n2_actions': sum(1 + k[x] + k[x] * L[x] for x in k),
             'replaceable': sum(1 for x in L if L[x] >= 1), 'L_ge_32': sum(1 for x in L if L[x] >= 32),
             'L_gt_32': sum(1 for x in L if L[x] > 32), 'zero_draw_windows': sum(1 for x in k if k[x] * L[x] == 0)}
        B = EXPECT['batch_size']
        s['A'] = sum(-(-k[x] * L[x] // B) for x in k)
        s['C'] = sum(-(-(1 + k[x] + k[x] * L[x]) // B) for x in k)
        s['aligned_rows_N1'] = sum(k[x] * 32 for x in k if L[x] >= 32)
        s['aligned_rows_N1b'] = sum(448 for x in k if L[x] >= 32)
        return s

    def lexical_vs_stored(self):
        lex = self.lexical
        ordered = self.by_index
        return {'equal': lex == ordered, 'lexical_sha256': sha256_bytes('\n'.join(lex).encode('utf-8')),
                'stored_index_sha256': sha256_bytes('\n'.join(ordered).encode('utf-8'))}


def ledger_dir(seed):
    return os.path.join(LEDGER_ROOT, 'ledger_%s' % seed)


def partition_dir(seed, method, a_idx, root=None):
    return os.path.join(root or os.path.join(WORK, 'data'), seed, method, 'a%d' % a_idx)
