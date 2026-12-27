"""Synthetic arrays only. Source extraction avoids production module side effects."""
import ast,copy,hashlib,importlib.util,json,math,os,re,sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
from test_q6 import Mock,make,plan,replace,reject
import scene as S
import q6
from history import membership
from provider import Provider
T=Path('../../..')
supp=(T/'cl1230_cl253_q6_interfaces/SUPPLEMENT_CL1230A_PC_r2.md').read_text(encoding='utf8')
def bound(i,name):
    rel,h=re.search(r'^C%02d \| sha \| T5\\(.+?) \| (\w+)'%i,supp,re.M).groups()
    p=T/rel
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    spec=importlib.util.spec_from_file_location(name,p)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    return module
def parts(p,names,**kw):
    tree=ast.parse(Path(p).read_text(encoding='utf8'))
    tree.body=[a for a in tree.body if isinstance(a,(ast.FunctionDef,ast.ClassDef)) and a.name in names]
    assert len(tree.body)==len(names)
    ns=dict(np=np,json=json,math=math,re=re,os=os,**kw)
    exec(compile(tree,str(p),'exec'),ns)
    return NS(**ns)

db=bound(5,'day_bands')
pa=bound(4,'postlabel_analysis')
si=bound(10,'stat_inference')
statpath=T/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py'
assert hashlib.sha256(statpath.read_bytes()).hexdigest()=='fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1'
stats=parts(statpath,['shown'])
exec(compile(ast.Module(body=[a for a in ast.parse(statpath.read_text(encoding='utf8')).body if isinstance(a,ast.Assign)],type_ignores=[]),'join_stats.py','exec'),vars(stats))
W=parts('../code/v2/ho_core.py',['Tables','registered_part'],SYSTEMS=S.SYSTEMS)
U=parts('../code/v2/ho_common.py',['plain'])
main=parts('ho_label.py',['differing_fields'],U=U)
m=NS(DB=db,PA=pa,SI=si,W=W)
print('actual dependencies',db.CITIES,db.SEED,db.REPLICATES,sys.version.split()[0],np.__version__)
assert db.SYSTEMS==S.SYSTEMS and len(db.CITIES)==5
def toy(key,k,op):
    n=16 if op else 12
    ids=[f'o{j:02}' for j in range(n)]
    nv=min(n+1,15)
    meta=dict(window_id=key,status='cached',N_w=n,L_w=n+1-nv,n_valid=nv,n_occ=nv-1,
              slot_ids=['ego']+ids[:14]+[None]*(15-nv),cand_ids=ids[14:],feat_ids=ids,sdc_id='ego',
              pool_cur_invalid=1,cand_cur_invalid=0)
    xy=np.zeros((n,21,9))
    xy[:,:,0]=31
    xy[:,:,6]=1
    xy[:k,20,0]=30
    if op and k:
        xy[0,20,0]=31
        xy[-1,20,0]=30
    mask=np.ones((n,21),bool)
    mask[10,20]=False
    xy[11,:,6:8]=[0,1]
    dist=xy[:,20,0].copy()
    dist[10]=np.nan
    a=dict(feat_dist_t0_m=dist,feat_cur_valid=mask[:,20],feat_hist_valid_frames=mask.sum(axis=1),
           feat_type_code=np.argmax(xy[:,0,6:9],axis=1)+1,cand_obj_trajs=xy[14:],cand_obj_trajs_mask=mask[14:])
    a['s0_obj_trajs']=np.zeros((15,21,9))
    a['s0_obj_trajs_mask']=np.zeros((15,21),bool)
    a['s0_obj_trajs_mask'][0]=True
    a['s0_obj_trajs'][1:nv]=xy[:14]
    a['s0_obj_trajs_mask'][1:nv]=mask[:14]
    return meta,a
n=240
i=np.arange(n)
day=i//6
L=(i%6>=3).astype(int)*2
keys=['invented%03d'%j for j in i]
pop=NS(keys=keys,n=n,L=L,v0=np.ones(n),city=[db.CITIES[j//8] for j in day],
       recording=['rec%d'%(j//3) for j in i],vehicle=['car%d'%j for j in day],
       date=['time%d'%j for j in day],vday=['day%02d'%j for j in day])
def history():
    for j,key in enumerate(keys):
        yield toy(key,[4,5,10][j%3],L[j]>0)
for kind in ('dup','missing','future','wrongkey','distance','order'):
    rows=list(history())
    h,a=rows[3]
    if kind=='dup':h['cand_ids'][1]=h['cand_ids'][0]
    if kind=='missing':h['feat_ids'].pop()
    if kind=='future':a['future']=None
    if kind=='wrongkey':h['window_id']='other'
    if kind=='distance':a['feat_dist_t0_m'][2]=10
    if kind=='order':rows.reverse()
    reject(lambda:membership(pop,rows))
print('PASS key/order, roster, future and distance refusals')
check=parts('../cl1220_offline/reh/check_run_2.py',['found','planted'])
tok={k:[('fixture_'+k).encode()] for k in ['window key','recording','vehicle-day','vehicle','H5 group']}
tok['date']=[('1988-01-0%d'%j).encode() for j in range(1,5)]
assert all(check.planted(tok).values())
auth=Mock()
p=replace(plan,order=q6.digest('\n'.join(keys).encode()),purpose=S.PURPOSE)
# Use the same invented authority, with signatures for the full new purpose.
def signed():
    sig=[]
    for op,target in [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')]:
        msg=q6.canonical(dict(domain='CL1230-Q6-v1',plan=q6.asdict(p),op=op,target=target,count=1,expiry='2027-06-30'))
        from test_q6 import sign
        sig.append(sign(b'toy-owner',msg))
    return q6.Session(p,auth,sig,auth)
run=NS(cfg={'write_all_action_errors':False},a=NS(mode='standin',release_sha=p.release),root='/run/fake')
provider=Provider(signed(),history,stats,tok,check.found)
binding=provider.prepare(run,pop,S.PURPOSE)
assert np.array_equal(binding[1],i%3)
assert np.array_equal(membership(pop,(toy(key,[0,9,10][j%3],L[j]>0) for j,key in enumerate(keys)))[1],i%3)
loss={s:{a:np.full(n,1000.) for a in S.ARMS} for s in S.SYSTEMS}
for j,s in enumerate(S.SYSTEMS):
    loss[s]['S']+=(L>0)*(1-i%3)*(j+1)*(day+1)
    loss[s]['C-med']+=day
tab=W.Tables(pop,m)
arms=lambda a:{s:loss[s][a] for s in S.SYSTEMS}
reg=tab.bands({'S-N6':tab.series(arms('N6'),arms('S')),'N6-C-med':tab.series(arms('C-med'),arms('N6'))})
want={c:{s:W.registered_part(v) for s,v in group.items()} for c,group in reg.items()}
assert len(want)*4*3==24 and not main.differing_fields(W,reg,want)
bad=copy.deepcopy(want)
bad['S-N6']['average']['point']+=1
assert main.differing_fields(W,reg,bad)==['S-N6 / average / point'] and not auth.events
print('PASS registered comparison 24 synthetic fields and single-field refusal predicate')
receipt,hits=provider.retain(loss,n)
assert receipt['counts']==[1,2] and not hits
assert S.adjudicate(b'1198801012',tok['date'])==[(1,True,True)]
for b in (b'_19880101_',b'119880101_',b'_198801012'):
    try:S.adjudicate(b,tok['date'])
    except ValueError:continue
    raise AssertionError
print('PASS signed mock provider to external receipt, strict and modified Q10')
primary=S.primary_adapter(tab,m,pop)
out=S.summarize(pop,binding,loss,stats,primary)
assert all(z['p']==0.5 for z in out['bins'])
assert out['bins'][0]['conditional']==[20.5,41.,61.5,41.]
assert [z['paired'][-1]['E'] for z in out['bins']]==[20.5,0,-20.5]
assert out['high_low'][-1]['E']==-41 and out['common_day'][-1]['day']['E']==-41
for j,s in enumerate((*S.SYSTEMS,'average')):
    assert out['all'][j]==-reg['S-N6'][str(s)]['point']
    assert out['bins'][0]['primary'][j]['day']['usable']
    assert out['bins'][0]['primary'][j]['cluster']['usable']
assert not out['bins'][1]['primary'][0]['day']['usable']
assert not primary({pop.vday[j]:np.ones(3)*j for j in range(0,36,6)})[0]['day']['usable']
print('PASS registered daily and two-way bands, missing-stratum and constant refusals, F0 reconciliation and paired contrast')
small=binding[1].copy()
small[(small==2)&(day>=4)]=1
sparse=S.summarize(pop,(tuple(keys),small),loss,stats,primary)
assert sparse['bins'][2] is None and 'high_low' not in sparse and sparse['coverage'][2]['days']==4
assert not any(key in json.dumps(out) for key in keys)
print('PASS sparse suppression and no window identities')
