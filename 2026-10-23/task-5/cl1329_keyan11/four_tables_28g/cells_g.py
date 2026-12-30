"""Narrow adapters from the approved December readers. Open no paths."""
import ast,csv,hashlib,io,json,math,struct
import numpy as np
import table2 as t
import extensions as e
import old_g
from table2 import need,SEEDS,MODELS

def fold_of(wid):
    """features.scenario_fold (wf16 readers39/features.py lines 23-25)."""
    return int(hashlib.sha256(('womd-fold-v1|' + wid).encode('utf-8')).hexdigest(), 16) % 5

def oid(x):
    try:
        return str(int(x))
    except (TypeError, ValueError):
        return str(x)

def reduced_load(data):
    """reduced.py load(): 8-byte big-endian header length, JSON header, then array blocks."""
    size = struct.unpack('>Q', data[:8])[0]
    pos = [8 + size]
    need(pos[0] <= len(data), 'header')

    def dec(x):
        if type(x) != list:
            return x
        if x[0] == 'a':
            _, dt, shape = x
            dtype = np.dtype(dt)
            k = math.prod(shape)
            end = pos[0] + dtype.itemsize * k
            need(end <= len(data), 'block')
            a = np.frombuffer(data, dtype=dtype, count=k, offset=pos[0]).reshape(shape).copy()
            pos[0] = end
            return a
        tag, items = x
        if tag == 'map':
            return {dec(k): dec(v) for k, v in items}
        need(tag in ('t', 'l'), 'tag')
        return (list if tag == 'l' else tuple)(map(dec, items))
    z = dec(json.loads(data[8:8 + size]))
    need(pos[0] == len(data), 'trailing bytes')
    return z

def wf_expected(slots, outs):
    """readers39/native.py menu() order as (kind, outgoing object, incoming object)."""
    ids = [k for k in slots if k is not None]
    m = len(ids) - 1
    need(list(slots) == ids + [None] * (len(slots) - 1 - m) and (m == 31 or not outs), 'WF slots')
    return [('S0', None, None)] + [('D', ids[i], None) for i in range(1, m + 1)] + [
        ('R', ids[i], k) for i in range(1, m + 1) for k in outs]

def number(v):
    need(type(v) is not bool and math.isfinite(float(v)),'value')
    return float(v)

def unique(rows):
    out={}
    for k,v in rows:
        need(k not in out,'duplicate')
        out[k]=v
    return out

def lines(data):
    for line in io.BytesIO(data):
        if line.strip():yield json.loads(line,object_pairs_hook=unique)

def csv_rows(data):
    reader=csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline=''))
    need(len(set(reader.fieldnames))==len(reader.fieldnames),'header')
    return reader

def raw_gate(meta):
    passed=meta['gate']['pass']
    need(type(passed) is bool,'pass')
    return passed

def identities(data):
    return unique((r['scenario_id'],(r['slot_ids'],r['candidate_ids'],r['action_ids'])) for r in lines(data))

def objects(slots,outs):
    occupied=[x for x in slots if x is not None]
    need(occupied and list(slots[:len(occupied)])==occupied,'padding')
    need(all(type(x) in (str,int) and x!='' for x in occupied+list(outs)),'member')
    ids=tuple(map(oid,occupied))
    other=tuple(map(oid,outs))
    need(len(set(ids+other))==len(ids)+len(other),'alias')
    return ids,other

def cart(ids,other):
    return tuple((i,j) for i in ids[1:] for j in other)

def nd(meta,data):
    for r in lines(data):
        slots,outs=r['slots'],r['outside']
        ids,other=objects(slots,outs)
        a,v=r['actions'],r['action_ade']
        n,l=len(ids)-1,len(outs)
        need(len(ids)==len(slots) and len(a)==len(v)==len(r['top1'])==1+2*n+n*l,'nd-block')
        need(a[0][0]=='S0' and all(u[0]=='D' for u in a[1:1+n]) and
             all(u[0]=='O' for u in a[1+n+n*l:]),'nd-kind')
        R=a[1+n:1+n+n*l]
        need(all(u==['R',1+j//l,j%l] for j,u in enumerate(R)),'nd-R')
        w=r['F0-29']
        b,s,c,h=map(number,(w['C_eval'],w['S'],w['other_totals']['CG|F0'],w['N6']))
        inc=s-b,h-b
        for name,val in zip(('W1','W4','W2'),(*inc,inc[0]-inc[1])):
            need(abs(number(w[name])-val)<=1e-3,'nd-W')
        active=w['S_abstain'] is False
        need(type(w['S_abstain']) is bool and (w.get('S_action') in R if active else w.get('S_action') is None),'nd-act')
        yield (r['id'],int(r['fold']),ids,other,cart(ids,other),v[0],v[1+n:1+n+n*l],
               (b,s,c,h),inc,len(a)-1,active,int(r['index']))

def ab(meta,csv_arm,csv_window,store,ident):
    q=unique((x['window_id'],x) for x in csv_rows(csv_window))
    with np.load(io.BytesIO(store),allow_pickle=False) as z:
        ade=z['top1_ade'].astype(np.float64)
        need(ade.ndim==1 and ade.shape==z['top1_mode'].shape,'ab-mode')
        off=z['offsets']
        keys=json.loads(bytes(z['window_ids_json']).decode('utf8'))
    pos=unique((k,i) for i,k in enumerate(keys))
    need(set(pos)==set(q)==set(ident) and len(pos)==int(meta['n']),'ab-keys')
    need(off.dtype.kind in 'iu' and off.shape==(len(pos)+1,) and int(off[0])==0 and
         int(off[-1])==len(ade) and np.all(off[1:]>off[:-1]),'ab-offsets')
    for r in csv_rows(csv_arm):
        key=r['scenario_id']
        i=pos[key]
        scores=ade[off[i]:off[i+1]]
        slots,outs,acts=ident[key]
        need(len(scores)==len(acts) and acts[0][0]==0 and all(u[0] in (1,2) for u in acts[1:]),'ab-block')
        # The pinned identity file defines the ordering, including the S0 and deletion positions.
        rr=[j for j,u in enumerate(acts) if u[0]==2]
        eligible=int(r['replaceable'])
        need(eligible in (0,1) and bool(rr)==bool(eligible)==(int(q[key]['L_w'])>=1),'ab-flag')
        need(len(outs)==int(q[key]['L_w']),'ab-L')
        if rr:
            ids,other=objects(slots,outs)
        else:
            # Nothing is scored as R. Use only the signed occupied deletion slots
            # with the ego. A disagreement with another pool cannot reject table 2.
            occ=[u[1] for u in acts[1:] if u[0]==1]
            if (len(set(occ))!=len(occ) or not slots or
                not all(0<i<len(slots) and slots[i] is not None for i in occ)):
                ids,other=('unconfirmed-ab-roster',),()
            else:
                ids,other=objects([slots[0]]+[slots[i] for i in sorted(occ)],[])
        need(all(1<=acts[j][1]<len(ids) and 0<=acts[j][2]<len(other) for j in rr),'ab-index')
        pairs=tuple((ids[acts[j][1]],other[acts[j][2]]) for j in rr)
        need(len(pairs)==len(set(pairs)) and set(pairs)==set(cart(ids,other)),'ab-R')
        h0=number(scores[0])
        need(abs(h0-number(r['S0_ADE_mm']))<=1e-3,'ab-native')
        h=max(0.,h0-number(scores[rr].min())) if rr else 0.
        need(abs(h-number(q[key]['H_top1']))<=1e-3,'ab-H')
        b=number(r['C_eval_minus_S0_mm'])
        s,c,h=[number(r[x+'_F0_total_mm']) for x in ('S','CG','N6')]
        inc=tuple(number(r[x+'_F0_increment_mm']) for x in ('S','N6'))
        need(max(abs(z+b-y) for z,y in zip(inc,(s,h)))<=1e-3,'ab-W')
        selected=int(r['S_F0_action_row'])
        need(selected<0 or selected in rr,'ab-choice')
        yield key,int(r['fold']),ids,other,pairs,h0,scores[rr],(b,s,c,h),inc,len(acts)-1,selected>=0,None

def wf(z):
    meta,rows,arms,b7=z[3],z[9],z[10],z[11]
    n=len(b7)
    main=np.asarray(meta['duals'][0],dtype=np.float64)
    need(raw_gate(meta) and len(rows)==n and arms.shape==(n,18) and main.shape==(n,8),'wf-shape')
    for i,((slots,outs,J,_,__,___),x) in enumerate(zip(rows,b7)):
        ids,other=objects(slots,outs)
        actions=wf_expected(slots,outs)
        J=np.asarray(J,dtype=np.float64)
        need(J.shape==(len(actions),) and len(outs)==int(x[1]),'wf-block')
        native=number(J[0])
        need(abs(native-number(x[2]))<=1.e-9*max(1.,abs(number(x[2]))),'wf-native')
        pairs=tuple((oid(a),oid(b)) for k,a,b in actions if k=='R')
        need(pairs==cart(ids,other) and bool(pairs)==(int(x[1])>=1),'wf-R')
        err=J[len(ids):]
        h0=max(0.,native-number(err.min())) if pairs else 0.
        need(abs(h0-number(x[3]))<=1e-3,'wf-H')
        b,s,c,h=map(number,(main[i,0],arms[i,2],arms[i,1],arms[i,12]))
        yield x[0],fold_of(x[0]),ids,other,pairs,native,err,(b,s,c,h),(s,h),len(J)-1,s!=0.,None

class Bundle:
    def __init__(self):
        self.batches,self.pools,self.arms,self.aux,self.baselines,self.flags,self.legal=({} for _ in range(7))
        self.ids=None
    def add(self,m,seed,meta,stream):
        passed=raw_gate(meta)
        mapping={}
        aux={}
        pools=[]
        arms=[]
        baselines={}
        prev=None
        first=m not in self.pools
        need(seed==SEEDS[len(self.batches.get(m,()))],'seed-order')
        for key,f,ids,other,pairs,e0,err,values,inc,extra,active,ix in stream:
            need(type(key) is str and key and key not in mapping and f==fold_of(key),'key-fold')
            need(ix is None or prev is None or ix>prev,'nd-index')
            prev=ix
            eligible=bool(pairs)
            need(eligible==bool(other) and len(pairs)==len(err),'membership')
            pool=e.Pool(key,ids[0],ids[1:]+other,ids[1:],other,pairs,eligible)
            if first:
                pools.append(pool)
            else:
                source=self.pools[m][key]
                need(source==pool,'seed-menu')
                pairs=source.legal
            mapping[key]=t.Row(key,f,eligible,pairs,number(e0),tuple(map(number,err)))
            b,s,c,h=values
            aux[key]=(b,*inc,extra,active)
            baselines[key]=b
            arms.append(e.Arm(key,f,eligible,s,c,h))
        if self.ids is None:
            need(m=='NDPNet' and seed==SEEDS[0],'primary')
            self.ids=tuple(mapping)
        need(mapping.keys()==set(self.ids),'full-axis')
        if first:
            self.pools[m]={x.key:x for x in pools}
            self.flags[m]=tuple(self.pools[m][k].eligible for k in self.ids)
            self.legal[m]=tuple(self.pools[m][k].legal for k in self.ids)
        pin=meta['bootstrap']['sha'] if m=='NDPNet' else None
        self.batches.setdefault(m,[]).append(t.Seed(m,seed,passed,tuple(mapping[k] for k in self.ids),pin))
        self.arms.setdefault(m,[]).append(e.ArmSeed(m,seed,passed,'increment' if m=='Wayformer' else 'total',tuple(arms)))
        self.aux.setdefault(m,[]).append(aux)
        self.baselines.setdefault(m,[]).append(baselines)
    def finish(self):
        ids=self.ids
        need(all(len(self.batches[m])==3 for m in MODELS),'nine')
        gates={m:tuple(row.passed for row in self.batches[m]) for m in MODELS}
        common=tuple(k for k in ids if all(self.pools[m][k].eligible for m in MODELS))
        ref=t.Reference(ids,tuple(map(fold_of,ids)),gates,self.legal,self.flags,common)
        return (ref,{m:tuple(self.batches[m]) for m in MODELS},
                {m:tuple(self.pools[m].values()) for m in MODELS},
                {m:tuple(self.arms[m]) for m in MODELS})
