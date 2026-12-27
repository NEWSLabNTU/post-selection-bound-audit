"""PC only. Take exactly the named program and static configuration bytes."""
from pathlib import Path as P,PurePosixPath as U
from hashlib import sha256
import csv,io,json,tarfile,zipfile
A=P(__file__).resolve().parent
T=A.parents[8]
def need(v):
    if not v: raise ValueError('source identity')
def H(b):return sha256(b).hexdigest()
def take(path,h):
    b=path.read_bytes()
    need(H(b)==h)
    return b
def save(n,b):
    with (A/n).open('xb') as f:f.write(b)
    need((A/n).read_bytes()==b)
R='/home/thsxw/wf_nuplan_7b_241_a01'
O='/home/thsxw/cl999_heldout_build'
D=O+'/scenes'
assets={}
def put(n,b,h):
    need(H(b)==h and n not in assets and '..' not in U(n).parts and not U(n).is_absolute())
    if n.endswith('.py'):compile(b,n,'exec')
    elif n.endswith('.json'):json.loads(b)
    else:raise ValueError(n)
    assets[n]=b
    return dict(path=R+'/'+n,sha256=h)
table=take(A.parent/'close_r2/SOURCES.tsv','a7603159aa9b2188246a8c604c8932f35e9b9dfae6f905d2da1c946e2e956062')
sources={}
for row in csv.DictReader(io.StringIO(table.decode('utf-8-sig')),delimiter='\t'):
    n=row['relative_to_code']
    src=P(row['candidate_on_PC'])
    need(T in src.parents or (n in ('synthetic_validation.py','stat_inference.py') and
         src==P('D:/Codex/NewsLab RTX5090/数据集/pretraining_readiness_2026-10-21/code')/n))
    sources[n]=put('code/'+n,src.read_bytes(),row['sha256'])['sha256']
need(len(sources)==50)
tar=take(T/'cl447_wayformer_train_h5_build/code/s14/deploy_s14.tar.gz','a86a5900efaaa93ef39ab570a1aa3e556754712e2728934c4f11f43f3513e39e')
with tarfile.open(fileobj=io.BytesIO(tar),mode='r:gz') as f:
    def member(n):
        m=f.getmember('code/'+n)
        need(m.isfile())
        return f.extractfile(m).read()
    p=json.loads(member('bindings.json'))['wf_plan']
    for k in ('guard','wf_entry','wf_native','provenance_base_dataset','read_config'):
        n=U(p[k]['path']).name
        p[k]=put('writer/'+n,member(n),p[k]['sha256'])
    n='run_wf_dev_h5_v1.py'
    writer=put('writer/'+n,member(n),'d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2')
p.update(manifest_path_prefix=D+'/',scenario_root=D,output_root=R+'/native',work_dir=R+'/s14work',
         batch_id='wf-nuplan-7b-241-a01',limit_bytes=None)
def cfg(path,pin):
    return put('config/'+path.name,path.read_bytes(),pin)
grid=cfg(A.parents[5]/'host142r2/grid.json','bc71ee8074bd98b4f1eaa04adf95cc1fa97047bef4ba8178eb95c10c5b349283')
anchor=cfg(T/'cl965_heldout7b_apply_entry/exec2/anchor_grid_v1.json','abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab')
proof=cfg(T/'cl1330_keyan10/wf/approval22/mapping22.json','96334abe06a097a9464e33a9a1586ff5f1f43d43dc7a53bdb51728804c9038bb')
projector={k:p[k] for k in ('unitraj_root','unitraj_source_sha256','source_roots','read_config','provenance_base_dataset')}
recipe=dict(origin=O,grid=grid,anchor_grid=anchor,grouping_proof=proof,grouping_sha256=proof['sha256'],
  root=R,python=p['python'],sources=sources,host='newslab-server-241',recordings=243,projector=projector,
  converted_sdc_identity='ego',writer=writer,writer_static=p,scratch=p['work_dir'],state='UNBOUND',
  peer=dict(host='arm-a100',mig_uuid='MIG-1f985427-c4d5-5325-8248-9d6294931ce8',sources=None,models=None),
  selected_csv=dict(path=None,sha256='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494'),
  environment=None,models=None,accepted_storage_contract=None,input_roots=[D,None])
need(len(assets)==59)
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as z:
    for n,b in sorted(assets.items()):z.writestr(zipfile.ZipInfo(n),b)
with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as z:
    need(len(z.namelist())==59 and all(z.read(n)==b for n,b in assets.items()))
save('COLD.zip',buf.getvalue())
save('COLD.tsv',''.join(H(b)+'\t'+n+'\n' for n,b in sorted(assets.items())).encode())
save('RECIPE.json',(json.dumps(recipe,sort_keys=True,indent=2)+'\n').encode())
