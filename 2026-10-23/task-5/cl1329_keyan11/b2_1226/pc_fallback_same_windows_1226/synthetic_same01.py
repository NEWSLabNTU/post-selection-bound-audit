from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_FALLBACK_SUPP01_SAME_WINDOWS_PC_20261226.md','3767e6076ac30b3adf5ae010002002db46af82200bc5a39e79e1591f3e844416','743f42f9bd998c6d4b9c883db09f97d77ac50e1ba99915185f2c8c4e0287efc2')

pins={k:(T/p[3:],h) for k,_,p,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}

import sys
import numpy as np
p41=pins['C41'][0]
p103=pins['C103'][0]
targets={D/'fallback.py':'f7d0deec5116e34857fcd389bd06590361eca25e35983921589d3a273efb1497',D/'columns.py':'c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976'}
def verify():
    for k in ['C41','C103','C44']:read(*pins[k])
    for p,h in targets.items():read(p,h)

import csv, io, json, struct, importlib.util
from copy import deepcopy
from pathlib import PurePosixPath
from unittest.mock import patch
from types import SimpleNamespace

verify()

def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

# Existing software is only used as an in-memory reference on this new fixture.
ref=module('prior_kernel',p41)
with patch.dict(sys.modules,{'fallback':ref}):
    old=module('prior_columns',p103)
sys.path.insert(0,str(D))
import fallback as F
import columns as C
runner=module('delivery_interface_only',pins['C44'][0])
ck('new modules',[Path(F.__file__).resolve(),Path(C.__file__).resolve()],list(targets))
ck('imports',(old.need is ref.need,C.need is F.need,runner.co is C,runner.cell is F.cell),(True,)*4)
key='same_windows_S_minus_C_F0'
ck('label',F.SAME,key)

# Rows A B C D. D has no replacements. The masks are deliberately not inferred from gains.
ids=('A','B','C','D')
folds=(3,0,2,4)
passed=(20261006,20261007,20261008)
b=(8,-8,16,4)
can=(1,1,1,0)
plain=((1,9,2,0),(8,3,2,0),(1,1,-3,0))
cg=((0,0,5,0),(0,0,0,0),(0,-2,0,0))
s=((7,0,-2,0),(4,0,5,0),(-2,3,0,0))
d=(-1,3,-4,0)
u=(2,0,1,0)
a=((0,0,1,0),(1,0,0,0),(0,1,0,0))
h=((1,0,1,0),(1,1,1,0),(1,1,0,0))
want=[[6,0,0,0],[0,-3,3,0],[-3,0,0,0]]
blocks=[[0,0,1,3],[1,1,3,3],[2,2,2,3],[0,1,2,3],[0,1,3,3]]
M=np.array(blocks*8+[blocks[-1]],dtype=np.int64)
M.flags.writeable=False
tag='fixture'
arms=('CG|F0','S|F0','Sdonor|F0','N6|F0')
models=('NDPNet','AutoBot','Wayformer','DenseTNT')

def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')

def buffers_csv(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode('ascii')

def fixture_wf(z):
    blobs=[]
    def tree(o):
        if isinstance(o,np.ndarray):
            blobs.append(o.tobytes())
            return ['a',o.dtype.str,o.shape]
        if isinstance(o,dict):return ['map',[[k,tree(v)] for k,v in o.items()]]
        if isinstance(o,(tuple,list)):return ['t' if type(o)==tuple else 'l',[tree(x) for x in o]]
        return o
    header=encode(tree(z))
    return struct.pack('>Q',len(header))+header+b''.join(blobs)

def inputs(model,i):
    perm=[0,1,2,3] if model=='NDPNet' and i==0 else [1,3,0,2]
    p={k:dict(proof=hashlib.sha256(('test'+k).encode()).hexdigest(),mode='absent',
              absence_confirmed=True,counts_reviewed=True,counts={}) for k in arms}
    head={'gate':{'pass':True},'bootstrap':{'sha':tag}}
    def record(k):p[k].update(mode='record',absence_confirmed=False)
    def flag(k,path):p[k].update(mode='flag',path=path,absence_confirmed=False)
    if model in ('NDPNet','DenseTNT'):
        record('S|F0')
        if model=='NDPNet':
            record('CG|F0')
            record('N6|F0')
        else:flag('CG|F0',['test_cg'])
        lines=[]
        for j,q in enumerate(perm):
            outer={'C|F0':plain[i][q]+b[q],'CG|F0':cg[i][q]+b[q],'Sdonor|F0':d[q]+b[q]}
            t=dict(C_eval=b[q],S=b[q]+s[i][q],N6=b[q]+u[q],other_totals=outer,
                   W1=s[i][q],W4=u[q],W2=s[i][q]-u[q],S_abstain=not h[i][q],
                   S_action=['R',1,0] if h[i][q] else None)
            if model=='NDPNet':t.update(CG_abstain=not a[i][q],N6_abstain=not u[q])
            else:t.update(test_cg=a[i][q])
            lines.append(encode({'id':ids[q],'index':j,'fold':folds[q],'outside':[1]*can[q],'F0-29':t}))
        return (encode(head),b'\n'.join(lines)),p
    if model=='AutoBot':
        record('S|F0')
        flag('CG|F0',['test_cg'])
        head.update(n=4,arms=dict(acted_counts={},per_fold={}))
        rr=[]
        for q in perm:
            r=dict(scenario_id=ids[q],fold=folds[q],replaceable=can[q],test_cg=a[i][q],
                   S_F0_action_row=9 if h[i][q] else -1,C_eval_minus_S0_mm=b[q],
                   C_F0_total_mm=plain[i][q]+b[q])
            for k,v in zip(('CG','S','Sdonor','N6'),(cg[i],s[i],d,u)):
                r[k+'_F0_total_mm']=v[q]+b[q]
                r[k+'_F0_increment_mm']=v[q]
            rr.append(r)
        mask=[dict(window_id=k,L_w=x) for k,x in zip(ids,can)]
        return (encode(head),buffers_csv(rr),buffers_csv(mask)),p
    flag('CG|F0',[6,'test_cg'])
    flag('S|F0',[6,'test_s'])
    main=np.zeros((4,8))
    main[:,0]=b
    head['duals']=[main[perm]]
    data=np.full((4,18),-105.)
    data[:,0],data[:,1],data[:,2],data[:,3],data[:,12]=plain[i],cg[i],s[i],d,u
    z=[None]*12
    z[3]=head
    z[6]={'test_cg':np.array(a[i])[perm],'test_s':np.array(h[i])[perm]}
    z[9]=[((),[0]*can[q]) for q in perm]
    z[10]=data[perm]
    z[11]=[(ids[q],can[q]) for q in perm]
    return (fixture_wf(tuple(z)),),p

def getrow(module,m,i,pack):
    return module.extract(m,passed[i],*pack,ids,folds,True,tag)

def snapshot(row):
    # Legacy values including exact binary64 operands, shapes, ordering and bit sources.
    def atom(x):
        if isinstance(x,np.ndarray):return x.dtype.str,x.shape,x.tobytes()
        if isinstance(x,(tuple,list)):return tuple(atom(y) for y in x)
        if isinstance(x,dict):return {k:atom(y) for k,y in x.items()}
        return x
    return atom({k:v for k,v in row.items() if k!='same'})

def vals(m,row):
    return F.same_windows(m,row,np.asarray(row['inc']),np.asarray(row['on']))

def omit(table):
    o=deepcopy(table)
    for kind in ('all','own'):o[kind].pop(key)
    return o

def compare_observation(k,x,y):
    # Reject exactly one mutated observable, independently of the tested implementation.
    if x!=y: raise F.Stop(k)

def refuse(label,fn,required):
    try:fn()
    except F.Stop as error:observed=error.args[0]
    else:observed='accepted'
    ck(label,observed,required)

tables={}
fixtures={}
for model in models:
    packs=[inputs(model,i) for i in range(3)]
    before=[getrow(old,model,i,x) for i,x in enumerate(packs)]
    rows=[getrow(C,model,i,x) for i,x in enumerate(packs)]
    fixtures[model]=rows
    ck('original columns '+model,[snapshot(t) for t in rows]==[snapshot(t) for t in before],True)
    ck('C selection '+model,[r['same']['plain'].tolist() for r in rows]==[list(v) for v in plain],True)
    got=[vals(model,r).tolist() for r in rows]
    ck('hand values '+model,got==want,True)
    if model=='AutoBot':ck('explicit fixture one copy',got,want)
    g=None if model=='DenseTNT' else dict(model=model,key='all/N6/comb_minus_corr',
                                          raw=[.25,0.,.5],shown='0.250 [0.000, 0.500]')
    original=ref.cell(model,before,passed,ids,folds,M,g)
    calls=[]
    reduce=F.draw_means
    def trace(m,x):
        calls.append((m is M,x.shape[1]))
        y=reduce(m,x)
        if x.shape[1]==2 and model=='AutoBot':
            ck('five draws all',y[:5,0].tolist(),[.25,-.5,.75,.25,0.])
            ck('five draws own',y[:5,1].tolist(),[1/3,-1.,1.,1/3,0.])
            direct_draws=y.copy()
            wrong=direct_draws.copy()
            wrong[1,1]=(-1-1)/sum(can)
            refuse('fixed own draw denominator',lambda:compare_observation('draw-mean',wrong.tolist(),
                   direct_draws.tolist()),'draw-mean')
        return y
    with patch.object(F,'draw_means',trace):
        tables[model]=table=F.cell(model,rows,passed,ids,folds,M,g)
    ck('old bytes '+model,encode(omit(table))==encode(original),True)
    ck('one matrix and original width '+model,calls==[(True,8 if g is None else 16),(True,2)],True)
    if model=='AutoBot':measured=list(calls)
    ck('all '+model,table['all'][key]==dict(n=4,point=.25,A95=[-.5,.75]),True)
    ck('own '+model,table['own'][key]==dict(n=3,point=1/3,A95=[-1.,1.]),True)
    def bad_column():
        v=deepcopy(rows[0])
        v['same']['plain'][0]=v['inc'][0,0]
        vals(model,v)
    refuse('CG slot for C '+model,bad_column,'same-arm')

test=fixtures['AutoBot']
for i,j,k in [(0,0,0),(1,1,1)]:
    # A zero increment cannot make the corrupted gate self-evident.
    row=deepcopy(test[i])
    row['on'][k,j]=not row['on'][k,j]
    refuse('gate '+str(k),lambda:vals('AutoBot',row),'same-gate')
v=test[0]
for j,wrong in [(0,-6),(1,-9),(2,-4)]:
    altered=np.array(want[0],float)
    altered[j]=wrong
    refuse('altered output '+str(j),lambda:F.verify_same('AutoBot',v['same'],v['on'],v['inc'][1],
                                                       v['same']['plain'],altered),'same-value')
# Non-representable total B + C on the increment-only route. C must not disappear.
tiny=deepcopy(fixtures['Wayformer'][1])
tiny['same']['base'][1]=2.0**60
ck('WF one-rounding hazard',vals('Wayformer',tiny)[1].item(),-3.)
rounding=deepcopy(test[0])
raw=rounding['same']
raw['base'][0]=10.
raw['s_raw'][0]=.3
raw['c_raw'][0]=.1
raw['plain'][0]=.1-10.
rounding['inc'][1,0]=.3-10.
rcase=vals('AutoBot',rounding)[0].item()
ck('binary64 operation order',rcase,(.3-10.)-(.1-10.))
ck('one rounded total difference is not the oracle',rcase==.3-.1,False)
pp,policy=inputs('Wayformer',1)
p2=deepcopy(policy)
p2['S|F0']=dict(mode='absent',absence_confirmed=True,counts_reviewed=True,counts={},
                proof=hashlib.sha256(b'fixture absent S').hexdigest())
q=getrow(C,'Wayformer',1,(pp,p2))
ck('proxy disclosed',q['source']['S|F0']['method'],'increment_nonzero')
ck('proxy excludes true opening of zero',vals('Wayformer',q).tolist(),[0,0,3,0])
z=np.mean(np.stack([vals('AutoBot',row) for row in test]),axis=0)
ck('paired sequence',z.tolist(),[1.,-1.,1.,0.])
def validate_points(obj):
    for k,mask in [('all',[True]*4),('own',list(map(bool,can)))]:
        den=sum(mask)
        val=sum(x for x,yes in zip(z,mask) if yes)/den
        compare_observation('support',obj[k][key]['n'],den)
        compare_observation('point',obj[k][key]['point'],val)
validate_points(tables['AutoBot'])
ck('hit count denominator would be different',sum(np.sum(~row['on'][0] & row['on'][1]) for row in test),4)
hits=np.sum([(np.logical_not(x['on'][0]) & x['on'][1]) for x in test])
for tag2,k,wrong_value in [('hit divisor','all',float(z.sum()*3/hits)),
                           ('wrong own divisor','own',float(z.sum()/len(can)))]:
    obj=deepcopy(tables['AutoBot'])
    obj[k][key]['point']=wrong_value
    refuse(tag2,lambda:validate_points(obj),'point')
changed=measured.copy()
changed[0]=(True,measured[0][1]+1)
refuse('wrong legacy width',lambda:compare_observation('width',changed,measured),'width')

# In-memory MTR shape exercise only. Four artificial windows, not the study draw table.
def mtr_inputs():
    records,receipts={},{}
    for i,seed in enumerate(passed):
        receipts[seed]=str(seed)+'_test'
        common=dict(source=receipts[seed],index='fixture',gate={'pass':True})
        t={'baseline':np.array(b)}
        vv={'replaceable':np.array(can)}
        counts={}
        for k,x,y in zip(arms+('C|F0',),(cg[i],s[i],d,u,plain[i]),(a[i],h[i],can,(1,0,1,0),can)):
            t[k]=np.add(b,x)
            vv[k]=np.array(y,dtype=bool)
            counts[k]=dict(acted=sum(y),abstained=sum(can)-sum(y),not_replaceable=1)
        t['S_choice']=np.where(vv['S|F0'],0,-1)
        t['Sdonor_choice']=np.where(vv['Sdonor|F0'],1,-1)
        records[seed]=((dict(common,unit='mm'),t),(dict(common,counts=counts,order_sha256='fixture-order'),vv))
    rng=np.random.Generator(np.random.PCG64(20261115))
    # The old wrapper mandates this shape and sequence even in memory.
    mock_draws=rng.integers(0,4,(20000,4)).astype(np.int16)
    return dict(records=records,passers=passed,ids=ids,folds=folds,order_sha256='fixture-order',
                index='fixture',receipts=receipts,draws=mock_draws)

args=mtr_inputs()
previous=ref.mtr_fallback(**args)
joint=F.mtr_fallback(**args)
ck('MTR roster',joint['scope'],'joint')
ck('MTR unchanged',encode(omit(joint['table']))==encode(previous['table']),True)
ck('MTR all',joint['table']['all'][key]['point'],.25)
ck('MTR own',joint['table']['own'][key]['point'],1/3)
direct=np.array([sum(z[int(i)] for i in row)/4 for row in args['draws']])
ck('MTR all paired band',joint['table']['all'][key]['A95'],np.quantile(direct,[.025,.975]).tolist())
ck('MTR synthetic empty own draw',bool((args['draws']==3).all(axis=1).any()),True)
ck('MTR empty resample keeps point only',joint['table']['own'][key]['A95'],None)
refuse('MTR roster mutation',lambda:F.mtr_fallback(**dict(args,passers=passed[:2])),'mtr-binding')
missing=deepcopy(args)
missing['records'][passed[1]][0][1].pop('C|F0')
refuse('MTR missing C',lambda:F.mtr_fallback(**missing),'same-column')

# The shared delivery function routes only in memory. No output directory or file.
class Sink:
    def __init__(self,path='mock'):self.path=PurePosixPath(path)
    def __truediv__(self,name):return Sink(self.path/name)
    def mkdir(self,mode):ck('private mkdir simulation',mode,0o700)

out={}
def remember(path,obj):out[str(path.path)]=obj
with patch.object(runner,'write_once',remember),patch.object(runner,'os',SimpleNamespace(name='simulation')):
    runner.deliver(Sink(),lambda m:tables[m])
def separate(obj):
    if (list(obj)!=['mock/restricted/fallback.json','mock/three.json','mock/complete.json']
        or obj['mock/restricted/fallback.json'] is not tables['DenseTNT']
        or tuple(obj['mock/three.json'])!=tuple(tables[m] for m in models[:3])
        or obj['mock/complete.json']!={'complete':True}):
        raise F.Stop('route')
separate(out)
ck('delivery schema',all(key in t['all'] and key in t['own'] for t in tables.values()),True)
wrong=dict(out)
wrong['mock/three.json']=out['mock/three.json']+[tables['DenseTNT']]
refuse('restricted table in ordinary lane',lambda:separate(wrong),'route')
verify()
print('END synthetic increment only')
