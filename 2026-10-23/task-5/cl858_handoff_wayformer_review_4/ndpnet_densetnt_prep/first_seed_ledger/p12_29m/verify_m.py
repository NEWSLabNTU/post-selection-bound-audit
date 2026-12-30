"""New hand-built blocks only. No owner data, scoring or fitting."""
from pathlib import Path
from hashlib import sha256
from dataclasses import replace
import sys,json

D=Path(__file__).resolve().parent
T=D.parents[3]
P=T/'cl1329_keyan11/primary_29a'
W=P/'p12_29h/link_h/29i'
R=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'

def ck(name,value,want):
    print(name,'observed=',value,'expected=',want,flush=True)
    if value!=want: raise AssertionError(name)

def digest(b):
    return sha256(b).hexdigest()

deps=[
 (R/'primitives.py','dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'),
 (R/'r9_input.py','421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb'),
 (W/'worlds_i.py','86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a'),
 (W.parent/'common_link.py','78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae'),
 (P/'p12_29h/r4/entry_h.py','d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c')]
for path,h in deps:
    ck(path.name,digest(path.read_bytes()),h)
sys.path[:0]=list(map(str,(D,W,R)))
import ndp_m as m
import numpy as np
ck('local import',Path(m.__file__).resolve(),D/'ndp_m.py')
for path,h in deps:
    ck('import '+path.stem,Path(sys.modules[path.stem].__file__).resolve(),path)
for f,h in m.w.link.entry.SOURCES:
    ck(f,digest((T/f).read_bytes()),h)

def physical_hash(a,seed,cp,start):
    # Independent physical recipe. The two test windows have L=1 or L=0.
    ids=list(a.slots)
    seq=[('S0',ids,None,None)]
    for kind in ['D','R','O']:
        for i in range(1,len(ids)):
            remaining=ids[:i]+ids[i+1:]
            if kind=='R':
                seq.append(('R:'+str(i)+':0',remaining+[77],ids[i],77))
            if kind=='D': seq.append(('D:'+str(i),remaining,ids[i],None))
            if kind=='O': seq.append(('O:'+str(i),remaining+[ids[i]],ids[i],ids[i]))
    out=sha256()
    for j,(label,used,old,new) in enumerate(seq):
        x=[start+j,'ndpnet',seed,cp,a.key,ids[0],20,label,used,old,new]
        out.update((json.dumps(x,separators=(',',':'))+'\n').encode())
    return out.hexdigest()

def sample(change):
    def fold(k): return int(digest(('womd-fold-v1|'+k).encode()),16)%5
    keys=('toy-z','toy-a')
    anchors=(m.Anchor(keys[0],3,fold(keys[0]),'west',tuple(range(32)),(77,),(10,20,0)),
             m.Anchor(keys[1],9,fold(keys[1]),'east',(91,),(),(10,20,0)))
    hist=[dict(id=a.key,fold=a.fold,slot_ids=a.slots,cand_ids=a.outside,
               N=n,L=len(a.outside),eligible_context=bool(n),speed=5,
               context=np.arange(18,dtype=np.float64)) for n,a in zip((32,0),anchors)]
    seeds=[]
    packets=[]
    for j,seed in enumerate((20261006,20261007,20261008)):
        cp='fixture-cp-'+str(j)
        orig='fixture-issued-'+str(j)
        rows=[]
        spans=[]
        for i,a in enumerate(anchors):
            start,n=((0,94),(94,1))[i]
            block=np.zeros(n,dtype=m.r9.ROW)
            block['ordinal']=np.arange(start,start+n)
            block['top']=1
            block['scores'][:,1:3]=0.75
            block['xy'][...,0]=12.+j+np.arange(n)[:,None,None]
            block['xy'][...,1]=23.
            if not i:
                block['xy'][32,2,:,0]=900.  # tied, never the chosen replacement
            if i==0 and j==2:
                if change=='tie': block['top'][32]=2
                if change=='ordinal': block['ordinal'][34]=33
                if change=='xy': block['xy'][32,1,0,0]=np.nan
            raw=block.tobytes()
            physical=physical_hash(a,seed,cp,start)
            if j==1 and i==0 and change=='physical':physical='bad'
            spans.append((a.key,start,n,physical,digest(raw)))
            if j==1 and i==0 and change=='bytes':raw=raw[:-1]+b'x'
            rows.append((a.key,raw))
        seeds.append(m.Seed(seed,cp,orig,tuple(spans)))
        if j==2 and change=='key':rows[0]=('toy-other',rows[0][1])
        packets.append(m.Packet('fixture',seed,cp,orig,iter(rows)))
    if change=='seed': packets[0]=replace(packets[0],seed=20261007)
    if change=='batch': packets[1]=replace(packets[1],batch='different')
    if change=='original': packets[2]=replace(packets[2],original='different')
    if change=='index': anchors=(anchors[0],replace(anchors[1],index=2))
    if change=='history': hist[0]['slot_ids']=tuple(reversed(range(32)))
    if change=='fold': hist[0]['fold']=(hist[0]['fold']+1)%5
    if change=='context':hist[0]['context']=np.zeros(19)
    if change=='extra':hist[0]['unlisted']=None
    scope=m.Scope('fixture','F0-29',anchors,tuple(seeds))
    p=m.project(scope,hist,packets)
    v=m.w.link.View('NDPNet','F0-29',m.COLUMNS,keys,('west','east'))
    if change=='pin':v=replace(v,pins=('east','west'))
    if change=='view':v=replace(v,name='F0')
    if change=='columns':v=replace(v,columns=v.columns[::-1])
    return m.basis(p,v)

s=sample('')
first,empty=s.cell.records[0]
ck('shape and live',(len(s.cell.records),len(s.cell.keys),s.cell.live),(3,2,(0,)))
ck('R physical positions',first.positions==tuple(range(32,63)),True)
ck('R roster',first.actions==tuple((i,77) for i in range(1,32)),True)
ck('empty', (empty.positions,empty.delta.shape),((),(0,30,2)))
ck('native mm',tuple(g[0].native[0,0] for g in s.cell.records),(12000,13000,14000))
ck('R mm',tuple(first.delta[[0,-1],0,0]),(32000,62000))
ck('geometry all columns',np.array_equal(first.x,np.r_[np.arange(18),.32,.01,5,2,3,2,3,2,3,0,0]),True)
ck('first seed metres',tuple(s.s0[0,0]),(12,23))
ck('nearest',tuple(s.place),(0,-1))
ck('signal B',tuple(s.B[:,0,0]),(32,0))
ck('signal A',bool(np.all(s.A[0,:,0]==0) and np.all(s.A[0,:,1]<0) and not s.A[1].any()),True)
for code in ('AB','none','A','B'):
    groups=m.triplets(s,code)
    ck(code+' shared',all(g[k][1][2] is groups[0][k][1][2] and
        not g[k][1][2].flags.writeable and g[k][0].key==g[k][1][0] and
        g[k][1][1]==('west','east')[k] for k in range(2) for g in groups),True)
    expected=(s.s0+s.e).copy()
    if 'A' in code: expected+=s.A
    if 'B' in code: expected[0,:,0]+=32
    ck(code+' target',all(np.array_equal(g[1][2],t) for g,t in
        zip(groups[0],expected.astype('f4').astype('f8')*1000)),True)
for case,want in [('batch','seed-binding'),('seed','seed-binding'),('original','seed-binding'),
                  ('key','key-order'),('index','index-order'),('fold','fold'),('history','history-order'),
                  ('physical','physical-order'),('bytes','stream-binding'),('ordinal','A3 ordinal'),
                  ('xy','A4 finite'),('tie','A4 first max'),('context','context'),('extra','columns'),
                  ('view','view-binding'),('columns','view-binding'),('pin','view-binding')]:
    got='accepted'
    try: sample(case)
    except ValueError as err: got=str(err)
    ck(case,got,want)
print('RESULT: PASS')
