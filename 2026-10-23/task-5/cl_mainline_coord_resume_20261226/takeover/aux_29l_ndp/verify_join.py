"""New cross-boundary examples. No actual predictions, files of results, or service code."""
from pathlib import Path
from types import SimpleNamespace as Obj
from hashlib import sha256
import ast
import sys
import numpy as np

D=Path(__file__).resolve().parent
B,T=D.parent,D.parents[2]
G=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
sys.path[:0]=[str(p) for p in (D,B/'aux_np_28k',B/'aux_np_28j_occupancy',
                               B/'aux_ndp_reuse_28k',G/'aux_dt_28j')]
from combine import Original, Scored, planned, join

# Only the two named pure helpers and their integrity constants. No other reader imports.
p=T/'cl436_womd_reader_implementation'/'code'/'womdr'/'step1a.py'
data=p.read_bytes()
assert sha256(data).hexdigest()=='16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244'
tree=ast.parse(data)
tree.body=[n for n in tree.body if
           (isinstance(n,ast.FunctionDef) and n.name in ('original_winner','join_source')) or
           (isinstance(n,ast.Assign) and n.targets[0].id in ('INTEGRITY','ORIGINAL_IMPLICATED'))]
ns={'np':np,'Stop':ValueError}
exec(compile(tree,str(p),'exec'),ns)
step=Obj(**{k:ns[k] for k in ('original_winner','join_source','INTEGRITY')})
print('Python',sys.version.split()[0],'NumPy',np.__version__,flush=True)

A,Y,C=20261006,20261007,20261008
slots=tuple(range(98,67,-1))
outside=(7,22)+tuple(range(120,151))
def row(key,scene,resident,out=()):
    return dict(window_id=key,scenario_id=scene,sdc_id=800,roster=(800,)+resident,outside=out)
wide=row('busy','b',slots,outside)
idle=row('quiet','z',(53,))
skip=row('not-selected','a',())
index=(idle,skip,wide)
links=((1,'east','quiet','z'),(3,'west','busy','b'))
source=('fiction',)
# T1 final order is quiet,busy. Selected batch busy,quiet. Global stream keys 1,2.
def physical(r):
    yield ('S0',)
    for x in r['roster'][1:]:
        yield ('D',x)
    for x in r['roster'][1:]:
        for y in r['outside']:
            yield ('R',x,y)

def formal(r):
    ids=r['roster']
    yield ('S0',ids,None,None)
    for i,x in enumerate(ids[1:],1):
        yield (f'D:{i}',tuple(v for v in ids if v!=x),x,None)
    for i,x in enumerate(ids[1:],1):
        for j,y in enumerate(r['outside']):
            yield (f'R:{i}:{j}',tuple(v for v in ids if v!=x)+(y,),x,y)
    for i,x in enumerate(ids[1:],1):
        yield (f'O:{i}',tuple(v for v in ids if v!=x)+(x,),x,x)
def fresh():
    return {r['window_id']:formal(r) for r in (wide,idle)}

def entries(r,gains):
    out=[(0,-1,'','',-1,100,0)]
    for i,x in enumerate(r['roster'][1:],1):
        out.append((1,i,str(x),'',-1,101,-1))
    for i,x in enumerate(r['roster'][1:],1):
        for j,y in enumerate(r['outside']):
            g=gains.get((i,j),-1)
            out.append((2,i,str(x),str(y),j,100-g,g))
    return out

def original(seed,gains,winning,ties):
    sid=str(seed)
    west=entries(wide,gains)
    rec={'scenario_id':'west','seed':seed,'ledger':'original','kind':'abstain'}
    best=-1
    h=0
    if winning:
        i,j=winning
        best=32+33*(i-1)+j
        h=gains[winning]
        rec.update(kind='swap',a_type=2,o_slot=i,i_index=j,o_id=str(slots[i-1]),
                   i_id=str(outside[j]),positive_ties=ties)
    w={'east':dict(L_w=0,n_occ=1,J_S0_mm=100,H_w_mm=0,best_swap=-1),
       'west':dict(L_w=33,n_occ=31,J_S0_mm=100,H_w_mm=h,best_swap=best)}
    led=dict(label=sid,windows=w,actions={'east':entries(idle,{}),'west':west})
    # Registration may be keyed in a different order. Join by original scene key.
    return Original(seed,led,(rec,dict(scenario_id='east',seed=seed,ledger='original',kind='abstain')))

def make(curve=False):
    who=original(Y,{(31,0):6},(31,0),1)
    incoming={A:original(A,{(1,0):8,(1,1):8,(2,0):8},(1,1),3),
              C:original(C,{},None,0)}
    heads=Obj(locator=Obj(window='west'))
    ignore=Obj(final=False)
    windows=[ignore,Obj(final=True,name='east',L=0,slots=(53,),outside=(),common=tuple(physical(idle))),
             ignore,Obj(final=True,name='west',L=33,slots=slots,outside=outside,original=heads.locator,
                        common=tuple(physical(wide)))]
    roles=[('N1',0,0.1),('N1b',0,0.1),('N2',0,0.01),('N2',1,0.1)]
    if curve:
        roles=[('N1b',3,3.0)]
    items=[]
    refs={}
    records={}
    for m,j,amp in roles:
        name=f'{m}_{amp:g}'
        prod=Obj(model='NDPNet',method=m,index=str(j),seed=str(Y),source=source,members=(name,),seal='demo')
        refs[name]=prod
        meta=dict(model='ndpnet',predictor='model',seed=Y,amplitude=amp,stream_amplitude=amp,product=m,
                  n0_sha256='n0',checkpoint_sha256='cp',action_table_sha256='at',action_code_sha256='ac',
                  batch='one item per model call')
        n2=m=='N2'
        records[name]=dict(rows=1057 if n2 else 1023,landed_rows=2 if n2 else 1023,
                           sqlite_bytes=10,sha256='ref'+name)
        expected=dict(meta,windows=2,arms={name:dict(records[name])})
        if n2:
            meta['excluded_actions']='O'
            gains={(1,1):(-9,4)[j],(31,0):2+j}
            d=dict(ledger=dict(label=f'{Y}/eps{j}',actions=dict(east=entries(idle,{}),west=entries(wide,gains))),
                   rows=[dict(scenario_id='east',J0_t=100,H_s=0,g_st=0),
                         dict(scenario_id='west',J0_t=100,H_s=6,g_st=2+j)])
        elif m=='N1':
            d=[('busy',f'N1:{i}:{q}',100*i+q) for i in range(31,0,-1) for q in range(32,-1,-1)]
        else:
            d=[('busy',f'N1b:{i}',10000*j+i) for i in range(1022,-1,-1)]
        items.append(Scored(prod,expected,meta,d))
    def job(order):
        text=','.join(name.replace('_',':') for name in order)
        count=lambda name: (1055,2) if name.startswith('N2_') else (1023,0)
        timing=[dict(window_id=w,position=i,arm=name,forwards=count(name)[i])
                for i,w in enumerate(['busy','quiet']) for name in order[i:]+order[:i]]
        receipt=dict(model='ndpnet',seed=Y,predictor='model',windows=2,n0_sha256='n0',
                     arms={k:records[k] for k in order})
        return planned(Y,'W19' if curve else 'W17',text,index,windows=['busy','quiet'],
                       actions=None if curve else fresh(),rotate=True,timing=timing,receipt=receipt)
    jobs=[job(['N1b_3'])] if curve else [job(['N2_0.1','N1b_0.1','N2_0.01']),job(['N1_0.1'])]
    kw=dict(stage='T4' if curve else 'T3',jobs=jobs,scored=items,access='separate' if curve else 'small',
            rows=list(index),links=list(links),target=who,source=source,windows=windows,originals=[heads],
            draws=np.tile([[1,0],[0,0]],(10000,1)),unit='mm')
    if not curve:
        full=[]
        for name,pos,r in [('east',1,idle),('west',3,wide)]:
            vectors=[]
            old,external=r['roster'][1:],r['outside']
            for item in items:
                prod=item.product
                if prod.method=='N1':
                    vec=[(('N1',x,q),(x,)) for x in old for q in range(len(external))]
                elif prod.method=='N1b':
                    vec=[(('N1b',q),old) for q in range(len(old)*len(external))]
                else:
                    vec=[(k,old+external) for k in physical(r)]
                vectors.append((prod,[(prod.members[0],name,k,moved) for k,moved in vec]))
            full.append((pos,name,vectors))
        kw.update(incoming=incoming,step=step,formal=fresh(),
                  route=Obj(access='small',seed=str(Y),main=Obj(source=source),full=full))
    return kw

n=0
def ck(label,want,got):
    global n
    n+=1
    print(n,label,'expected',want,'observed',got,flush=True)
    if want!=got:
        raise AssertionError(label)
def reject(label,err,edit):
    case=make()
    edit(case)
    try:
        join(**case)
    except ValueError as e:
        ck(label,err,str(e))
    else:
        ck(label,err,'accepted')

case=make()
b,packets,pairs,directions=join(**case)
ck('target',(str(Y),['N1_0.1','N1b_0.1','N2_0.01','N2_0.1']),
   (b.seed,[q.product.members[0] for q in packets]))
ck('global / selected / final',([1,2],['busy','quiet'],[(1,'east'),(3,'west')]),
   ([s.stream_id[3] for s in case['jobs'][1].batch.steps],
    [s.window_id for s in case['jobs'][1].batch.steps],[(w.pos,w.name) for w in b.windows]))
ck('rotation',['N1b_0.1','N2_0.01','N2_0.1'],[s.arm for s in case['jobs'][0].batch.steps[3:]])
ck('one-slot row boundary',(('N1_0.1','west',('N1',97,0),(97,)),200),packets[0].rows[1][2][33])
ck('joint draw 33',(('N1b_0.1','west',('N1b',33),slots),33),packets[1].rows[1][2][33])
ck('short original',[0,0,2,2],[len(x.rows[0][2]) for x in packets])
ck('same original U32 and draws',(True,True),(b.windows[1].original is case['originals'][0],b.draws is case['draws']))
ck('independent original',('R',68,7),b.windows[1].winner)
ck('self rows preserved',(True,[2,3]),(pairs[0][1][1] is case['scored'][2].cells['rows'][1],
                                         [x[1][1]['g_st'] for x in pairs]))
ck('incoming signs + tie + abstention',
   {(A,Y,0):(0,-9),(A,Y,1):(0,4),(C,Y,0):(0,0),(C,Y,1):(0,0)},
   {k:tuple(v) for k,v in directions.items()})
solo=make()
solo['incoming'].pop(C)
ck('one source stays one',[(A,Y,0),(A,Y,1)],list(join(**solo)[3]))
curve=make(True)
_,cu,cp,cd=join(**curve)
ck('named W19 -> W20 only',(1,'separate',31022,(),{}),(len(cu),cu[0].access,cu[0].rows[1][2][-1][1],cp,cd))

def replace_batch(c,**kwargs):
    j=c['jobs'][0]
    c['jobs'][0]=type(j)(j.batch._replace(**kwargs),j.index,j.timing,j.receipt)
def change_stream(c):
    old=c['jobs'][0].batch.steps
    replace_batch(c,steps=(old[0]._replace(stream_id=(20261117,2,1,0)),)+old[1:])
def slot(c):
    c['rows'][2]=dict(wide,roster=(800,97,98)+slots[2:])
def draw(c,method):
    vec=c['route'].full[1][2][method][1]
    vec[33]=vec[32]
def wrong_direction(c):
    c['incoming'][A]=c['incoming'][C]
def switch(c):
    c['scored'][2:]=c['scored'][:1:-1]
def false_tie(c):
    r=c['incoming'][A]
    led=r.ledger
    led['actions']['west'][33]=tuple(list(led['actions']['west'][33][:6])+[7])
def exit_seed(c):
    c['jobs'][1].receipt['seed']=A

reject('other job seed','batch seed',lambda c:replace_batch(c,seed=A))
reject('other receipt','seed',exit_seed)
reject('wrong phase','batch stage',lambda c:replace_batch(c,stage='W19'))
reject('whole index flag','stream',change_stream)
reject('physical reordering','batch roster',slot)
reject('single route draw','translation route',lambda c:draw(c,0))
reject('joint route draw','translation route',lambda c:draw(c,1))
reject('amplitude consumption order','T3 role order',switch)
reject('other access','T3 context',lambda c:setattr(c['route'],'access','another'))
reject('keyed source reversed','source direction',wrong_direction)
reject('own seed substituted','self or foreign source',lambda c:c['incoming'].update({Y:c['target']}))
reject('winner lost original tie','original integrity: not_original_winner',false_tie)
reject('self on opposite amplitude','paired direction',lambda c:c['scored'][2].cells['rows'][1].update(g_st=3))
reject('wrong source key','original integrity: source_id_mismatch',
       lambda c:c['incoming'][A].winners[0].update(o_id='97'))
reject('nonfinal shifted in','T1 order',lambda c:c['links'].__setitem__(1,(2,'west','busy','b')))
reject('wrong declared seal reference','sha256',lambda c:c['scored'][0].expected['arms']['N1_0.1'].update(sha256='other'))
print('FINISHED integration observations',n,flush=True)
