"""Local packaging only. Does not import the worker or reach a station."""
import base64,csv,hashlib,io,json,tarfile,zipfile,ast,shlex
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
X=T/'cl829_mtr_formal_training_entry/exec'
U=X/'eval_4090_118_20261212'
A=X/'cl1330_nuplan_pc_20261222/a1_rebind_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def checked(path,expected):
    data=path.read_bytes()
    if H(data)!=expected: raise ValueError(path)
    return data
def encode(obj):return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
roles=checked(A/'ROLES07.sha256','89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97')
r=[s.split('  ',1) for s in roles.decode().splitlines()]
data=[checked(T/p,h) for h,p in r]
entry=checked(A/'ENTRY07_r4.txt','5f3efa0197478d708a138b90fc9807712b5b605431921ff26ac6fdb17cb2c40b')
lines=entry.decode().splitlines()
receipt=checked(A/'receive07.py','c60ba79e7ffe6bb0692e2a5b948d8bb15bf9cc4b62d05cb7f1b6c9f173005a4d')
a1=checked(U/'payload/A1_EVAL_CONFIG.json','2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d')
assert json.loads(data[2])==dict(json.loads(a1),seed=20261007)
cfg=json.loads(data[3]); fields=cfg['fields']; w=json.loads(data[1])
assert fields['seed']['value']==20261007 and w['epoch']==40 and w['run_id']=='15404687ffde446a8234d0bc8a30dbfa'
assert w['weights_sha256']=='298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b'
E='/home/thsxw/mtr_eval_118_20261212'
P=E+'/prod_r1'
O='/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212'
PY='/home/thsxw/cl820/cl823/venv/bin/python'
L=P+'/log/checks_gpu1_s07'
args={'$PY':PY,'$L':L,'$E':E,'$O':O}
def expand(s):
    for k,v in args.items():s=s.replace(k,v)
    assert '$' not in s
    return s
env=dict(x.split('=',1) for x in shlex.split(expand(lines[8])))
assert all(env[k]==v for k,v in fields['required_process_env']['value'].items())
old=(U/'remote/deploy_118_c1.sh').read_text()
b=base64.b64decode(old.split("tree.tar\" <<'B64'\n")[1].split("\nB64")[0])
assert H(b)=='738d36ab2dd68c41d9dd8a03da92b5f09deec0d611ad2bd5320f2ea3877d4c1c'
with tarfile.open(fileobj=io.BytesIO(b),mode='r:') as tar:
    listed=tar.extractfile('MANIFEST.sha256').read()
    assert H(listed)=='40a93b90182634f1fb5d32b0fadd97e11a7f4bfc9b79489b910f4e05f0310f37'
    tree={p:h for h,p in (s.split('  ',1) for s in listed.decode().splitlines()) if p.endswith('.py')}
    for name,h in tree.items():assert H(tar.extractfile(name).read())==h
assert tree['label_free_entry/throughput/mtr_adapter_tp.py']==r[16][0]
bound={E+'/tree/'+p:h for p,h in tree.items()}
bound[E+'/tools/formal_model_118.py']=r[15][0]
bound[P+'/tools/compare_ledgers.py']=r[13][0]
jdir='jobs/checks_gpu1_s07/'
deploy=['prod_r1/tools/ledger_4090_s07_pc.py','payload/WEIGHTS_07_E40.json','payload/A1_DERIVED_FROM_06_SEED07.json','prod_r1/payload/EVAL_07_118_GPU1.json']+['prod_r1/'+jdir+Path(r[i][1]).name for i in range(4,13)]
assert w['a1_eval_config']==E+'/'+deploy[2]
order=[s.split() for s in data[4].decode().splitlines()]
bud=list(csv.DictReader(data[17].decode().splitlines(),delimiter='\t'))
assert [int(s['coordinator_additional_MiB']) for s in bud]==[19307,19297,6949,19257,10985,2623,19001]
jobs={};compare={}
for i,((n,h),bs) in enumerate(zip(order,bud),1):
    j=json.loads(data[5+i]);assert h==r[5+i][0]==bs['job_sha256'] and n==j['name']==bs['job']
    assert j['lineage']==E+'/'+deploy[1] and j['formal_config']==E+'/'+deploy[3] and j['formal_config_sha256']==r[3][0]
    assert j['seed']==20261007 and j['mode']=='real' and j['purpose']=='check' and j['checkpoint_sha256']==w['weights_sha256']
    assert j['out']==O+'/'+n and j['ctl']==P+'/ctl/'+n and j['spool']==P+'/spool/'+n
    assert j['workers']==int(bs['workers']) and j['gpu_uuid']==env['CUDA_VISIBLE_DEVICES']
    assert j['windows_total']==2915 and j['windows_jsonl_sha256']=='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931'
    assert j['selection']==('all' if i==7 else [k*2915//32 for k in range(32)])
    mb=int(bs['coordinator_additional_MiB'])
    argv=[PY,'-B','-u','tools/ledger_4090_s07_pc.py','supervise','--job',jdir+n+'.json','--job-sha256',h,'--gpu-increment-mib',str(mb)]
    assert expand(next(x.split('] ',1)[1] for x in lines if x.startswith('[%d] '%i)))==' '.join(argv)
    jobs[str(i)]=dict(name=n,argv=argv,mb=mb,sha=h)
    bound.update({j['entry_dir']+'/'+p:d for p,d in fields['entry_code_sha256']['value'].items()})
byname={v['name']:k for k,v in jobs.items()}
for line in data[5].decode().splitlines():
    tag,kind,x,y=line.split()
    parents=[byname[x]]+([] if y=='-' else [byname[y]])
    argv=[PY,'-B','tools/compare_ledgers.py',kind]+[O+'/'+jobs[i]['name'] for i in parents]+[L+'/cmp/'+tag+'.json',tag]
    assert shlex.split(expand(next(x.split('] ',1)[1] for x in lines if x.startswith('['+tag+' CPU] '))))==['env','CUDA_VISIBLE_DEVICES=']+argv
    compare[tag]=dict(parents=parents,argv=argv)
assert len(jobs)==7 and len(byname)==7 and set(compare)=={'K6a','K6b','K5','K7'}
pins={path:r[i][0] for i,path in enumerate(deploy)}
case=dict(schema='MTR-nuPlan-07-check-only',roles=H(roles),receiver=H(receipt),entry=H(entry),judge=r[14][0],
          python=PY,home=E,log=L,cwd=P,env=env,preinstalled=bound,deploy=pins,jobs=jobs,comparisons=compare)
members={'CASE.json':encode(case),'__main__.py':(D/'case07.py').read_bytes(),'judge07.py':data[14],
         'ENTRY07_r4.txt':entry,'ROLES07.sha256':roles,'REQUEST07_r2.tsv':data[17],
         **{'payload/'+p:data[i] for i,p in enumerate(deploy)}}
for p,v in members.items():
    if p.endswith('.py'):compile(v,p,'exec')
buffer=io.BytesIO()
with zipfile.ZipFile(buffer,'w') as out:
    for p,v in sorted(members.items()):out.writestr(zipfile.ZipInfo(p),v)
raw=buffer.getvalue()
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    assert len(z.namelist())==len(members) and all(z.read(p)==v for p,v in members.items())
for p,v in [('CASE07.pyz',raw),('CASE.json',members['CASE.json'])]:
    dest=D/p
    if dest.exists():assert dest.read_bytes()==v
    else: dest.write_bytes(v)
print('Static package only',H(raw),'members',len(members),'new files',len(deploy),'existing code',len(bound),'7 commands and 4 comparisons match r4. No invocation.')
