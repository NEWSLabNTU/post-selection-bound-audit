"""Local independent inventory reconciliation only. Does not create tickets or contact hosts."""
from pathlib import Path, PurePosixPath
import hashlib,json,io,zipfile,ast,re
from datetime import datetime
T=Path(__file__).resolve().parents[1]
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1/install_pc01'
P=T/'cl1330_keyan10/wf/approval22/preflight13'
H=lambda buf:hashlib.sha256(buf).hexdigest()
def known(p,h):
 b=p.read_bytes()
 if H(b)!=h: raise ValueError(p.name)
 return b
inv=json.loads(known(P/'install01/FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'))
orig=json.loads(known(P/'ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10'))
m=known(W/'FILES29.tsv','3d39728eb41c36303f3964e6fd73fc0d33d08cb1d12327733b9bb6f1840fbe7d')
a=known(W/'CODE29.zip','e648a7b79d0c2b09f11f9c52e7b47cd99c6d4bcb95c198117c52e7177ce3cde9')
put=known(W/'r2/put142.py','9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744')
render=known(W/'r2/render142.py','dc4eb5300eb33cd2f3ef55ba4fd0e773a91cf30b2cd3ce40556d84e97bbb000e')
def literals(code):
 return {x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(code).body if isinstance(x,ast.Assign) and type(x.value)==ast.Constant}
r=literals(render);u=literals(put); right=inv['142'];peer=inv['241']['peer']
assert r['PROGRAM']==H(put) and r['ARCHIVE']==u['ZIP']==H(a) and r['MANIFEST']==u['MAN']==H(m)
assert r['PROPOSAL']==u['PROPOSAL']==H((P/'install01/FUTURE_INVENTORY.proposal.json').read_bytes())
assert right['sources']==peer['sources'] and len(peer['sources'])==24 and right['python']==u['PY']
assert right['root']=='/tmp3/thsxw_wf/wf1206' and right['host']=='arm-a100'
assert right['mig_uuid']==peer['mig_uuid']=='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
files={};dirs=set()
with zipfile.ZipFile(io.BytesIO(a)) as z:
 assert len(z.namelist())==len(orig)==29 and set(z.namelist())==orig.keys()
 for line in m.decode().splitlines():
  ha,bc,name,loc=line.split('\t')
  assert name not in files and (o:=orig[name])['sha256']==ha and o['t5_relative']==loc
  path=PurePosixPath(name)
  assert path.as_posix()==name and '..' not in path.parts and path.parts[0]=='code'
  dirs.add(path.parent.as_posix())
  b=z.read(name)
  assert len(b)==int(bc) and H(b)==ha and known(T/loc,ha)==b
  if name.endswith('.py'):
   ast.parse(b)
   assert peer['sources'][name[5:]]==ha
  else:assert name in ['code/'+s+'.json' for s in ('20261006','20261007','20261008','models.review','terminal08')]
  files[name]=b
assert files.keys()==orig.keys() and dirs=={'code','code/wfledger'}
model=json.loads(files['code/models.review.json'])
for seed in ('20261006','20261007','20261008'):
 x=files['code/'+seed+'.json']
 assert int(json.loads(x)['fields']['seed']['value'])==int(seed)
 assert model['launch'][seed]=={'seed':int(seed),'path':right['root']+'/code/'+seed+'.json','sha256':H(x)}
 j=json.loads(files['code/terminal08.json']) if seed=='20261008' else model['checkpoints'][seed]
 assert j['epoch']==peer['models'][seed]['epoch']==150 and j['sha256']==peer['models'][seed]['checkpoint_sha256']
 print('model metadata',seed,j['epoch'],j['sha256'])
print('PASS origins, full source bytes, dual inventory, roles, package and root',len(files),sum(map(len,files.values())))
print('PC only, no weights opened, no runtime or deployment claim',datetime.now().astimezone().isoformat())
