"""Frozen checks for new panels only. Independent hand references, no field input."""
from pathlib import Path
import sys,json
from copy import deepcopy
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import table2 as t
import extensions as e
from more_hand import build,MODELS

def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise AssertionError(k)

def close(k,a,b):
    print(k,'observed',a,'expected',b)
    if np.shape(a)!=np.shape(b) or not np.allclose(a,b,rtol=0,atol=1.e-9):raise AssertionError(k)

def rejects(k,why,fn):
    try:fn()
    except t.Stop as exc:
        check(k,str(exc),why)
        return
    check(k,'accepted',why)

def wrong(k,path,change):
    p=deepcopy(d)
    parent=p
    for i in path[:-1]:parent=parent[i]
    parent[path[-1]]=change
    rejects(k,'aggregate-only',lambda:t.exact_payload(d,t.exact_payload(p)))

def put(seq,i,entry):
    return seq[:i]+(entry,)+seq[i+1:]

ref,b,M,pin,pools,anchors,proof,arms=build()
d=json.loads(e._more(ref,b,M,pin,pools,anchors,proof,arms,True))
check('tables',sorted(d),['table1','table2_children','table3_4'])
children=d['table2_children']
check('children',sorted(children),['32-44','45-64','65+'])
for name,size,gain in [('32-44',2,1),('45-64',2,2),('65+',4,3)]:
    c=children[name]
    check(name+' support',c['n'],size)
    for m in MODELS:
        z=c['models'][m]
        vals=[z[item][unit][field] for item in ('E','H','rm1','rm3','rm7','rm15')
                 for unit in ('mm','fraction_E') for field in ('point','A95')]
        for i,w in enumerate([10,1]+[gain,gain/10]*5):
            close(name+' '+m+' metric '+str(i),[vals[2*i]]+vals[2*i+1],[w]*3)
    check(name+' directed count',len(c['pairs']),6)
    for pair,row in c['pairs'].items():
        a,h=pair.split('-')
        # For n>=32 the fixture has 14*(n-14) versus 31*(n-31), crossing at n=45.
        # Derive left-short/equal/long directly at each hand count.
        lc={'32-44':[32,44],'45-64':[45,64],'65+':[65,66,67,68]}[name]
        diff=[(0 if a!='AutoBot' and h!='AutoBot' else (1 if a=='AutoBot' else -1)*(45-i)) for i in lc]
        expected=[sum(v<0 for v in diff),diff.count(0),sum(v>0 for v in diff)]
        check(name+' '+pair+' length',row['left_short_equal_long'],expected)
        eq=row['equal_budget']
        close(name+' '+pair+' gains',[eq[side]['mm']['point'] for side in ('left','right','delta')],[gain,gain,0])
wrong('alter single fine count',('table2_children','32-44','n'),4)
print('More property 1 PASS')

def ctx(p=pools,v=anchors,l=proof):return e.context(ref.ids,ref.folds,p,v,l)
def rep_pool(i,x,m='AutoBot'):return dict(pools,**{m:put(pools[m],i,x)})
T=d['table1']
all_rows=[[1,0,0,1],[0,2,0,0],[6,0,2,0],[1,0,1,0],[2,0,0,0],[3,0,1,0]]
zero=[0,0,0,0]
for m in MODELS+('common',):
    table=T['common'] if m=='common' else T['models'][m]
    expected=[]
    for j,row in enumerate(all_rows):
        yes=j>=2 or (m=='AutoBot' and j==1)
        expected.append([row,row if yes else zero,zero if yes else row,zero])
    check(m+' all eligible no unknown by speed',table,expected)
ten_name='common_eligible_by_ndp_outer_layer_0_to_9'
check('outer counts',T[ten_name],[[a]+[0]*8+[b] for a,b in [(0,0),(0,0),(6,2),(1,1),(2,0),(3,1)]])
x0=pools['AutoBot'][1]
unknown=rep_pool(1,replace(x0,legal=None,eligible=None))
u=json.loads(e.table1(ref.ids,ref.folds,unknown,anchors,proof))
check('missing menu not false',u['common'][5],[[3,0,1,0],[2,0,1,0],zero,[1,0,0,0]])
check('not in known ten',u[ten_name][5][0],2)
rejects('lose occupied object','partition',lambda:ctx(p=rep_pool(1,replace(x0,slots=x0.slots[1:]))))
rejects('ineligible with menu','physical-menu',lambda:ctx(p=rep_pool(1,replace(x0,eligible=False))))
rejects('duplicate pre','pre',lambda:ctx(p=rep_pool(1,replace(x0,pre=x0.pre+(x0.pre[0],)))))
rejects('other pool same size','pool-identity',lambda:ctx(p=rep_pool(1,replace(x0,ego='a_different_ego'))))
rejects('foreign speeds','outer',lambda:ctx(l=put(proof,0,replace(proof[0],source='Wayformer'))))
rejects('excluded wrong fold','outer',lambda:ctx(l=put(proof,0,replace(proof[0],excluded=1))))
rejects('invalid layer','layer',lambda:ctx(l=put(proof,0,replace(proof[0],value=10))))
print('More property 2 PASS')

cc='S-CG(F0)'
nn='S-N6'
q=d['table3_4']
for tag,count in [('ten',[6]+[0]*8+[2]),('physical',[6,0,2])]:
    t34=q[tag]
    check(tag+' all child weights',t34['weight_counts'],count)
    for m,point,lo,hi in zip(MODELS,[2.75,2.75,3.5],[1.325,1.325,3.5],[4.175,4.175,3.5]):
        for a,v in [(cc,[point,lo,hi]),(nn,[0,0,0])]:
            out=t34['by_model'][m][a]
            close(tag+' '+m+' '+a,[out['point']]+out['A95'],v)
            check('complete draws',out['invalid_draws'],0)
bad=dict(arms)
bad['Wayformer']=put(bad['Wayformer'],1,replace(bad['Wayformer'][1],basis='total'))
rejects('WF increments','basis',lambda:e.arm_means(ref,bad))
bad=dict(arms)
bad['AutoBot']=put(bad['AutoBot'],1,replace(bad['AutoBot'][1],passed=True))
rejects('wrong arm gate','gate',lambda:e.arm_means(ref,bad))
n,phys,dec,_,_=ctx()
mask=t.axis(ref)
x=e.arm_means(ref,arms)
gapped=ctx(l=put(proof,5,replace(proof[5],value=0)))[2]
gap=e.evaluate(mask,n,gapped,10,M,x)
check('missing low cell',gap,dict(missing='positive-weight-strata',index_low_high=[[9,0,1]],weight_counts=[7]+[0]*8+[1]))
ms=ctx(v=dict(anchors,**{ref.ids[4]:None}))[1]
check('no imputation',e.evaluate(mask,n,ms,3,M,x),dict(missing='missing-speed',windows=1))
check('absent proof',e.evaluate(mask,n,ctx(l=None)[2],10,M,x),dict(missing='no-certified-layers'))
wrong('omit middle in target',('table3_4','ten','weight_counts',0),4)
print('More property 3 PASS')

for tag in ('ten','physical'):
    for arm,point in [(cc,3.),(nn,0.)]:
        stat=q[tag]['equal'][arm]
        close('equal paired '+tag+' '+arm,[stat['point']]+stat['A95'],[point]*3)
        check('complete equal',stat['invalid_draws'],0)
check('independent descriptions',q['descriptive_only'],{cc:True,nn:False})
flip=deepcopy(q['physical'])
flip['equal'][cc]['point']=-3.
check('physical sign reversal',e.interpretation(q['ten'],flip),{cc:False,nn:False})
check('missing ten support',e.interpretation(gap,q['physical']),{cc:None,nn:None})
lost=M.copy()
lost[0,4]=5
broken=e.evaluate(mask,n,dec,10,lost,x)
check('one draw loses low support',broken['equal'][cc],dict(point=3.,invalid_draws=1,A95=None))
check('no claim if missing band',e.interpretation(broken,q['physical']),{cc:None,nn:None})
wrong('mean of separate lower limits',('table3_4','ten','equal',cc,'A95',0),2.05)
wrong('zero accepted',('table3_4','descriptive_only',nn),True)
print('More property 4 PASS')
print('RESULT: PASS')
