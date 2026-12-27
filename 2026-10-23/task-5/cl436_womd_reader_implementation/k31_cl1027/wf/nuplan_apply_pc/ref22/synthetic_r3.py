"""PC-only synthetic integration test. No connection, credential, training or truth access.
Run in a fresh interpreter with python -IB synthetic_pc.py. Never writes mock seals.
"""
import ast, csv, hashlib, importlib.util, io, json, os, sys, types
from pathlib import Path
from types import SimpleNamespace as NS
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_NUM_THREADS']=os.environ['MKL_NUM_THREADS']='1'
import numpy as np
import torch
torch.set_num_threads(1)
here=Path(__file__).resolve().parent
T=here.parents[4]
V=T/'wayformer_posttraining_ports/policy31'
Q=V/'cl1206_7b'
D=Q/'cl1330/split/pc22'
R=D/'run01'
H=D/'check01/home'
sys.path.insert(0,str(here))
import own_final as own
from pairs241 import SEEDS, Pairs, references
from own_final import sha, need
def raw(path,pin):
    data=path.read_bytes()
    need(sha(data)==pin,path.name)
    return data
def load(name,path,pin):
    data=raw(path,pin)
    mod=types.ModuleType(name)
    mod.__file__=str(path)
    mod.__package__=name.rpartition('.')[0]
    sys.modules[name]=mod
    exec(compile(data,str(path),'exec'),mod.__dict__)
    return mod
def encode(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

tree='0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83'
rows=csv.DictReader(io.StringIO(raw(T/'cl1306_keyan10/nuplan/TREE.tsv',tree).decode()),delimiter='\t')
code={r['relative_to_code']:(Path(r['candidate_on_PC']),r['sha256']) for r in rows}
for k,(path,pin) in code.items():
    raw(path,pin)
    if (R/'modules'/k).is_file():raw(R/'modules'/k,pin)
for k in ('actions.py','bridge.py','own_final.py','pairs241.py'):
    code[k]=(here/k,{'actions.py':'84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2',
      'bridge.py':'40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d',
      'own_final.py':'c096496ea7b07fb4054546d61a754b8ebf2cd5ffb76be6fe2e8ab5550e869411',
      'pairs241.py':'52212af5484f08a172b1dd1340ee6c4beb495a17620840484246d6efa23db776'}[k])
    raw(*code[k])
sys.path[:0]=[str(R/'modules'),str(Q/'fit241/code'),str(Q/'fit241/code/frozen/cl162v12')]
for name in ('cl240_core','cl243_core','cl244_core','cl247_core','cl248_core','cl253_core','cl259_core',
             'handoff','actions','speed','bridge'):
    load(name,*code[name+'.py'])
import bridge, handoff, actions, census, control04
from wfledger.history import load_window,load_cache_index
from cl449 import seal
from cl162 import features_v1 as fv
for key,mod in list(sys.modules.items()):
    rel=key.replace('.','/')+('/__init__.py' if hasattr(mod,'__path__') else '.py')
    if rel in code:raw(Path(mod.__file__),code[rel][1])
raw(Path(seal.__file__),'2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f')
split=load('split',D.parent/'split.py','7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3')
for name in ('wfpc','wfpc.variants_v12','wfday'):
    m=sys.modules[name]=types.ModuleType(name)
    m.__path__=[]
load('wfpc.contract',V/'contract.py','f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2')
C=load('wfpc.variants_v12.core',V/'variants_v12/core.py','7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b')
for name,pin in (('day_bands','6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4'),
                 ('stat_inference','f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'),
                 ('postlabel_analysis','a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f'),
                 ('adapter','a2696fbc189dc4aacefbc2eb9072742ec02dfa782f1165a2c1871e8b7c32d9cb')):
    adapter=load('wfday.'+name,Q/'cl1330/wf_k31_day_mt/r2'/(name+'.py'),pin)
    setattr(sys.modules['wfday'],name,adapter)
# Windows cannot import Linux resource/fcntl. Execute unchanged function bodies only.
def bodies(name,names,**kw):
    path,pin=code[name+'.py']
    tree=ast.parse(raw(path,pin))
    tree.body=[v for v in tree.body if isinstance(v,(ast.FunctionDef,ast.ClassDef)) and v.name in names]
    need(len(tree.body)==len(names),'source definitions')
    m=sys.modules[name]=types.ModuleType(name)
    vars(m).update(kw)
    exec(compile(tree,str(path),'exec'),vars(m))
    return m
import re
phase=bodies('phase',{'need'})
app=bodies('apply_session',{'hex64','checked_fits','inputs','_Handoff','application'},
           phase=phase,SEEDS=SEEDS,need=phase.need,re=re,MappingProxyType=types.MappingProxyType)
proj=json.loads(raw(R/'project.json','85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3'))
p=proj['a']
for key,name in [('common','common_windows.json'),('preflight','inputs.json')]:
    raw(H/name,p[key]['sha256'])
    p[key]['path']=str(H/name)
cache=load_cache_index(H/'cache',p['cache_sha256'])
ls={}
prefix=proj['prefix'].copy()
links=[proj['ack']['link']]
for s,pin in zip(SEEDS,['78b887ddac0e9f7a5b0370ff46b0366af05535e183cd04ab6d018d24145409ca',
                        '84b170a5670dc74ad61aa457fe652ec0adbc825815f25aedfa7374cf9254ee25',
                        '2b209832e968423e8777ddf8a24b3dbd16777a537b0b49acfa84053352f75a4e']):
    tag='s'+str(s)
    e=json.loads(raw(R/(tag+'.json'),pin))
    b=e['pins']
    remote=e['remote']
    need(split.canonical_hash(remote)==e['done'] and remote['model']['model']=='PC_SYNTHETIC_PROBE','PC only')
    refs={k:dict(path=str(H/tag/(v+'.json')),sha256=b[v])
          for k,v in [('index','INDEX'),('header','HEADER'),('completion','COMPLETE')]}
    refs['controls']=dict(path=str(H/(tag+'.controls.json')),sha256=b['controls'])
    local=split.local_seed(s,p,b,remote,'SYNTH_CPU_ONLY',refs)
    docs=[json.loads(raw(H/tag/(name+'.json'),b[name])) for name in ('HEADER','INDEX','COMPLETE')]
    side={k:json.loads(raw(H/tag/(k+'.json'),v)) for k,v in b['sidecars'].items()}
    members=split.ledger_members(s,cache,p['cache_sha256'],*docs,b,side)
    ack=json.loads((H/(tag+'.ack')).read_bytes())
    link=split.handoff_link(proj['tag'],proj['inventory'],tag,e['done'],proj['project'],members,links)
    need(ack['link']==link and ack['manifest']==split.canonical_hash(members)==e['members']
         and ack['stage']==tag and ack['files']==len(members),'synthetic acknowledgement')
    prefix[tag]=e['done']
    links.append(link)
    ls[s]=control04.recheck04(H/tag,b['INDEX'],'formal',H/'cache',p['cache_sha256'],local['controls'],
                              expected_model=remote['model'],tool=proj['inventory'])
split.stage_link('apply',241,proj['inventory'],[(k,split.PHASE_HOST[k],proj['inventory'],prefix[k])
                for k in split.PHASES[:-1]],prefix)
print('PC_SYNTH_ONLY recheck04',len(ls),p['windows'],p['actions'],flush=True)
def fake_final(s,pol):
    dim=own.DIMS[pol]
    std=C.Standardizer(np.zeros(dim),np.ones(dim),np.zeros(dim,bool))
    weights={k:v.numpy().copy() for k,v in C.make_net(dim,s).state_dict().items()}
    if s==SEEDS[0]:
        for v in weights.values():v.fill(0)
    files=own.files(s,pol)
    packet={}
    ch=dict(T=1000,tau=('-Infinity',0.,'Infinity')[SEEDS.index(s)],grid=(11,12,1)[SEEDS.index(s)])
    final=dict(chosen=ch,candidates=[ch],final_seed=C.derived_seed(s,5,5),standardizer_sha256=std.digest())
    for name,group,i in [('standardizer',dict(mean=std.mean,sd=std.sd,mask=std.mask.astype(np.int8)),1),
                         ('weights',weights,3)]:
        idx=[]
        buf=bytearray()
        for k,v in sorted(group.items()):
            idx.append(dict(key=k,dtype=str(v.dtype),shape=list(v.shape),offset=len(buf)))
            buf.extend(v.tobytes())
        packet[files[i]]=encode(dict(arrays=idx,bin_sha256=sha(buf),byte_order='little'))
        packet[files[i+1]]=bytes(buf)
        final[name+'_file_sha256']=sha(buf)
    packet[files[0]]=encode(dict(final=final))
    packet['manifest']=encode(dict(system=s,policy=pol,source='own_base',files={k:sha(v) for k,v in packet.items()}))
    return packet
models={s:{} for s in SEEDS}
for s in SEEDS:
    ch=dict(T=None,grid=(11,12,1)[SEEDS.index(s)],tau=('-Infinity',0.,'Infinity')[SEEDS.index(s)])
    hp={own.files(s,'H_cv')[0]:encode(dict(final=dict(chosen=ch,candidates=[ch])))}
    hp['manifest']=encode(dict(system=s,policy='H_cv',source='own_base',files={k:sha(v) for k,v in hp.items()}))
    models[s]['H_cv']=own.load_final(s,'H_cv',sha(hp['manifest']),hp,C)
    for pol in own.DIMS:
        pkt=fake_final(s,pol)
        models[s][pol]=own.load_final(s,pol,sha(pkt['manifest']),pkt,C)

objs={}
def keep(x):
    data=encode(x) if isinstance(x,dict) else x
    objs[sha(data)]=data
    return dict(sha256=sha(data))
def body(pin):
    return objs[pin['sha256']]
def ident(x):
    return sha(('SYNTH_ONLY/'+str(x)).encode())
def fake_fit(s):
    arrays={k:np.zeros(shape,dtype=dt) for k,(dt,shape) in handoff.FIELDS.items()}
    for k in ('cmed.p10_occupied','cmed.p3_occupied','n6.layer_occupied','n6.kappa','s.lam',
              'n6.safe_sd','s.safe_sd','s.keep','n6.keep','pdiff.sd','n6.alpha','s.alpha'):
        arrays[k].fill(1)
    arrays['cmed.p10_cuts'][:]=np.arange(1,10)
    arrays['cmed.p3_cuts'][:]=[.5,5.]
    arrays['n6.V'][:,:,0]=1.
    arrays['n6.b_mm'][:]=20
    arrays['n6.ybar'][::2]=arrays['s.ybar'][::2]=.04
    arrays['n6.tau'][:]=arrays['s.tau'][:]=(-np.inf,0.,np.inf)[SEEDS.index(s)]
    for k in ('n6','s'):
        arrays[k+'.grid'].fill((11,12,1)[SEEDS.index(s)])
    for k in ('m1','m2'):
        for field in ('tau','row','grid'): arrays[k+'.ref_n6_'+field][:]=arrays['n6.'+field]
    for key,v in dict(m=0,reason=1,grid=-1,row=-1,se_mm=np.nan,tau=np.nan).items():
        arrays['n6_1se.'+key].fill(v)
    if s==SEEDS[-1]:
        for k,v in dict(defined=1,m=4,reason=0,grid=1,row=0,se_mm=0.125,tau=np.inf).items():
            arrays['n6_1se.'+k].fill(v)
    arrays['pdiff.n_updates'].fill(3000)
    for k,v in C.make_net(20,s).state_dict().items():
        arrays['pdiff.state.'+k]=v.numpy()
    names=['ctx_'+k for k in fv.CTX_NAMES]+['N_w_div100','L_w_div100','ego_speed_t0_mps_cache_anchor']+bridge.S0S_NAMES
    # The original bridge requires this enum. All identities and blobs are fictitious and stay in RAM.
    identity=dict(system=s,mode='real',frame_order='SYNTHETIC',entry_version='cl1025-wf-blindfit-1.0',
              binding_sha256=ident(s),code_manifest_sha256=ident(-s),first_round_references='SYNTHETIC',
              f0_columns=names,pdiff_columns=names[:20],
              checkpoint=dict(run_id='formal-s%d-v1'%s,sha256=ls[s].header['model']['checkpoint_sha256']))
    blob=keep(seal.serialize(arrays,identity))
    launch='SYNTH_ONLY_'+str(s)
    receipt=dict(schema='cl449-blindfit-receipt-v1',entry_version=identity['entry_version'],system=s,launch_id=launch,
              binding_sha256=ident(s),code_manifest_sha256=ident(-s),handoff_sha256=blob['sha256'],
              status='SUCCESS',exit_status=0,nonfinite_flag=0)
    return dict(launch_id=launch,public=keep(receipt),blob=blob,binding=ident(s),manifest=ident(-s),archive_proof=ident(launch))
groups=[]
rows=[]
for j,r in enumerate(cache['windows']):
    k=r['key']
    rec=k['recording_id']
    facts=dict(city=adapter.day.CITIES[j%4],vehicle='synthetic-'+str(j),date='synthetic-date-'+str(j))
    groups.append(dict(recording_id=rec,vehicle_day=r['vehicle_day'],**facts))
    rows.append(dict(key=census.key(rec,k['anchor_us'],k['center_id']),recording=rec,day=r['vehicle_day'],
                     excess=len(r['candidate_ids']),**facts))
roster=keep(dict(recordings=groups))
metadata=dict(schema='wf-apply-metadata-proposal-2',cache=p['cache_sha256'],keys=p['common']['sha256'],
              roster=roster['sha256'],rows=rows)
fits={str(s):fake_fit(s) for s in SEEDS}
token=ident('not a grant')
ctx=NS(root=H,read=lambda pin:json.loads(body(pin)),file=lambda pin:NS(read_bytes=lambda:body(pin)),
       config=dict(roster=roster,recordings=len(groups),sources={'speed.py':code['speed.py'][1]}),
       permit=dict(fits=fits,batch=keep(metadata),speed_source=code['speed.py'][1],output_binding=ident('ob')))
def mock_archive(**kwargs):
    s=kwargs['system']
    f=fits[str(s)]
    need(kwargs==dict(grant_receipt=token,system=s,launch_id=f['launch_id'],receipt=f['public']['sha256'],
                handoff=f['blob']['sha256'],binding=f['binding'],manifest=f['manifest'],confirmation=f['archive_proof']),
         'mock witness')
    return NS(locked_and_archived_for=kwargs)
phase.reopen=lambda c,h:ls if c is ctx and h['project'] is p else None
def pack(x):
    if isinstance(x,np.ndarray):
        return ['array',x.dtype.str,list(x.shape),sha(x.tobytes())]
    if isinstance(x,dict):return {k:pack(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [pack(v) for v in x]
    if isinstance(x,np.generic):return x.item()
    return x
seen={}
def write(binding,pair,package):
    need(pair not in seen and binding==ctx.permit['output_binding'],'staging')
    s=pair[0]
    a=package['private']
    need(list(a['window_id'])==[w['window_id'] for w in ls[s].windows],'ID handoff')
    f=a['first_round']
    repl=np.array([r['excess']>0 for r in rows])
    for name,r in f.items():
        need(not r['acted'][~repl].any() and np.all(r['action_index'][~r['acted']]==-1),'domain')
        need(np.array_equal(r['acted'],np.isfinite(r['score']) & (r['score']>r['tau'])),'strict')
    g=f['G_direct_forced']
    need(np.all(g['acted']==repl) and np.array_equal(g['T'],f['G_direct']['T']),'forced')
    if s==SEEDS[-1]:need(not f['G_direct']['acted'].any(),'distinct forced')
    need(np.array_equal(f['H_cv_tau0']['acted'],f['H_cv']['score']>0),'H0')
    need(np.all(a['n6_pool_code'][~repl]==0),'L0')
    for j,k in enumerate(('empty_layer','nonfinite','signed_zero','finite_nonzero'),1):
        need((a['n6_pool_code']==j).sum()==a['n6_pool_counts'][k],'pool')
    g=a['gate_meta']['n6_1se']
    if s==SEEDS[-1]:
        need(g['defined'][0]==1 and g['tau'][0]==np.inf and g['m'][0]==4 and g['se_mm'][0]==.125,'defined')
    else:
        need(g['reason'][0]==1 and np.isnan(g['tau'][0]) and g['row'][0]==-1,'undefined')
    for i,r in enumerate(cache['windows']):
        w=load_window(H/'cache',r)
        import speed
        need(a['v0'][i]==speed.native(w),'native v0')
        if not repl[i]:continue
        hv=fv.hcv_window(w.s0['obj_trajs'],w.s0['obj_trajs_mask'],w.candidates['obj_trajs'],w.candidates['obj_trajs_mask'])
        for key,tau in [('H_cv',models[s]['H_cv'].tau),('H_cv_tau0',0.)]:
            hit=hv['s_w'] is not None and hv['s_w']>tau
            expected=32+(hv['o_star']-1)*rows[i]['excess']+hv['i_star'] if hit else -1
            need(f[key]['action_index'][i]==expected,'H_cv action')
    seen[pair]=sha(encode(pack(package)))
    return seen[pair]
def commit(binding,pins,data,day_sha):
    need(sha(data)==day_sha,'day pin')
    need(pins==tuple((*k,v) for k,v in seen.items()) and binding==ctx.permit['output_binding'],'pins')
    summary=json.loads(data)
    need(summary['delta_wf']==own.DELTA_WF and summary['schema']=='wf31-day-v2','day schema')
    for s in SEEDS:
        member=summary['systems'][str(s)]
        need(not member['missing_theta'] and len(member['windows'])==101,'member')
        for j,r in enumerate(member['windows']):
            need(r['key']==rows[j]['key'] and r['window_id']==ls[s].windows[j]['window_id'],'key')
            if not r['L'] or s==SEEDS[-1]:
                need(r['p_del'] is None and r['g_direct'] is None and not r['s_acted'],'abstention')
            elif s==SEEDS[0]:
                need(r['p_del']['action']=='a:1' and len(r['p_del']['menu'])==31 and
                     r['g_direct']['action']=='a:32' and r['g_direct']['deletion']=='a:1' and
                     len(r['g_direct']['same_slot_swaps'])==r['L'] and r['s_acted'],'first hit')
    return sha(encode([binding,pins,sha(data)]))
def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('accepted invalid synthetic mutation')
def run():
    import cl259_core
    ipc=np.array([0.,1.,np.nan,np.inf,-0.,0.,np.nextafter(0.,1.),-1.])
    idx=np.arange(len(ipc))
    need(actions.pool_code(idx>0,idx>1,ipc).tolist()==[0,1,2,2,3,3,4,4],'codes')
    ids=('c','a','b','d')
    b=NS(keys=ids,recording=('r',)*4,speed=np.array([.5,.5,.5,np.nan]),excess=np.ones(4),
         city=('C',)*4,day=tuple('1234'))
    a=actions.matching(b,np.ones(4),np.ones(4,bool),np.array([True,True,False,False]))
    need(a['system']['selected'].tolist()==[1,2] and a['recordings']['r']['selected'].tolist()==[1,2],'ID ties')
    rhat=np.ones((4,30,2))
    mapping,_,counts=actions.donor_map(cl259_core.first_donor,b,np.ones(4),rhat)
    need(mapping.tolist()==[2,2,1,-1] and counts['invalid_speed_unassigned']==1,'M2 ties')
    v=np.array([.49,.5,4.99,5.])
    cuts={'cmed.p3_cuts':np.array([.5,5.]),'cmed.p10_cuts':np.arange(1.,10.),
      'cmed.p10_occupied':np.ones(10),'cmed.p3_occupied':np.ones(3),
      'cmed.p10_median':np.zeros((10,30,2)),'cmed.p3_median':np.zeros((3,30,2))}
    need(actions.cmed(cuts,v)[2].tolist()==[0,1,1,2],'P3')
    reject(lambda:actions.cmed(cuts,b.speed))
    reject(lambda:own.load_final(SEEDS[0],'H_cv',sha(hp['manifest']),{'manifest':hp['manifest'],own.files(SEEDS[0],'H_cv')[0]:hp[own.files(SEEDS[-1],'H_cv')[0]]},C))
    a=NS(verified_first_success=mock_archive)
    locked=own.lock(metadata,ls,(load_window(H/'cache',r) for r in cache['windows']),models,C,fv)
    sink=Pairs(metadata,ls,ctx.permit['output_binding'],locked,own.DELTA_WF,adapter,write,commit)
    def staging(t,b):
        need(t==token and b==sink.binding,'mock binding')
        return sink
    a.open_private_staging=staging
    result=app.application(ctx,dict(project=p),a,token)
    need(result['grant']==token and len(seen)==3 and sink.closed,'closed')
    reject(lambda:sink.finish_staging(tuple(sink.pins)))
    bad=dict(pkt)
    bad['selection/other.json']=b'OOF'
    reject(lambda:own.load_final(SEEDS[-1],'G_direct',sha(pkt['manifest']),bad,C))
    bad=dict(locked[SEEDS[0]]['G_direct'],keys=tuple(r['key'] for r in rows[::-1]))
    reject(lambda:references(SEEDS[0],ls[SEEDS[0]],tuple(r['key'] for r in rows),dict(locked[SEEDS[0]],G_direct=bad)))
    _,_,ws,priv,_=sink.stages[0]
    missing=adapter.member(rows,ws,priv,{})
    need(len(missing['missing_theta'])==4 and 'p_del' not in missing['windows'][0] and
         'g_direct' not in missing['windows'][0],'missing refs')
    cells=actions.quintiles(np.arange(6,dtype=float),np.array([0,1,19,20,44,45]))
    need(cells['L_band'].tolist()==[-1,0,0,1,1,2] and cells['counts'].sum()==5,'bands')
    print('SYNTHETIC_ONLY PASS r5.application seeds=3 windows_each=101 actions_each=10952 '
          'mock_handoffs=3 own_final=6 H_cv=3 H0 forced_G v0 ID_ties W M2 P3 O16 1se_null_inf day=v2 L=0,1,19,20,44,45 missing_theta=4 '
          'rejected=spent,extra_file,reversed_keys no_labels no_signing no_private_output')
if __name__=='__main__':
    run()
