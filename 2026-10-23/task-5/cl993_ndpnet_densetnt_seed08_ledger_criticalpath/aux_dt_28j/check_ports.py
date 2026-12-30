from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root)]+[str(root.parent/f) for f in ('aux_ad2_pc28','aux_w10_index28','aux_W10_28h')]
import route10 as r
import ports_j as port
from copy import deepcopy
x=r.ix
a=r.ad
s=a.SEEDS[0]
source=('toy:B',)
access='toy:T3'
slots=tuple('o'+str(i) for i in range(31))
ext=('n',)
keys=(('S0',),)+tuple(('D',k) for k in slots)+tuple(('R',k,'n') for k in slots)
w=x.Window('scene',True,1,slots,ext,keys,None)
windows=(w._replace(final=False,name='skipped'),w)
def actions(j):
    return ([(0,-1,'','',-1,j,0)]+[(1,i+1,old,'',-1,j,0) for i,old in enumerate(slots)]+
            [(2,i+1,old,'n',0,j-int(i==2),int(i==2)) for i,old in enumerate(slots)])
ledger={'label':s,'windows':{'scene':dict(n_occ=31,L_w=1,J_S0_mm=7,H_w_mm=1,best_swap=34)},
        'actions':{'scene':actions(7)}}
def check(name,actual,expected):
    print(name,'observed='+repr(actual),'expected='+repr(expected),flush=True)
    if actual!=expected:raise AssertionError(name)
def bad(name,f,reason):
    try:f()
    except ValueError as e:check(name,str(e),reason)
    else:raise AssertionError(name)
original=object()
def base(t):
    return port.from_main(a.MODEL,s,source,windows,(),t,original)
b=base(ledger)
check('original order',(b.windows[0].pos,b.windows[0].winner,b.draws is original),(1,('R','o2','n'),True))
tmp=deepcopy(ledger)
tmp['windows']['scene']['best_swap']=-1
bad('false abstention',lambda:base(tmp),'false_abstention')
tmp=deepcopy(ledger)
tmp['actions']['scene'][34]=(2,3,'o2','other',0,6,1)
bad('wrong incoming',lambda:base(tmp),'incoming')
products=tuple(a.Product(a.MODEL,s,m,i,'toy:seal',('toy:'+m+i,),source,'toy:menu') for m,i in a.ARMS)
def noise(p,j):
    return (p,{'ledger':dict(label=s+'/eps'+str(j),actions={'scene':actions(9+j)}),
               'rows':[dict(scenario_id='scene',J0_t=9+j)]})
n2=tuple(noise(p,i) for i,p in enumerate(products[2:]))
streams=tuple((p,tuple((p.members[0],'scene',k,slots+ext) for k in keys)) for p in products)
route=r.Routed(s,access,a.Main(s,source,True,True,()),((1,'scene',streams),),())
n,pairs=port.from_n2(b,route,n2)
check('same originals',pairs[0][1][0] is n2[0][1]['rows'][0],True)
check('both perturbed native',tuple(g.rows[0][2][0][1] for g in n),(9,10))
check('no relabel',n[1].rows[0][2][34],(('toy:N21','scene',('R','o2','n'),slots+ext),9))
tmp=deepcopy(n2)
tmp[1][1]['ledger']['label']=s+'/eps0'
bad('wrong amplitude',lambda:port.from_n2(b,route,tmp),'target')
tmp=deepcopy(n2)
tmp[0][1]['rows'][0]['J0_t']=7
bad('wrong S0',lambda:port.from_n2(b,route,tmp),'perturbed_origin')
tmp=deepcopy(n2)
tmp[0][1]['ledger']['actions']['scene'].append((3,1,'o0','',-1,0,0))
bad('order control',lambda:port.from_n2(b,route,tmp),'action_count')
p=products[0]._replace(index='3',members=('toy:curve',))
v=tuple((('N1',slot,0),8) for slot in slots)
def pack(z):
    return port.translations(b,'toy:T4',(p,),((p,((1,'scene',z),)),))
result=pack(v)
check('separate T4',result[0].rows[0][2][1],(('toy:curve','scene',('N1','o1',0),('o1',)),8))
bad('changed draw',lambda:pack(((('N1','o0',1),8),)+v[1:]),'draw_key')
print('PC original layout adapters done')
