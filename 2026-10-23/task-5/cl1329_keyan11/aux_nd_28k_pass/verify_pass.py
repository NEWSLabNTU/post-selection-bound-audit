from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys
import numpy as np
from dataclasses import replace
targets=[["cl1329_keyan11/aux_28i/aux_i.py","b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"],["cl1329_keyan11/aux_28i_key/aux_i_key.py","125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"],["cl1329_keyan11/aux_nd_28j/cells_j.py","8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"],["cl1329_keyan11/aux_nd_28j/reuse_j.py","1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"],["cl1329_keyan11/aux_nd_28k/cell_k.py","3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"],["cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py","fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"]]
for p,h in targets: read(T/p,h)
sys.path[:0]=list(dict.fromkeys(str((T/p).parent) for p,h in targets))
import aux_i,aux_i_key,cells_j,reuse_j,cell_k,one_pass_k as O
for mod,(p,h) in zip((aux_i,aux_i_key,cells_j,reuse_j,cell_k,O),targets):
    ck('module '+mod.__name__,Path(mod.__file__).resolve(),T/p)

AB,ND,WF = 'AutoBot','NDPNet','Wayformer'
keys = ('A','B','C','D')
seeds = ('20261006','20261007','20261008')
passed = (True,False,True)
def basis(model):
    a=aux_i_key.Axis(model,keys,seeds,passed,(('u',1),('v',2)),((3,1,2,1),(1,1,0,0)))
    return O.Bound('toy-unit-rev',a)

class Once:
    def __init__(self,it):
        self.it=it
        self.calls=self.rows=0
    def __len__(self):
        return len(self.it)
    def __iter__(self):
        self.calls+=1
        if self.calls!=1: raise AssertionError('second traversal')
        for item in self.it:
            self.rows+=1
            yield item

# Independent expectations, not derived from the program's field selector.
base=frozenset('scenario_id fold C_eval_minus_S0_mm S_F0_increment_mm S_F0_total_mm N6_F0_increment_mm N6_F0_total_mm'.split())
cg={'CG_F0_total_mm','replaceable'}
flag={'S_F0_action_row'}
counts={'nR'}
all_ab=base|cg|flag|counts
all_nd=frozenset('id fold F0-29.C_eval F0-29.S F0-29.N6 F0-29.W1 F0-29.W4 F0-29.W2 F0-29.other_totals.CG|F0 F0-29.S_abstain F0-29.N6_abstain nR outside_length'.split())
all_wf=frozenset('b7.key b7.L arms[2] arms[12] arms[1] baseline nR'.split())

def packet(model,j,fields,badkey):
    rows=[]
    n={}
    for i,k in enumerate(keys):
        b=11+i
        x=(0,4,8,0)[i]+(2,80,-2)[j]*(i==1)
        y=(0,0,2,6)[i]
        z=(0,3,1,2)[i]
        f=int.from_bytes(hashlib.sha256(('womd-fold-v1|'+k).encode()).digest(),'big')%5
        nr=(0,1,3,8)[i]
        if 'nR' in fields:n[k]=(nr,i) if model==ND else nr
        if model==AB:
            row=dict(scenario_id='?' if badkey and j==2 and i==1 else k,
                fold=f,C_eval_minus_S0_mm=b,S_F0_increment_mm=x,S_F0_total_mm=x+b,
                N6_F0_increment_mm=y,N6_F0_total_mm=y+b)
            if 'CG_F0_total_mm' in fields:row.update(CG_F0_total_mm=b+z,replaceable=int(i>0))
            if 'S_F0_action_row' in fields:row['S_F0_action_row']=2 if x else -1
        elif model==ND:
            row={'id':k,'fold':f,'F0-29':dict(C_eval=b,S=b+x,N6=b+y,W1=x,W4=y,W2=x-y,
                other_totals={'CG|F0':b+z},S_abstain=not x,N6_abstain=not y)}
        else:
            ar=np.full(18,np.nan)
            ar[2],ar[12],ar[1]=x,y,z
            row=((k,i),ar,b)
        rows.append(row)
    if model!=ND or j:rows.reverse()
    if model==WF:
        data,v,b=zip(*rows)
        stream=Once(data)
        payload=(stream,np.stack(v),b)
    else:
        payload=stream=Once(rows)
    return (seeds[j],passed[j],payload,n or None),stream

def test(label,model,wanted,choice,held,expect,live,missing,mutation,reason):
    for change in (None,mutation):
        mode='positive' if change is None else 'negative'
        scope=O.Scope(basis(model),frozenset(wanted),held)
        upstream=basis(model)
        h=basis(model)
        called=[]
        streams=[]
        def take(fields):
            called.append(fields)
            if len(called)!=1:raise AssertionError('reopen')
            ck(label+' '+mode+' fields',sorted(fields),sorted(expect))
            packets,parts=zip(*(packet(model,j,fields,change=='key') for j in range(3)))
            outer=Once(packets)
            streams.extend((outer,*parts))
            return outer
        if change=='position':upstream=replace(upstream,axis=replace(upstream.axis,draws=((3,1,2,0),(1,1,0,0))))
        if change=='batch':h=replace(h,batch='different')
        if change=='purpose':scope=replace(scope,items=scope.items-{'A25'})
        if change=='draw':upstream=replace(upstream,axis=replace(upstream.axis,draw_ids=(('u',1),('v',3))))
        if change=='field':scope=replace(scope,fields=scope.fields-{'nR'})
        if change=='order':upstream=replace(upstream,axis=replace(upstream.axis,keys=keys[::-1]))
        if change=='pass':upstream=replace(upstream,axis=replace(upstream.axis,passed=(True,True,True)))
        support=None
        if choice=='old':
            support=O.SameSet(h,'toy-equality')
        if choice=='mask':
            support=O.Masks(h,(False,False,True,True),(False,True,False,False))
        src=O.Source(upstream,held,take)
        try:out=O.reduce_once(scope,src,wanted,support=support)
        except ValueError as ex:
            if not change:raise
            got=str(ex)
        else:got='accepted'
        if change:
            ck('REJECT '+label,got,reason)
            ck('open '+label,len(called),int(change=='key'))
            ck('no replay '+label,all(v.calls<=1 for v in streams),True)
            continue
        ck('open '+label,len(called),1)
        ck('stream '+label,[(v.calls,v.rows) for v in streams],[(1,3),(1,4),(1,4),(1,4)])
        ck('results '+label,sorted(out),sorted(wanted))
        ck('missing '+label,{k:v['missing'] for k,v in out.items() if 'missing' in v},missing)
        if 'A25' in live:
            x=out['A25']
            sources={AB:('record','proxy'),ND:('record','record'),WF:('proxy','proxy')}
            ck('direct '+label,(x['sources'],x['S-k']), (sources[model],dict(point=1.,A95=(2.,2.),invalid_draws=0)))
        if 'A26' in live:
            x=out['A26']
            ck('split '+label,(x['common']['n'],x['other']['n'],x['common_minus_other']['S-CG']),
               (2,1,dict(point=1.5,A95=None,invalid_draws=1)))
        if 'A27' in live:
            x=out['A27']
            ck('layer '+label,x['large_minus_small']['W2'],dict(point=-10.,A95=None,invalid_draws=1))
            if model==AB and 'S_F0_action_row' not in expect:
                ck('no rate',x['layers'][0]['rates']['S'],dict(source='missing',rate=None))
        ck('PASS '+label,sorted(k for k in out if 'missing' not in out[k]),sorted(live))

a,b,c='A25','A26','A27'
all3=(a,b,c)
test('ab-once',AB,all3,'old',all_ab,all_ab,all3,{},'position','axis-draws')
test('ab-masks',AB,all3,'mask',all_ab-counts,all_ab-counts,(a,b),{c:('nR',)},'batch','batch')
test('ab-no-row',AB,all3,'mask',all_ab-flag,all_ab-flag,(b,c),{a:('S_F0_action_row',)},'key','bijection')
test('ab-direct',AB,(a,),None,all_ab,base|flag,(a,),{},'purpose','purpose')
test('ab-split',AB,(b,),'mask',all_ab,base|cg,(b,),{},'draw','axis-draw_ids')
test('ab-no-support',AB,(b,c),None,all_ab,all_ab,(c,),{b:'original-H-or-bound-same-set'},'field','field-scope')
test('nd-once',ND,(a,c),None,all_nd,all_nd,(a,c),{},'order','axis-keys')
test('wf-once',WF,(a,c),None,all_wf,all_wf,(a,c),{},'pass','axis-passed')
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
