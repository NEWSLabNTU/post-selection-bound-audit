"""07 K7 diagnostic candidate. No CLI, file reader, launcher, permission, or persistence.
Only an independently authorized caller could supply the verified in-domain stream,
modules, runtime, input buffers and process isolation. Never return private rows.
"""
import hashlib
import json
import re
import sys
from collections import Counter
import numpy as np

JOB = '99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda'
GPU = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
MODEL = dict(seed=20261007, checkpoint_epoch=40, run_id='15404687ffde446a8234d0bc8a30dbfa',
             checkpoint_sha256='298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b',
             weights_spec_sha256='8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7',
             formal_config_sha256='48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2',
             a1_eval_config_sha256='b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb')
KEYS = ('traj','probs','kept_ids','kept_traj','top1')
CASES = ('original32','formula32','formula64')
LAYERS = 6
ORDER = tuple(range(64))


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def admit(ledger, job_bytes, increment_mib, outstanding_mib):
    """One process at a time. Caller checks owner, permit, scope and signs budget.
    ledger is the approved 07 resource version, not the historical idle-card version.
    """
    need(hashlib.sha256(job_bytes).hexdigest() == JOB, 'job')
    job = json.loads(job_bytes)
    need(job['gpu_uuid'] == GPU and job['seed'] == MODEL['seed'] and
         job['checkpoint_sha256'] == MODEL['checkpoint_sha256'], 'binding')
    need(type(increment_mib) is int and increment_mib > 0 and
         type(outstanding_mib) is int and outstanding_mib >= 0, 'budget')
    ok, info = ledger.card_free(job, increment_mib)
    need(ok and info['uuid'] == GPU and info['incremental_mib'] == increment_mib
         and info['free_mib'] - outstanding_mib >= increment_mib, 'insufficient or unknown')
    return job, dict(info, outstanding_mib=outstanding_mib)


def same(a, b):
    return all(np.array_equal(a[k], b[k]) for k in KEYS)


def gap(a, b):
    delta = a['traj'].astype(np.float64) - b['traj'].astype(np.float64)
    return float(np.sqrt((delta**2).sum(-1)).max())


def row(data, i):
    return {k: data[k][i:i+1].copy() for k in KEYS}


def validate(data, n, dtype):
    t,p,k,u,q = (data[f] for f in KEYS)
    need(t.shape == (n,64,30,2) and p.shape == (n,64) and k.shape == (n,6)
         and u.shape == (n,6,30,2) and q.shape == (n,), 'prediction shape')
    need(all(x.dtype == dtype and np.isfinite(x).all() for x in (t,p,u))
         and k.dtype.kind in 'iu' and q.dtype.kind in 'iu', 'prediction dtype')
    need(np.all((p >= 0) & (p <= 1)) and np.all(np.abs(p.sum(1,dtype=np.float64)-1) <= 1e-6)
         and np.array_equal(q,p.argmax(1)), 'probabilities')
    need(np.all((k >= 0) & (k < 64)) and np.all(np.diff(np.sort(k,axis=1),axis=1) != 0)
         and np.array_equal(t[np.arange(n)[:,None],k],u), 'kept')


def select_windows(listed, stored):
    """listed = verified L.window_list in original order. stored yields verified
    (side, five_fields) once in matching order, after header/list/shard authentication.
    Only the selected subset is retained in process memory.
    """
    need(len(listed) == 2915 and len({r['window_id'] for r in listed}) == 2915, 'list')
    fixed = {k*2915//60 for k in range(60)}
    picked = []
    above = severe = total = 0
    for i,(side,data) in enumerate(stored):
        need(i < len(listed), 'count')
        r = listed[i]
        need(r['index'] == i and r['window_id'] == side['window_id'] and
             r['history_sha256'] == side['input_sha256'] and side['seed'] == MODEL['seed']
             and side['checkpoint_sha256'] == MODEL['checkpoint_sha256']
             and side['strict'] is False and side['packing'] == 'formal'
             and side['batch_size'] == 128 and side['n_actions'] == 3, 'side')
        slots, cand = side['slot_ids'], side['cand_ids']
        v = sum(x is not None for x in slots)
        need(len(slots)==32 and v>=1 and all(x is not None for x in slots[:v])
             and (not cand or v==32), 'slots')
        m = 1 + (v-1)*(1+len(cand))
        n = min(128,m)
        need((r['n_slots'],r['n_candidates'],r['n_actions'])==(v,len(cand),m)
             and side['packings']==['alone',f'first of {n}',f'last of {n}'], 'length')
        hs = side['tensor_sha256']
        need(len(hs)==3 and hs==[hs[0]]*3 and re.fullmatch('[0-9a-f]{64}',hs[0]), 'tensor')
        validate(data,3,np.float32)
        a,b = row(data,0),row(data,1)
        need(same(b,row(data,2)), 'rotation')
        g = gap(a,b)
        over = g > 1e-4
        above += int(over)
        severe += int(g > 1e-3)
        if i in fixed or over:
            picked.append(dict(r=r,side=side,n=n,listed=over,A=a,B=b))
        total += 1
    need((total,above,severe)==(2915,11,1), 'support')
    return picked


def formula32(ops, modules):
    """Fresh separate process. Reuse the exact r3 functions and KNN conversion.
    No adapter or default dtype conversion. Never called on the original path.
    """
    knn = modules['unitraj.models.mtr.ops.knn.knn_utils']
    original = knn.knn_batch_mlogk
    knn.knn_batch_mlogk = lambda xyz,q,*rest: original(xyz.float().contiguous(),q.float().contiguous(),*rest)
    for name in ('attention_utils','attention_utils_v2'):
        target = modules['unitraj.models.mtr.ops.attention.' + name]
        target.attention_weight_computation = ops.pair_weight
        target.attention_value_computation = ops.pair_value


def observe(layers, query_order, batch):
    # Order evidence from the bound decoder trace, never inferred from lengths or NMS.
    need(len(layers)==len(query_order)==LAYERS, 'layer count')
    out = []
    for j in range(LAYERS):
        x = layers[j]
        need(tuple(query_order[j]) == ORDER, 'query order')
        need(x.ndim==3 and tuple(x.shape[:2])==(batch,64) and x.shape[2]>0, 'layer dimensions')
        y = x[0]
        if hasattr(y,'detach'):
            y = y.detach().cpu().numpy()
        need(y.dtype.kind in 'iu', 'selection indices')
        out.append(y.copy())
    return out


def changes(left, right):
    need(len(left)==len(right)==LAYERS, 'layer count')
    total = 0
    for j in range(LAYERS):
        a,b = left[j],right[j]
        need(a.shape == b.shape and a.ndim==2 and a.shape[0]==64 and a.shape[1]>0, 'selection shape')
        total += int((a != b).any(axis=-1).sum())
    return total


def check_adapter(adapter, flags, torch):
    need(all(adapter.identity.get(k)==v for k,v in MODEL.items()), 'model identity')
    need(adapter.identity['container']['strict_load']==dict(missing=[],unexpected=[])
         and adapter.future_fill is None and not adapter.model.training, 'model mode')
    need(flags['mode']=='real' and flags['device_name']=='NVIDIA GeForce RTX 4090'
         and flags['matmul_precision']==torch.get_float32_matmul_precision()=='highest'
         and flags['deterministic_algorithms'] is False and flags['cudnn_benchmark'] is False
         and not torch.are_deterministic_algorithms_enabled() and not torch.backends.cudnn.benchmark
         and torch.get_num_threads()==1, 'execution flags')


def run_variant(variant, runtime, picked):
    """Private runtime from the authorized caller, after admit and original build_adapter.
    Main process calls original32 then formula64. Fresh process calls formula32.
    runtime.inputs is a previously authenticated in-memory mapping. runtime.query_order
    must supply original raw query order per observed layer from the bound decoder.
    No input path, construction of the model, or dispatch here.
    """
    a, torch = runtime.adapter,runtime.torch
    need(variant in CASES and runtime.previous == ('original32' if variant=='formula64' else None), 'sequence')
    check_adapter(a,runtime.flags,torch)
    need(torch.get_default_dtype()==torch.float32, 'starting dtype')
    if variant=='formula32':
        formula32(runtime.ops,sys.modules)
    elif variant=='formula64':
        runtime.ops.to_double(a,torch)
    dtype = np.float64 if variant=='formula64' else np.float32
    need(torch.get_default_dtype()==(torch.float64 if variant=='formula64' else torch.float32), 'dtype')
    sel = runtime.selections
    need(a.model.motion_decoder.apply_dynamic_map_collection is sel, 'selection hook')
    result = []
    for w in picked:
        r,s,n = w['r'],w['side'],w['n']
        meta, arrays, digest = runtime.inputs[r['window_id']]
        need(digest == r['history_sha256'] and all(meta[k]==s[k] for k in
             ('window_id','slot_ids','cand_ids','target_id')), 'input identity')
        actions = runtime.entry.editor.enumerate_actions(meta['slot_ids'],meta['cand_ids'])
        need(len(actions)==r['n_actions'] and n==min(128,len(actions)), 'enumeration')
        pair = {}
        for label,idx in [('A',[0]),('B',list(range(n)))]:
            before = len(a.batch_sizes)
            sel.start()
            pred,_,hashes,sizes = runtime.ledger.run_rows(runtime.entry,a,meta,arrays,actions,idx,128)
            need(sel.impose is None and sizes==a.batch_sizes[before:]==[len(idx)], 'observed length')
            need(hashes[0]==s['tensor_sha256'][0], 'native tensor')
            validate(pred,len(idx),dtype)
            layers = observe(sel.layers,runtime.query_order(a.model.motion_decoder,sel),len(idx))
            pair[label] = (row(pred,0), layers, sizes[0])
        result.append((r['window_id'],pair))
    check_adapter(a,runtime.flags,torch)
    runtime.previous = variant
    return result


def summarize(picked, runs, judge):
    """Only this aggregate may be reviewed for eventual administrative output.
    judge = original judge_float64_r2.judge. No secondary control affects F1-F5.
    """
    count = len(picked)
    need(set(runs)==set(CASES) and all(len(v)==count for v in runs.values()), 'coverage')
    need(60<=count<=71 and sum(w['listed'] for w in picked)==11, 'union')
    facts, groups, fields = [], {}, Counter()
    for i,w in enumerate(picked):
        n = w['n']
        group = groups.setdefault(n,dict(windows=0,listed=0,comparisons={}))
        group['windows'] += 1
        group['listed'] += int(w['listed'])
        by = {}
        for variant in CASES:
            wid,pair = runs[variant][i]
            need(wid==w['r']['window_id'] and set(pair)=={'A','B'}, 'join')
            for tag in 'AB':
                data,layers,size = pair[tag]
                need(size==(1 if tag=='A' else n), 'observed length')
                validate(data,1,np.float64 if variant=='formula64' else np.float32)
                by[variant,tag] = data,layers
        def compare(name,left,right):
            x,l = by[left]
            z,r = by[right]
            d = 1000*gap(x,z)
            flips = changes(l,r)
            rec = group['comparisons'].setdefault(name,dict(max_mm=0.,changed_windows=0,above_100um=0,above_1mm=0))
            rec['max_mm'] = max(rec['max_mm'],d)
            rec['changed_windows'] += int(flips>0)
            rec['above_100um'] += int(d>0.1)
            rec['above_1mm'] += int(d>1.)
            return d,flips
        packing = {k:compare('packing_'+k,(k,'A'),(k,'B')) for k in CASES}
        distance = {}
        for tag in 'AB':
            compare('implementation_'+tag,('original32',tag),('formula32',tag))
            compare('precision_'+tag,('formula32',tag),('formula64',tag))
            distance[tag] = compare('original_vs_double_'+tag,('original32',tag),('formula64',tag))[0]
            for key in KEYS:
                fields[tag+'_'+key] += int(np.array_equal(by['original32',tag][0][key],w[tag][key]))
        x,y = (by['formula64',t][0] for t in 'AB')
        facts.append(dict(listed_over=w['listed'], A_is_stored=same(by['original32','A'][0],w['A']),
                          B_is_stored=same(by['original32','B'][0],w['B']),
                          gap32_mm=packing['original32'][0],changed32=packing['original32'][1],
                          gap64_mm=packing['formula64'][0],changed64=packing['formula64'][1],
                          A32_A64_mm=distance['A'],B32_B64_mm=distance['B'],
                          prob_gap64=float(np.abs(x['probs']-y['probs']).max()),
                          same_top1_64=bool(x['top1'][0]==y['top1'][0])))
    checks = {name.split()[0]:bool(ok) for name,ok in judge(facts)}
    need(list(checks)==['F1','F2','F3','F4','F5'], 'judge')
    large = [f for f in facts if f['gap32_mm']>1]
    stable = [f for f in facts if f['gap32_mm']>0.1 and not f['changed32']]
    return dict(tested=count,listed=11,overlap=71-count,criteria=checks,
                historical_rule='cause established: single-precision rounding, amplified by map selection'
                if all(checks.values()) else 'cause NOT established',
                numerical_equal_counts=dict(fields),by_n=groups,
                max_mm={k:max(f[k] for f in facts) for k in ('gap32_mm','gap64_mm','A32_A64_mm','B32_B64_mm')},
                upper_median_mm={k:sorted(f[k] for f in facts)[count//2] for k in ('A32_A64_mm','B32_B64_mm')},
                changed_windows={k:sum(f[k]>0 for f in facts) for k in ('changed32','changed64')},
                above_1mm=len(large),above_1mm_changed=sum(f['changed32']>0 for f in large),
                above_100um_unchanged=len(stable),
                above_100um_unchanged_max_mm=max([f['gap32_mm'] for f in stable],default=0.),
                max_prob_gap64=max(f['prob_gap64'] for f in facts),
                top1_equal64=all(f['same_top1_64'] for f in facts))
