"""Check PC source references and in-memory admission predicates. Never call phase or write a pair."""
from pathlib import Path,PurePosixPath
from types import SimpleNamespace as NS
import ast,json,hashlib,io,zipfile,types,textwrap
P=Path(__file__).resolve().parent
T=P.parents[9]
F=T/'cl1330_keyan10/wf/approval22/preflight13'
S=P.parents[1]/'first22_r3'
def need(x):
    if not x:raise ValueError('pair refusal')
def H(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
pin='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
m=types.ModuleType('fixture')
exec(compile(get(P/'parent241.py',pin),'parent241','exec'),vars(m))
pair=get(F/'PAIR_UNBOUND.json','c9586c8161a0a11ad7c3009444cf02c02fff6f76b3acb2874aad41d38967a4d7')
doc=m.parse(pair)
orig=m.parse(get(F/'ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10'))
cfg,gpu=doc['241'],doc['142']
need(cfg['state']==gpu['state']=='UNBOUND' and cfg['writer_static']['limit_bytes'] is None)
src=gpu['sources']
need(cfg['peer']['sources']==src and len(src)==24 and len(orig)==29)
remote={}
for k,row in orig.items():
    p=(T/row['t5_relative']).resolve(strict=True)
    need(T in p.parents and k.startswith('code/') and p.suffix in ('.py','.json'))
    remote[k[5:]]=get(p,row['sha256'])
need({n:H(b) for n,b in remote.items() if n.endswith('.py')}==src)
need(set(remote)-set(src)=={'models.review.json','terminal08.json','20261006.json','20261007.json','20261008.json'})
z=zipfile.ZipFile(io.BytesIO(get(S/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')))
assets={k:H(z.read(k)) for k in z.namelist()}
need(len(assets)==64 and len(cfg['sources'])==54)
for k in src.keys() & cfg['sources'].keys():need(src[k]==cfg['sources'][k])
recipe=get(S/'RECIPE.json',m.RECIPE)
base=m.parse(recipe)
for k in base:
    if k not in ('models','peer'):need(cfg[k]==base[k])
need(cfg['peer']['mig_uuid']==gpu['mig_uuid']==base['peer']['mig_uuid'])
need(cfg['models']['sha256']==gpu['models']['sha256']==H(remote['models.review.json']))
fw=ast.parse(remote['forward142.py'])
def var(k):
    v=next(n.value for n in fw.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k)
    if isinstance(v,ast.Call):
        need(v.func.id=='dict' and not v.args)
        return {x.arg:ast.literal_eval(x.value) for x in v.keywords}
    return ast.literal_eval(v)
need(gpu['device_identity']==var('PIN142'))
for seed,(launch,ck,conf) in var('LOCKS').items():
    need(H(remote[str(seed)+'.json'])==launch)
    need(cfg['peer']['models'][str(seed)]==dict(model='Wayformer',checkpoint_sha256=ck,config_sha256=conf,
         source_sha256=var('SOURCE'),epoch=150,torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest'))
phase=z.read('code/phase.py').decode()
frag=textwrap.dedent(phase[phase.index('    required={'):phase.index("    env=ctx.read(cfg['environment'])")])
exec(compile(frag,'source_requirements','exec'),dict(cfg=cfg,need=need))
R=m.ROOT=PurePosixPath(cfg['root'])
m.Path=PurePosixPath
A=m.A=R/'authority'
m.time=NS(time_ns=lambda:m.SEALED_NS+20)
m.os=NS(statvfs=lambda path:NS(f_flag=0,f_frsize=1,f_bavail=300,f_favail=50),ST_RDONLY=1)
# Only artificial numbers, never emit a usable order, inventory or permit.
cfg.update(state='BOUND',accepted_storage_contract='owner-approved-s05-accounting')
cfg['writer_static']['limit_bytes']=100
gpu['state']='BOUND'
store={R/'RECIPE.json':recipe,A/'item13.md':get(T/'cl_mainline_operations_20261222/WF7B_ITEM13_20261222_r2.md',m.ITEM),
       A/'models.review.json':remote['models.review.json'],R/'inventory.json':m.pack(doc)}
m.read=lambda p,h:m.check(store[p],h)
m.absent=lambda p:need(p not in store)
for stage in ('build','compare'):
    t=H(stage.encode())
    g=dict(phase=stage,root=str(R),owner='fixture',signed_at='fixture',truth_join=False,issue=stage,attempt=1,
      entry_sha256=m.TRUST,accepted=m.ACCEPTED,analysis=m.ANALYSIS,analysis_sealed_ns=m.SEALED_NS,
      not_before_ns=1,expires_ns=m.SEALED_NS+21,models=cfg['models'],inventory=H(store[R/'inventory.json']),
      input_roots=cfg['input_roots'],selected_csv=cfg['selected_csv'],s05_limit_bytes=100,
      required_free_bytes=300,required_inodes=50,grant_sha256=t,s05_sha256=t,review_sha256=t,log_sha256=t,
      parent_sha256=pin,item13_sha256=m.ITEM,analysis_seal_sha256=m.SEAL)
    p={k:g[k] for k in ('phase','owner','signed_at','item13_sha256','required_free_bytes','required_inodes')}
    p.update(scope='Wayformer-nuPlan-7b',inventory_sha256=g['inventory'],truth_join=False,attempt=1,prior={})
    if stage=='compare':p['prior']['build']=g['build_done_sha256']=H(b'dummy')
    store[A/(stage+'.json')]=m.pack(p)
    g['permit']=H(m.pack(p))
    m.authorize(g,NS(tree=lambda r,g:assets))
print('PC source pins 54/24 + 5 metadata, overlap',len(src.keys() & cfg['sources'].keys()))
print('Approved item and sealed analysis pins, source requirements and both artificial budget admissions agree.')
print('No signed runtime ticket or bound inventory produced. No stage, host or private data.')
