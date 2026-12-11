"""h_run_v1 shared helpers (CPU only). Every file read goes through Ctx.rd(), which applies the
deny-list (sealed groups, raw DBs), the allow-list (development scene ids) and records SHA256."""
import os, sys, io, json, hashlib, zipfile, time
from pathlib import Path
import numpy as np

assert sys.dont_write_bytecode, 'start every Python process with PYTHONDONTWRITEBYTECODE=1'
BASE = Path('/root/autodl-tmp'); OUT = BASE / 'h_run_v1'; SRC = BASE / 'data_size_learning_curve_v1'
PART = BASE / 'data_expansion_audit_v1/NEW_DATA_PARTITION.json'
GAP = BASE / 'swap_gap_diagnostic_v1'; LCS = BASE / 'lc_supplement_v1'
PC1 = BASE / 'h_precount_v1'; PC2 = BASE / 'h_precount_v2'; INV = BASE / 'h_inventory_v1'
MODELS = ('SF', 'WF')
EXPECT = dict(SF=dict(K=18, windows=474, recordings=59, M_sum=28916, total_swaps=171288, formal=153586, verify=1108),
              WF=dict(K=19, windows=459, recordings=58, M_sum=27936, total_swaps=171475, formal=148860, verify=1078))
DELTAS = (0.024, 0.05, 0.10, 0.115, 0.20)      # metres, registration section 3.2
SEED = 20261013                                 # registration section 3.5
M_CAP = 64


def check(cond, msg):
    if not cond:
        raise RuntimeError('CHECK FAILED: ' + str(msg))


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def write_json(p, x):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_name(p.name + '.partial')
    q.write_text(json.dumps(x, ensure_ascii=False, indent=1, allow_nan=False), encoding='utf-8'); q.replace(p)


def new_output(p):
    """Outputs are written once; an existing output is never overwritten."""
    p = Path(p); check(str(p).startswith(str(OUT) + '/'), 'write outside h_run_v1: ' + str(p))
    check(not p.exists(), 'output already exists: ' + str(p)); p.parent.mkdir(parents=True, exist_ok=True); return p


class Ctx:
    def __init__(self):
        self.read = {}
        plan = json.loads(self._first(SRC / 'plan.json')); part = json.loads(self._first(PART))
        self.plan = plan; self.sealed = set(part['sealed_confirmation_groups']); self.groups = set(plan['groups'])
        check(len(self.sealed) == 20, 'sealed list is not 20 groups')
        check(len(self.groups) == 80 and not (self.groups & self.sealed), 'development groups overlap sealed')
        check(len(plan['queue']) == 994 and {q['group'] for q in plan['queue']} == self.groups, 'queue is not the 80-group development set')
        self.qgroup = {q['scene_id']: q['group'] for q in plan['queue']}
        check(len(self.qgroup) == 994, 'duplicate scene ids')
        self.allow = frozenset(self.qgroup)                      # allow-list: development scene ids
        check(all(self.qgroup[s] in self.groups and self.qgroup[s] not in self.sealed for s in self.allow), 'allow-list touches sealed')
        self.K = dict(plan['K']); check(self.K == dict(SF=18, WF=19), 'K changed')
        for p in list(self.read): self.deny(p)

    def _first(self, p):
        b = Path(p).read_bytes(); self.read[str(p)] = (sha_bytes(b), len(b)); return b

    def deny(self, p):                                           # deny-list
        low = p.lower()
        check('sealed' not in low, 'sealed path ' + p)
        check(not low.endswith('.db'), 'raw DB ' + p)
        check(not any(g in p for g in self.sealed), 'sealed group name in path ' + p)

    def rd(self, p, sid=None):
        p = str(p); self.deny(p)
        per_window = ('/data_size_learning_curve_v1/data/' in p) or ('/data_size_learning_curve_v1/feature_index/' in p)
        if per_window or sid is not None:
            check(sid is not None and sid in p, 'window file read without its scene id: ' + p)
            check(sid in self.allow, 'scene not on allow-list: ' + str(sid))
            g = self.qgroup[sid]; check(g in self.groups and g not in self.sealed, 'scene group not development: ' + str(sid))
        b = Path(p).read_bytes(); self.read[p] = (sha_bytes(b), len(b)); return b

    def js(self, p, sid=None):
        return json.loads(self.rd(p, sid).decode('utf-8'))

    def npz(self, p, sid=None, keys=None):
        with np.load(io.BytesIO(self.rd(p, sid)), allow_pickle=False) as f:
            return {k: f[k] for k in (keys or f.files)}

    def swap_windows(self, name):
        """Windows with at least one legal swap, in ascending string order of the directory name."""
        k = self.K[name]; dirs = sorted(os.listdir(SRC / 'data' / name))
        check(set(dirs) == set(self.allow) and len(dirs) == 994, 'data/%s directory names are not the 994 development scene ids' % name)
        out = []
        for sid in dirs:
            fi = self.js(SRC / 'feature_index' / name / (sid + '.json'), sid)
            check(fi['scene_id'] == sid and fi['model'] == name and fi['K'] == k and fi['group'] == self.qgroup[sid], 'feature_index ' + sid)
            check(fi['actions'] == k * max(0, fi['N'] - k), 'feature_index actions ' + sid)
            if fi['N'] > k:
                out.append(dict(scene_id=sid, group=fi['group'], N=int(fi['N']), K=k, actions=int(fi['actions'])))
        check(out == sorted(out, key=lambda r: r['scene_id']), 'window order')
        return out


def npz_shapes(b):
    """Array names, shapes and dtypes of an .npz from the npy headers only; array data are not parsed."""
    out = {}
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        for n in z.namelist():
            with z.open(n) as f:
                ver = np.lib.format.read_magic(f)
                shape, _, dtype = (np.lib.format.read_array_header_1_0 if ver == (1, 0) else np.lib.format.read_array_header_2_0)(f)
            out[n[:-4] if n.endswith('.npy') else n] = (tuple(int(s) for s in shape), str(dtype))
    return out


def valid_frames(agent):
    """Valid history frames of one agent, (T,) bool. Same rule as cross_backbone/legacy_core.py:68-70
    valid_rows(): the class one-hot (columns 5:8) is 0/1 and sums to exactly 1. A missing frame is the
    all-ones row left by Wayformer/utils.py (torch.ones((num_agents,T,9))), whose one-hot sums to 3."""
    t = agent[:, 5:8]
    return np.all((t == 0) | (t == 1), axis=1) & (t.sum(axis=1) == 1)


def enumerate_actions(k, n, gain_batch):
    """Row index -> (o, i), replaying the enumeration loop that wrote gains.npz
    (data_size_learning_curve_v1/data.py lines 100-104: offset loop, index loop, o,i=divmod(index,n-k),
    j1[offset:offset+len(rr)]=...). Returns int arrays o (out rank, 0-based) and i (candidate index, 0-based)."""
    count = k * max(0, n - k); o_arr = np.empty(count, np.int64); i_arr = np.empty(count, np.int64); filled = np.zeros(count, bool)
    for offset in range(0, count, gain_batch):
        rr = []
        for index in range(offset, min(offset + gain_batch, count)):
            o, i = divmod(index, n - k); rr.append((o, i))
        for pos, (o, i) in enumerate(rr):                       # j1[offset:offset+len(rr)] is filled in rr order
            o_arr[offset + pos] = o; i_arr[offset + pos] = i; filled[offset + pos] = True
    check(filled.all(), 'enumeration does not cover all rows')
    return o_arr, i_arr


def load_action_map(name):
    with np.load(OUT / 'structure' / ('action_map_%s.npz' % name), allow_pickle=False) as f:
        return {k: f[k] for k in f.files}


def load_shift_table(name):
    with np.load(OUT / 'tables' / ('shift_table_%s.npz' % name), allow_pickle=False) as f:
        return {k: f[k] for k in f.files}


def load_shuffle_table(name):
    with np.load(OUT / 'tables' / ('shuffle_table_%s.npz' % name), allow_pickle=False) as f:
        return {k: f[k] for k in f.files}
