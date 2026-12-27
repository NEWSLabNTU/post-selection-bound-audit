"""Local static ID comparison. No grant, launch, network or data reads."""
from pathlib import Path
import json,csv,zipfile,ast,hashlib,io
P=Path(__file__).resolve().parent
Q=P.parents[5]
T=P.parents[8]
I=T/'cl1330_wf241_cuda_issuer'
V=Q/'cl1330/cuda_review'
def need(x):
    if not x:raise ValueError('static identity mismatch')
def H(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    x=p.read_bytes()
    need(H(x)==h)
    return x
def tsv(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t'))
def obj(p,h):return json.loads(read(p,h))
sig=obj(I/'sign.json','d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09')
reviews=tsv(read(V/'REVIEW.tsv','3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0'))
desk=json.loads((T/'cl1330_keyan10/wf/approval22/desk22.json').read_bytes())
models=obj(Q/'supplement9/models.review.json','002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c')
end=obj(Q/'supplement9/terminal08.json','b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc')
dev=zipfile.ZipFile(io.BytesIO(read(V/'WF241_B_REVIEW.zip','c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')))
new=zipfile.ZipFile(io.BytesIO(read(P/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')))
env=json.loads(new.read('config/environment.json'))
need(sig['python'][1:]==[env['python'],env['exe_sha256']])
need(len(sig['packages'])==env['count']==166 and H(json.dumps(sig['packages'],sort_keys=True,separators=(',',':')).encode())==env['recordset'])
def value(file,name):
    return next(ast.literal_eval(n.value) for n in ast.parse(new.read('code/'+file+'.py')).body if isinstance(n,ast.Assign)
                and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name)
locks=value('forward142','LOCKS')
need(tuple(locks)==value('apply_session','SEEDS')==(20261006,20261007,20261008))
need(value('cl162/core','K')==value('cl240_core','K')==31)
need(value('wfledger/ledger','PACKINGS')=={'formal':128,'certificate':1})
need(set(models['checkpoints'])=={'20261006','20261007'} and models['terminal08']['sha256']==H((Q/'supplement9/terminal08.json').read_bytes()))
need(end['terminal_state']=='finished' and end['completed_epochs']==150 and int(end['seed'])==20261008)
manifest=read(V/'CODE43.projected.sha256','d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87')
code={k:h for h,k in (line.split('  ') for line in manifest.decode().splitlines())}
need(len(code)==43)
for k,h in code.items():
    raw=(I/'code/cl449/realbind.py').read_bytes() if k=='cl449/realbind.py' else dev.read('draft/code/'+k+'.review')
    need(H(raw)==h)
need(len(reviews)==len(desk['systems'])==3)
records=[]
for n,seed in enumerate(locks):
    s=str(seed)
    r=reviews[n]
    w=desk['systems'][n]
    launch,ck,conf=locks[seed]
    sign=sig['systems'][s]
    a=obj(I/(s+'.json'),sign['binding'])
    x=a['inputs']
    need(x==json.loads(dev.read('draft/'+s+'.binding.review'))['inputs'])
    need(a['system']==w['system']==seed and a['mode']==a['labels']['kind']=='real' and a['fixture'] is None)
    need(a['run_root']=='/home/thsxw/cl788/wf1302b/runs/'+s and r['attempt']==w['launch_id']=='wf'+s+'_a01')
    need(r['binding_sha256']==sign['binding']==w['binding'] and r['seed']==s and sign['plan']==H((Q/'fit241/plan.md').read_bytes()))
    need(sign['manifest']==w['manifest']==H(manifest)==r['manifest_sha256'] and a['code']==code)
    need(w['evidence']=='ACCOUNTED_DECLARATION_ONLY')
    need(x['split']=='dev' and x['ledger_batch_size']==128 and x['run_id']=='formal-s'+s+'-v1')
    need(x['ledger_dir'].endswith('/cl812_s0'+s[-1]+'_rehearsal_01/ledgers/formal'))
    orig=models['checkpoints'][s] if n!=2 else end
    need(ck==orig['sha256']==w['checkpoint']==x['checkpoint_sha256'] and orig['epoch']==w['checkpoint_epoch']==150)
    need('/formal-s'+s+'-v1/checkpoints/epoch=150-' in orig['path'])
    need(models['launch'][s]['sha256']==launch and int(models['launch'][s]['seed'])==seed)
    need(x['ledger_model']==dict(checkpoint_sha256=ck,config_sha256=conf,source_sha256=value('forward142','SOURCE'),
          model='Wayformer',device='cuda:0',deterministic=True,precision='float32/highest',epoch=150,torch='2.11.0+cu128'))
    need(a['runtime']==dict(cublas_workspace_config=':4096:8',cuda='12.8',cuda_visible_devices='0',device='cuda:0',
          device_name='NVIDIA GeForce RTX 5090',numpy='2.2.6',threads=4,torch='2.11.0+cu128'))
    need(sum(row[2] for row in a['expected_fold_counts'])==2915)
    records.append({k:x[k] for k in ('cache_index_sha256','eval_window_list_sha256','folds_csv_sha256','features_manifest_sha256',
                     'ledger_header_sha256','ledger_index_sha256','checkpoint_sha256')})
for k in records[0]:
    need(len({r[k] for r in records})==(3 if k.startswith(('ledger','checkpoint')) else 1))
result=dict(scope='PC program and administrative bindings only',seeds=list(locks),checkpoint_epoch=150,
            ledger_batch=128,code=43,packages=166,reference_model='Wayformer',identity=records,
            desk_sha256=H((T/'cl1330_keyan10/wf/approval22/desk22.json').read_bytes()))
with (P/'IDENTITY.json').open('xb') as f:f.write((json.dumps(result,sort_keys=True,indent=2)+'\n').encode())
print('Static references agree; no live input or output checks.')
