"""PC-only, label-free first-round references. In-memory inputs from a trusted host.
No path reader, selection, fit, labels or implicit authorization. Require an
independent per-seed own_base final manifest, including the selection JSON.
"""
from types import SimpleNamespace as Obj
import hashlib
import json
import math
import numpy as np
import torch
from pairs241 import SEEDS, need, digest

DELTA_WF = 2.4881979157507845
DIMS = {'P_del':43, 'G_direct':111}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def decode(data):
    def unique(items):
        need(len(items) == len(dict(items)), 'duplicate key')
        return dict(items)
    return json.loads(data, object_pairs_hook=unique)


def files(system, policy):
    stem = f'{policy}_s{system}'
    if policy=='H_cv':
        return (f'selection/{stem}.json',)
    return (f'selection/{stem}.json',) + tuple(f'final/{stem}_{part}.{ext}'
             for part in ('standardizer','weights') for ext in ('json','bin'))


def load_final(system, policy, independent_sha, raw, C):
    # independent_sha pins the host-authenticated mapping, not a value in the payload
    paths = files(system, policy)
    m = raw['manifest']
    need(sha(m) == digest(independent_sha), 'source manifest')
    manifest = decode(m)
    need(manifest == dict(source='own_base', system=system, policy=policy,
                          files={k:sha(raw[k]) for k in paths}) and set(raw) == set(paths) | {'manifest'},
         'wrong system, scope or file')
    final = decode(raw[paths[0]])['final']
    ch = final['chosen']
    if policy=='H_cv':
        tau = ch['tau']
        need(ch['T'] is None and ch in final['candidates'] and type(ch['grid']) is int
             and 1 <= ch['grid'] <= 12 and (tau in ('-Infinity','Infinity') or
             type(tau) in (float,int) and math.isfinite(tau)), 'H_cv selection')
        return Obj(tau=float(tau), grid=ch['grid'], source=independent_sha)
    need(final['final_seed'] == C.derived_seed(system, C.FINAL_A, 5) and
         ch['T'] in C.BUDGETS and ch in final['candidates'] and 1 <= ch['grid'] <= 12, 'chosen final')
    tau = ch['tau']
    need(tau in ('-Infinity','Infinity') or type(tau) in (float,int) and math.isfinite(tau), 'tau')
    def parse(index, part, layouts):
        meta, b = decode(raw[paths[index]]), raw[paths[index+1]]
        need(meta['byte_order']=='little' and meta['bin_sha256']==sha(b)==final[part+'_file_sha256'],
             'array bytes')
        need([r['key'] for r in meta['arrays']] == sorted(layouts), 'layout keys')
        pos, vals = 0, {}
        for row in meta['arrays']:
            key = row['key']
            typ, shape = layouts[key]
            need(row['dtype']==typ and tuple(row['shape'])==shape and row['offset']==pos, 'layout')
            x = np.frombuffer(b, '<'+np.dtype(typ).str[1:], math.prod(shape), pos).reshape(shape)
            need(np.isfinite(x).all(), 'nonfinite final')
            vals[key] = x
            pos += x.nbytes
        need(pos == len(b), 'trailing bytes')
        return vals
    dim = DIMS[policy]
    a = parse(1, 'standardizer', {k:('int8' if k=='mask' else 'float64',(dim,))
                                 for k in ('mean','sd','mask')})
    need(np.array_equal(a['mask'], a['sd'] < 1e-6) and (a['sd'] >= 0).all(), 'mask')
    std = C.Standardizer(a['mean'], a['sd'], a['mask'].astype(bool))
    need(std.digest()==final['standardizer_sha256'], 'standardizer')
    net = C.make_net(dim, 0)
    weights = parse(3, 'weights', {k:('float32',tuple(t.shape)) for k,t in net.state_dict().items()})
    return Obj(std=std, net=net, state={k:torch.from_numpy(v.copy()) for k,v in weights.items()},
               tau=float(tau), grid=ch['grid'], T=ch['T'], source=independent_sha)


def lock(metadata, ledgers, windows, models, C, fv):
    """Consume an authenticated window stream in original order. Bound memory at
    one original score batch per policy. No score sharing across systems.
    """
    need(C.K==fv.K==31 and tuple(ledgers)==tuple(models)==SEEDS and
         all(set(m)==set(DIMS)|{'H_cv'} for m in models.values()), 'systems or policies')
    rows = metadata['rows']
    keys = tuple(r['key'] for r in rows)
    n = len(rows)
    need(n and n==len(set(keys)) and all(len(l.windows)==n for l in ledgers.values()), 'coverage')
    ev = np.array([i for i,r in enumerate(rows) if r['excess']>0], dtype=np.int64)
    lens = np.array([31*rows[i]['excess'] for i in ev], dtype=np.int64)
    start = lens.cumsum()-lens
    N = int(lens.sum())
    dev = Obj(n=n, n_rows=lens, row_off=start, row_o=np.empty(N, dtype=np.int64))
    dev.n_repl,dev.repl_eval = len(ev),ev
    dev.cand_off = start//31
    dev.m_o = np.empty((len(ev),31),np.float64)
    dev.m_i = np.empty(N//31,np.float64)
    jh = 0
    cfg = C.Config(device='cpu')
    B = cfg.score_batch
    need(B == 65536, 'score batch')
    names = {'P_del':'x_o','G_direct':'x_oi'}
    total = {'P_del':len(ev)*31, 'G_direct':N}
    scores = {s:{p:np.empty(total[p]) for p in DIMS} for s in SEEDS}
    buf = {p:np.empty((min(B,total[p]),d),np.float64) for p,d in DIMS.items()}
    seen = dict.fromkeys(DIMS,0)
    def add(p, matrix):
        while len(matrix):
            i = seen[p]
            a = i % B
            size = min(len(matrix), B-a)
            buf[p][a:a+size] = matrix[:size]
            j = seen[p] = i+size
            if j%B == 0 or j == total[p]:
                size2 = a+size
                view = Obj(**{names[p]:buf[p][:size2]})
                for s in SEEDS:
                    m = models[s][p]
                    scores[s][p][j-size2:j] = C.predict(view,cfg,p,m.std,m.state,m.net,np.arange(size2))
            matrix = matrix[size:]
    count = 0
    for i,w in enumerate(windows):
        count += 1
        L = len(w.candidate_ids)
        k = w.key
        need(i<n and json.loads(keys[i]) == [k['recording_id'],k['anchor_us'],k['center_id']]
             and L==rows[i]['excess'], 'feature key')
        for ledger in ledgers.values():
            r = ledger.windows[i]
            need(r['key']==k and tuple(r['slot_ids'])==w.slot_ids
                 and tuple(r['candidate_ids'])==w.candidate_ids, 'feature identity')
        if not L:
            continue
        x = fv.window_features(dict(s0_obj_trajs=w.s0['obj_trajs'], s0_obj_trajs_mask=w.s0['obj_trajs_mask'],
             cand_obj_trajs=w.candidates['obj_trajs'], cand_obj_trajs_mask=w.candidates['obj_trajs_mask'],
             slot_ids=w.slot_ids, cand_ids=w.candidate_ids, N_w=31+L, L_w=L))
        need(x['x_o'].shape==(31,43) and x['x_oi'].shape==(31*L,111)
             and np.isfinite(x['x_o']).all() and np.isfinite(x['x_oi']).all(), 'features')
        hv = fv.hcv_window(w.s0['obj_trajs'],w.s0['obj_trajs_mask'],
                           w.candidates['obj_trajs'],w.candidates['obj_trajs_mask'])
        off = seen['G_direct']
        need(i==ev[jh] and off==start[jh],'H_cv offset')
        dev.m_o[jh] = [np.nan if a is None else a for a in hv['m_o']]
        dev.m_i[off//31:off//31+L] = [np.nan if a is None else a for a in hv['m_i']]
        jh += 1
        dev.row_o[off:off+31*L] = x['o']
        for p in DIMS:
            add(p, x[names[p]])
    need(count==n and seen==total, 'unconsumed features')
    need(jh==len(ev),'H_cv count')
    dev.hcv_s,dev.hcv_row = C.Dev._hcv(dev)
    wins = np.arange(len(ev))
    e,hs,hb = C.hcv_scored(dev,wins)
    locked = {s:{} for s in SEEDS}
    for s in SEEDS:
        def put(name,m,act):
            locked[s][name] = dict(system=s, ledger_sha=ledgers[s].sha256, keys=keys,
                    seal_sha=m.source, actions=act, source_grid=m.grid)
        h = models[s]['H_cv']
        put('H_cv',h,C.apply_threshold(dev,'swap',hs,hb,h.tau,e))
        put('H_cv_tau0',h,C.apply_threshold(dev,'swap',hs,hb,0.,e))
        for p in DIMS:
            m = models[s][p]
            sc,best,pred = C.window_scores(dev,p,wins,scores[s][p])
            act = C.apply_threshold(dev,C.kind_of(p),sc,best,m.tau,ev,pred,m.T)
            put(p,m,act)
            if p=='G_direct':
                put('G_direct_forced',m,C.apply_threshold(dev,'swap',sc,best,-math.inf,ev,pred,m.T))
    return locked
