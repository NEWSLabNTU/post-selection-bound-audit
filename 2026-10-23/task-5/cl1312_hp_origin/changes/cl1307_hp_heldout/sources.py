"""Data projections in the restricted parent. No import-time access."""
from contextlib import ExitStack
from dataclasses import dataclass
import hashlib
import io
import json
import os
import stat
import time
from types import MappingProxyType as frozen
import numpy as np
from cl1306_keyan10.auto.core import identity, interface
from cl1306_keyan10.auto.core.bounds import SEEDS
from cl1306_keyan10.auto.core.pair import need
from .pins import PINS, COMMON

ROOT = '/home/thsxw/cl999_ho7b_decision'
PRIVATE = ROOT + '/private_ho7b_a1'
COUNT = 4817
RUN = 'HP07-a01'
SCOPE = 'AutoBot-unlabelled-pair-full-menu'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def weight_path(seed):
    return '/home/thsxw/cl131/formal_s%d/ckpt/%s' % (seed, PINS[seed]['checkpoint_filename'])


class Once:
    """Site consumes the external object ticket before open and reconciles each member.
    Each file gets one read-only descriptor. An exception leaves its ticket spent.
    The control domain enforces exclusion of writers and records denials independently.
    """
    def __init__(self, site, common, phase, worker=None):
        self.site, self.common, self.phase, self.worker = site, common, phase, worker
        self.seen, self.inodes = set(), set()

    def read(self, item, path, sha, size=None, mode=None):
        if self.phase == 'pair':
            need(self.worker in SEEDS and (item,path,sha) ==
                 ('weight',weight_path(self.worker),PINS[self.worker]['checkpoint_sha256']))
        else:
            need(self.phase == 'H' and self.worker is None and path.startswith(ROOT+'/'))
        self.common.guard_path(path)
        parts = path.split('/')[1:]
        need(not set(parts).intersection(('', '.', '..')) and path not in self.seen)
        self.seen.add(path)
        with self.site.member(RUN, self.phase, item, path, sha) as ticket, ExitStack() as stack:
            need(ticket.authorized_before_open() is True)
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
            def hold(name, parent, extra):
                fd = os.open(name, flags | extra, dir_fd=parent)
                stack.callback(os.close, fd)
                return fd
            if self.phase == 'pair':
                import hp07_fd
                fd = hp07_fd.claim(self.site, self.worker, ticket)
                stack.callback(os.close, fd)
            else:
                parent = hold('/', None, os.O_DIRECTORY)
                for p in parts[:-1]:
                    parent = hold(p, parent, os.O_DIRECTORY)
                fd = hold(parts[-1], parent, os.O_NONBLOCK)
                if item == 'attributes':
                    opened = time.time_ns()
                    self.site.first_descriptor(opened, ticket)
            st = os.fstat(fd)
            key = st.st_dev, st.st_ino
            need(key not in self.inodes and stat.S_ISREG(st.st_mode))
            self.inodes.add(key)
            need(st.st_uid == os.geteuid() and ticket.accept_descriptor(fd, st) is True)
            need(size is None or st.st_size == size)
            need(mode is None or stat.S_IMODE(st.st_mode) == mode)
            with os.fdopen(fd, 'rb', closefd=False) as f:
                raw = f.read()
            end = os.fstat(fd)
            need(len(raw) == st.st_size == end.st_size and st.st_ctime_ns == end.st_ctime_ns)
            need(digest(raw) == sha and ticket.verified() is True)
        need(ticket.closed_and_recorded() is True)
        return raw


def immutable(x):
    a = np.asarray(x)
    need(a.dtype.kind in 'buif')
    return np.frombuffer(a.tobytes(order='C'), dtype=a.dtype).reshape(a.shape)


def array(z, key):
    need(z.files.count(key) == 1)
    return immutable(z[key])


def metadata(z):
    raw = array(z,'metadata')
    need(raw.dtype == np.uint8 and raw.ndim == 1)
    return json.loads(raw.tobytes())


def index(raw):
    rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
    by_key = {row['window_id']: row for row in rows}
    need(len(by_key) == len(rows) == COUNT)
    return by_key


def context(m, meta, cache):
    fv = m.FV
    fv.ego_precheck(cache['s0_obj_trajs_mask'])
    if not meta['L_w']:
        return None
    w = {k:cache[k] for k in ('s0_obj_trajs','s0_obj_trajs_mask','cand_obj_trajs','cand_obj_trajs_mask')}
    w.update(meta)
    ft = fv.window_features(w)
    ck = fv.mechanical_checks(w,ft)
    need(all(ck[k] for k in ('finite','x_o_identical','r_i_permutation','s0_dist_nondecreasing')))
    cols = [fv.X_O_NAMES.index('ctx_'+name) for name in fv.CTX_NAMES]
    ctx = immutable(ft['x_o'][0,cols])
    need(ctx.shape == (18,) and np.isfinite(ctx).all())
    return ctx


@dataclass(frozen=True, repr=False)
class Shared:
    key: str
    rec: str
    day: str
    L: int
    cache_hash: str
    cache: object
    meta: object
    ctx18: object
    speed: float


def cache_window(m, io1, row, wid):
    name = ROOT+'/cache/w/'+m.COM.shard_key(wid)
    need(row['status']=='cached' and row['meta_file']==name.split('/cache/')[1]+'.json'
         and row['npz_file']==row['meta_file'][:-5]+'.npz')
    meta = json.loads(io1.read('cache',name+'.json',row['meta_sha256']))
    need(meta['status']=='cached' and meta['window_id']==wid)
    rec,day = meta['recording_id'],meta['vehicle_day']
    slots,cands = tuple(meta['slot_ids']),tuple(meta['cand_ids'])
    n,L = meta['N_w'],meta['L_w']
    need(len(slots)==15 and slots[0] is not None and L==len(cands)==max(n-14,0))
    need(m.SEM.n_valid(slots)==min(n,14)+1 and cands==tuple(sorted(set(cands),key=str.encode)))
    need(not set(slots).intersection(cands))
    fields = [p+f for p in ('s0_','cand_') for f in m.LED.AGENT_FIELDS]
    fields += ['w_map_polylines','w_map_polylines_mask','w_track_index_to_predict']
    raw = io1.read('cache',name+'.npz',row['npz_sha256'])
    with np.load(io.BytesIO(raw), allow_pickle=False) as z:
        cache = frozen({f:array(z,f) for f in fields})
    need(cache['w_track_index_to_predict'].item()==0)
    for f in m.LED.AGENT_FIELDS:
        a,c = cache['s0_'+f],cache['cand_'+f]
        need(a.shape[0]==15 and c.shape==(L,)+a.shape[1:] and c.dtype==a.dtype)
    speed = float(meta['ego_speed_t0_mps'])
    need(np.isfinite(speed) and speed==m.CB.ego_features(m.LED.window_batches(meta,cache)[0])['ego_speed_t0_mps'])
    keep = frozen(dict(window_id=wid,N_w=n,L_w=L,slot_ids=slots,cand_ids=cands))
    return Shared(wid,rec,day,L,row['npz_sha256'],cache,keep,context(m,keep,cache),speed)


def shared(m, io1):
    p = PINS[SEEDS[0]]
    names = ('cache_dir','cache_header_sha256','cache_header_canonical_sha256','cache_windows_sha256',
             'window_attributes_sha256','split','tools_sha256')
    need(all(PINS[s][k]==p[k] for s in SEEDS for k in names))
    need(p['cache_dir']==ROOT+'/cache' and p['window_attributes_sha256']==identity.ATTR)
    raw = io1.read('attributes',ROOT+'/inputs/window_attributes.csv',identity.ATTR,495319)
    hdr = json.loads(io1.read('cache',ROOT+'/cache/HEADER.json',p['cache_header_sha256']))
    need(m.COM.sha256_json(hdr)==p['cache_header_canonical_sha256'] and hdr['tools_sha256']==p['tools_sha256'])
    need(hdr['version']=='cl131-cache-1' and hdr['split']==p['split']=='ho7b' and (hdr['K'],hdr['A'])==(14,15))
    rows = index(io1.read('cache',ROOT+'/cache/WINDOWS.jsonl',p['cache_windows_sha256']))
    body = io1.read('common',PRIVATE+'/common.npz',COMMON,993141)
    with np.load(io.BytesIO(body),allow_pickle=False) as z:
        meta = metadata(z)
        cols = [meta[k] for k in ('keys','recording','day','city')]
        need(all(type(c) is list and len(c)==COUNT for c in cols))
        common = tuple(zip(*cols))
    ws = tuple(cache_window(m,io1,rows[w],w) for w in sorted(rows,key=str.encode))
    roster = tuple((w.key,w.rec,w.day) for w in ws)
    need(identity.independent_roster(raw,roster,common)==roster)
    need(sum(bool(w.L) for w in ws)==4081)
    return ws,(raw,roster,common)


def ledger_index(m, io1, seed, ws):
    p = PINS[seed]
    d = p['ledger_dir']
    label = 'ledger_%d'%seed
    need(d==ROOT+'/ledger_s%d'%seed)
    head = json.loads(io1.read(label,d+'/HEADER.json',p['ledger_header_sha256']))
    need(head['split']=='ho7b' and head['version']=='cl131-ledger-1' and head['store']=='full')
    need(head['batch_size']==p['ledger_batch_size']==128 and head['tools_sha256']==p['tools_sha256'])
    need(head['cache_header_sha256']==p['cache_header_canonical_sha256'])
    model = head['model']
    need(model['checkpoint_path']==weight_path(seed) and model['checkpoint_sha256']==p['checkpoint_sha256'])
    need(model['autobot_sha256']==p['source'] and model['config_fingerprint']==p['config'])
    need(model['epoch_completed']==100 and model['matmul_precision']=='highest' and model['deterministic'] is True)
    rows = index(io1.read(label,d+'/LEDGER.jsonl',p['ledger_index_sha256']))
    need(set(rows)=={w.key for w in ws} and sum(r['n_actions'] for r in rows.values())==3139908)
    for w in ws:
        r = rows[w.key]
        need(r['file']=='w/'+m.COM.shard_key(w.key)+'.npz' and r['cache_npz_sha256']==w.cache_hash)
        need(r['n_actions']==len(m.LED.actions_for(w.meta)))
    return rows, frozen(model)


def single(m, io1, seed, w, row):
    key = 'ledger_%d'%seed
    raw = io1.read(key,PINS[seed]['ledger_dir']+'/'+row['file'],row['sha256'])
    n = row['n_actions']
    spec = dict(a_type=('i1',(n,)),o_slot=('<i2',(n,)),i_index=('<i4',(n,)),top1=('<i2',(n,)),
                traj=('<f4',(n,6,60,5)),probs=('<f4',(n,6)))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        need(set(z.files)==set(spec)|{'side_json'})
        h = {k:array(z,k) for k in spec}
        side = json.loads(array(z,'side_json').tobytes())
    for k,(dt,shape) in spec.items():
        need(h[k].dtype==np.dtype(dt) and h[k].shape==shape)
    need(side['window_id']==w.key and side['cache_npz_sha256']==w.cache_hash and side['n_actions']==n)
    for k in ('slot_ids','cand_ids'):
        side[k] = tuple(side[k])
        need(side[k]==w.meta[k])
    need(m.LED.actions_for(w.meta)==list(zip(h['a_type'],h['o_slot'],h['i_index'])))
    need(np.array_equal(h['top1'],h['probs'].argmax(1)))
    return frozen(h),frozen(identity.compact_side(side))


def decisions(io1, seed, rows, ws):
    p = PINS[seed]
    raw = io1.read('a1_%d'%seed,PRIVATE+'/system_%d.npz'%seed,p['a1'],p['a1_size'])
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        meta = metadata(z)
        bind = meta['bindings']
        need(bind['fit_handoff']==p['fit'])
        need(bind['ledger']==dict(ledger_header=p['ledger_header_sha256'],ledger_index=p['ledger_index_sha256']))
        ids = meta['action_identity']
        need(set(ids)==set(rows))
        for key,row in rows.items():
            need(ids[key]=={k:row[k] for k in ('n_actions','sha256','cache_npz_sha256')})
        def read(arm,k,dt,shape):
            ref = meta['actions'][arm][k]
            need(set(ref)=={'array'})
            x = array(z,ref['array'])
            need(x.shape==shape and x.dtype==np.dtype(dt))
            return x
        gate = {a:read(a,'acted','?',(COUNT,)) for a in ('S','N6')}
        paths = {a:read(a,'output','<f8',(COUNT,30,2)) for a in gate}
        need(all(np.isfinite(x).all() for x in paths.values()))
        chosen = read('S','ungated_row','<i8',(COUNT,))
        masked = np.full(COUNT,-1,dtype='<i8')
        for i,w in enumerate(ws):

            if gate['S'][i]:
                j = int(chosen[i])
                need(w.L>0 and 0<=j<rows[w.key]['n_actions'])
                masked[i] = j

        return (dict(acted=gate['S'],ungated_row=immutable(masked),output=paths['S']),
                dict(acted=gate['N6'],output=paths['N6']))


def coefficients(m,io1,seed):
    p = PINS[seed]
    blob = io1.read('fit_%d'%seed,ROOT+'/inputs/handoffs/s%d.bin'%seed,p['fit'],236889,0o400)
    cols = ['ctx_'+k for k in m.FV.CTX_NAMES]+['N_w_div100','L_w_div100','ego_speed_t0_mps_cache_anchor']+list(m.LH.S0S_NAMES)
    # The approved full-file digest authenticates descriptive metadata. Independently
    # bind every decision-relevant identity component before the original decoder.
    z = json.loads(blob[16:16+(1<<17)].decode('ascii'))['identity']
    need(z['system']==seed and z['mode']=='real' and z['binding_sha256']==p['binding'])
    need(z['checkpoint']['filename']==p['checkpoint_filename'] and z['checkpoint']['sha256']==p['checkpoint_sha256'])
    need(z['f0_columns']==cols and z['pdiff_columns']==cols[:20])
    return interface.project(m,blob,p['fit'],z),tuple(cols),tuple(z['f0_columns'])
