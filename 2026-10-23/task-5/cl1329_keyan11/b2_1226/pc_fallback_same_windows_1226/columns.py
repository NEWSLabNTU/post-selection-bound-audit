"""Narrow extraction from pinned buffers. No filesystem access. Inputs in original domain only."""
import csv, io, json, math, re, struct
import numpy as np
from fallback import ARMS,need,bits,real

T1=('NDPNet','DenseTNT')
BASE='/home/thsxw/'
ROOT=dict(NDPNet='cl1330_ndp_t1_NDPNet-CL1330-T1-a01',DenseTNT='womd_recv_v1/DenseTNT_CL1330_T1',
          AutoBot='cl436_womd_reader/formal_dev35_evo20/run-root/seed',Wayformer='WF-MAIN-CL1313-a01')


def paths(model,seed):
    d=BASE+ROOT[model]+'/'
    if model in T1:
        return [d+'restricted/'+str(seed)+'/'+x for x in ('seed.json','actions.jsonl')]
    if model=='AutoBot':
        return [d+str(seed)+'/'+x for x in ('SEED_AGGREGATES.json','ARM_GAINS.csv','window_quantities.csv')]
    return [d+'WF-MAIN-CL1313-'+str(seed)[-2:]+'-a01/private/REDUCED.bin']


def pairs(items):
    d={}
    for k,v in items:
        need(k not in d,'duplicate')
        d[k]=v
    return d


def parse(b):
    return json.loads(b,object_pairs_hook=pairs)


def reduced(data):
    # REDUCED.bin, unpickle-free, arrays are views of the same authenticated buffer.
    size=struct.unpack('>Q',data[:8])[0]
    pos=8+size
    def decode(x):
        nonlocal pos
        if type(x)!=list: return x
        if x[0]=='a':
            _,dt,shape=x
            dtype=np.dtype(dt)
            need(not dtype.hasobject and all(type(i) is int and i>=0 for i in shape),'wf-type')
            k=math.prod(shape)
            a=np.frombuffer(data,dtype=dtype,count=k,offset=pos).reshape(shape)
            pos+=k*dtype.itemsize
            return a
        tag,items=x
        if tag=='map': return pairs((decode(k),decode(v)) for k,v in items)
        need(tag in ('t','l'),'wf-tag')
        return (tuple if tag=='t' else list)(map(decode,items))
    z=decode(parse(data[8:pos]))
    need(pos==len(data) and len(z)==12,'wf-size')
    return z


def read_csv(buf):
    rd=csv.DictReader(io.StringIO(buf.decode('utf-8-sig'),newline=''))
    need(len(set(rd.fieldnames))==len(rd.fieldnames),'csv-keys')
    rows=list(rd)
    need(all(None not in r and None not in r.values() for r in rows),'csv-row')
    return rows


def at(obj,path):
    for k in path: obj=obj[k]
    return obj


def decision(v,mode):
    if mode=='row': return int(v)>=0
    if isinstance(v,str):
        need(v in ('0','1'),'format')
        v=int(v)
    need(mode in ('flag','abstain') and v in (False,True),'format')
    return bool(v) if mode=='flag' else not bool(v)


def sources(policy,inc,stored,known,meta,fold,model):
    """Policy must be independently reviewed and pinned upstream. Never infer absence."""
    need(set(policy)==set(ARMS),'policy')
    on=[]; source={}; counts={}
    for k,x in zip(ARMS,inc):
        p=policy[k]
        need(re.fullmatch('[0-9a-f]{64}',p['proof']) and p['proof']!='0'*64,'evidence')
        mode=p['mode']
        if k in known:
            need(mode=='record','prefer-bit')
            b=bits(known[k],len(x))
        elif mode=='absent':
            need(p['absence_confirmed'] is True,'absence')
            b=x!=0
        else:
            need(mode in ('flag','row','abstain') and p['path'],'field')
            vs=at(stored,p['path']) if model=='Wayformer' else [at(r,p['path']) for r in stored]
            b=bits([decision(v,mode) for v in vs],len(x))
        source[k]=dict(method='increment_nonzero' if mode=='absent' else mode,proof=p['proof'])
        on.append(b)
        t={}
        checks=p['counts']
        need(set(checks)<= {'total','fold'} and p['counts_reviewed'] is True,'count-review')
        if 'total' in checks: t['total']=at(meta,checks['total'])
        if 'fold' in checks:
            # Explicit per-fold paths. Never spread totals or take training counts.
            t['fold']={f:at(meta,path) for f,path in checks['fold'].items()}
        if model=='AutoBot' and k in meta['arms']['acted_counts']:
            need(checks.get('total')==['arms','acted_counts',k],'ab-total')
        if model=='AutoBot':
            for e in meta['arms']['per_fold'].get(k,[]):
                # A chosen.acted may describe the tuning sample. Do not silently
                # count this as evaluation or silently drop an evaluation count.
                for name,obj in [('outer',e),('chosen',e.get('chosen') or {})]:
                    if 'acted' in obj:
                        f=str(int(e['outer_fold']))
                        kind=p['acted_scope'][name]
                        need(kind in ('evaluation','training'),'ab-scope')
                        if kind=='evaluation':
                            need(t['fold'][f]==obj['acted'],'ab-fold')
        counts[k]=t
    return np.stack(on),source,counts



def source_switches(model,policy,known,stored,inc,direct,n):
    """Revisit the two approved source columns in the same parsed object, before permutation."""
    result=[]
    for i,k in enumerate(('CG|F0','S|F0')):
        p=policy[k]
        mode=p['mode']
        if mode=='record':
            if model in T1 and i==1:
                b=[r['S_action'] is not None for r in stored]
            elif model in T1:
                b=[not r['CG_abstain'] for r in stored]
            else:
                need(model=='AutoBot' and i==1,'same-mode')
                b=[int(r['S_F0_action_row'])>=0 for r in stored]
        elif mode=='absent':
            need(k not in known and p['absence_confirmed'] is True,'absence')
            # The stage-2 zero agreement is already mandatory for AutoBot.
            b=(direct if model=='AutoBot' else inc)[i]!=0
        else:
            raw=at(stored,p['path']) if model=='Wayformer' else [at(r,p['path']) for r in stored]
            b=[decision(v,mode) for v in raw]
        result.append(bits(b,n))
    return np.stack(result)


def extract(model,seed,buffers,policy,ids,folds,expected_pass,draw_sha):
    n=len(ids)
    known={}
    direct=None
    if model in T1:
        meta=parse(buffers[0])
        if model=='NDPNet': need(meta['bootstrap']['sha']==draw_sha,'bootstrap')
    elif model=='AutoBot':
        meta=parse(buffers[0])
        need(int(meta['n'])==n,'ab-n')
    else:
        z=reduced(buffers[0])
        meta=z[3]
    need(type(expected_pass) is bool and meta['gate']['pass'] is expected_pass,'pass')
    if not expected_pass: return None
    if model in T1:
        # Do not use an action score, truth or any secondary arm to reconstruct a gate.
        rr=[];keys=[];own=[];fs=[];idx=[]
        for line in io.BytesIO(buffers[1]):
            if not line.strip(): continue
            r=parse(line)
            keys.append(r['id']); own.append(len(r['outside'])>=1)
            fs.append(int(r['fold'])); idx.append(int(r['index']))
            rr.append(r['F0-29'])
        need(len(keys)==n and all(a<b for a,b in zip(idx,idx[1:])),'index')
        if model=='NDPNet' and seed==20261006: need(tuple(keys)==tuple(ids),'canon')
        B=real([r['C_eval'] for r in rr],n)
        need(all('C|F0' in r['other_totals'] for r in rr),'same-column')
        plain=real([r['other_totals']['C|F0'] for r in rr],n)-B
        s0=real([r['S'] for r in rr],n)
        c0=real([r['other_totals']['C|F0'] for r in rr],n)
        inc=np.stack([real([r[name] if name in ('S','N6') else r['other_totals'][k] for r in rr],n)-B
                      for k,name in zip(ARMS,('CG','S','Sdonor','N6'))])
        w1,w4=inc[1],inc[3]
        for key,v in [('W1',w1),('W4',w4),('W2',w1-w4)]:
            need(np.max(np.abs(real([r[key] for r in rr],n)-v))<=1e-3,'stored-W')
        for k in ARMS:
            name=k.split('|')[0]+'_abstain'
            if any(name in r for r in rr):
                need(all(type(r.get(name)) is bool for r in rr),'partial')
                known[k]=np.array([not r[name] for r in rr])
        for r,b in zip(rr,known[ARMS[1]]):
            a=r['S_action']
            need((type(a) is list and len(a)==3 and a[0]=='R') if b else a is None,'S-row')
        legacy=known.get(ARMS[3],w4!=0)
        stored=rr
    elif model=='AutoBot':
        rr=read_csv(buffers[1])
        wq=pairs((x['window_id'],int(x['L_w'])) for x in read_csv(buffers[2]))
        keys=[r['scenario_id'] for r in rr]
        need(set(keys)==set(wq),'ab-pair')
        fs=[int(r['fold']) for r in rr]
        own=bits([int(r['replaceable']) for r in rr],n)
        need(np.array_equal(own,[wq[k]>=1 for k in keys]),'ab-mask')
        get=lambda name: real([r[name] for r in rr],n)
        B=get('C_eval_minus_S0_mm')
        need(all('C_F0_total_mm' in r for r in rr),'same-column')
        plain=get('C_F0_total_mm')-B
        s0=get('S_F0_total_mm')
        c0=get('C_F0_total_mm')
        total=np.stack([get(k.replace('|','_')+'_total_mm') for k in ARMS])
        inc=total-B
        # Stored increments and reconstructed increments have distinct jobs.
        labels=[k.replace('|','_')+'_increment_mm' for k in ARMS]
        need(all(key in r for r in rr for key in labels),'ab-column')
        direct=np.stack([get(key) for key in labels])
        w1,w4=direct[1],direct[3]
        for i,v in enumerate(direct):
            need(np.max(np.abs(v+B-total[i]))<=1e-3,'ab-W')
        need(np.max(np.abs((inc[1]-inc[3])-(w1-w4)))<=1e-3,'ab-W2')
        known[ARMS[1]]=[int(r['S_F0_action_row'])>=0 for r in rr]
        # Only an authenticated absence permits a proxy (enforced by sources).
        # Numeric tolerance never authorizes a change of the proxy gate.
        for i,k in enumerate(ARMS):
            if k not in known and policy[k]['mode']=='absent':
                need(np.array_equal(direct[i]==0,inc[i]==0),'ab-zero')
        legacy=w4!=0
        stored=rr
    else:
        b7=z[11]; arms=np.asarray(z[10])
        need(arms.shape==(n,18) and np.shape(meta['duals'][0])==(n,8),'wf-shape')
        need(len(z[9])==len(b7)==n and all(len(w[1])==int(x[1]) for w,x in zip(z[9],b7)),'wf-own')
        keys=[r[0] for r in b7]; own=[int(r[1])>=1 for r in b7]
        F=dict(zip(ids,folds)); fs=[F[k] for k in keys]
        inc=arms[:,[1,2,3,12]].T.astype(float)
        # The original WF arm matrix contains increments, not totals.
        B=real(np.asarray(meta['duals'][0])[:,0],n)
        plain=real(arms[:,0],n)
        s0=real(arms[:,2],n)
        c0=real(arms[:,0],n)
        w1,w4=inc[1],inc[3]
        legacy=w4!=0
        stored=z
        meta={'zv':meta,'stats':z[6]}
    ix=pairs((w,i) for i,w in enumerate(keys))
    need(len(ix)==n and set(ix)==set(ids),'bijection')
    perm=[ix[w] for w in ids]
    fold=np.array(fs)[perm]
    need(np.array_equal(fold,folds),'fold')
    on,source,counts=sources(policy,inc,stored,known,meta,fs,model)
    if model=='AutoBot':
        # A genuine opening can earn zero. Both representations must vanish
        # on a genuine closure, including when addition lost the increment.
        need((direct[~on]==0).all() and (inc[~on]==0).all(),'closed')
    switches=source_switches(model,policy,known,stored,inc,direct,n)
    same=dict(plain=plain[perm],base=B[perm],s_raw=s0[perm],c_raw=c0[perm],
              switches=switches[:,perm])
    return dict(seed=seed,ids=ids,fold=fold,own=bits(own,n)[perm],inc=inc[:,perm],same=same,
                on=on[:,perm],counts=counts,source=source,old=(w1[perm],w4[perm],legacy[perm]))
