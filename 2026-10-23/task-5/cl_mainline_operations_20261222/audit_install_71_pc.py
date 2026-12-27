# PC-only independent check. No study input, no remote or imported project code.
from pathlib import Path as P, PurePosixPath as L
import hashlib, json,zipfile,ast
t=P(__file__).resolve().parent.parent
wf=t/'wayformer_posttraining_ports/policy31/cl1206_7b'
site=wf/'cl1330/split/pc22/sources/site241'
a=t/'cl1330_keyan10/wf/approval22/preflight13'
op=t/'cl_mainline_operations_20261222'
f=site/'first22_r3'
z=site/'parent241_pc02'
u=a/'install01'
sa=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def H(b):return hashlib.sha256(b).hexdigest()
def pin(p,d):
 b=p.read_bytes()
 same(p.name,H(b),d)
 return b
def same(k,v,w):
 print(k, 'observed', v, 'expected',w, 'OK' if v==w else 'FAIL')
 if v!=w:raise ValueError(k)
def J(pairs):
 assert len(dict(pairs))==len(pairs)
 return dict(pairs)
def parse(b):return json.loads(b,object_pairs_hook=J)
def files(p,d,n):
 import io
 with zipfile.ZipFile(io.BytesIO(pin(p,d))) as zp:
  keys=zp.namelist()
  same('distinct paths',(len(keys),len(set(keys))),(n,n))
  for x in keys:
   assert L(x).as_posix()==x and not L(x).is_absolute() and '..' not in L(x).parts and '\\' not in x
  return {x:zp.read(x) for x in keys}
b=files(u/'INSTALL71.zip','dea62f66c96a35556edba8fdab0fb03a7455dbaac3769a1a68c24c3c60b10f79',71)
c=files(f/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa',64)
idx=parse(pin(u/'INSTALL71.json','02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95'))
extra={'parent241.py':z/'r2/parent241.py','COLD.tsv':f/'COLD.tsv','RECIPE.json':f/'RECIPE.json','first_service241.py':site/'admin241_pc01/first_service241.py','trust241.py':f/'trust241.py','authority/models.review.json':wf/'supplement9/models.review.json','s05_241.py':z/'s05_pc01/s05_241.py'}
same('exact union',set(b)==set(idx)==set(c)|set(extra),True)
same('all member contents',sum(b[k]==v for k,v in c.items())+sum(b[k]==v.read_bytes() for k,v in extra.items()),71)
same('member digests',sum(H(v)==idx[k] for k,v in b.items()),71)
same('cold table',{n:h for h,n in (l.split('\t') for l in b['COLD.tsv'].decode().splitlines())}=={n:H(v) for n,v in c.items()},True)
same('authority',[x for x in b if x.startswith('authority/')],['authority/models.review.json'])
same('inventory absent','inventory.json' in b,False)
raw=pin(u/'put241.py','fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c')
def bindings(raw):
 return {x.targets[0].id:x.value.value for x in ast.parse(raw).body if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and isinstance(x.value,ast.Constant)}
g=bindings(raw)
for name,path in [('SEAL',op/'WF7B_PREINPUT_SEAL_20261222.json'),('ACCEPTED',a/'issue_WF7B241_OWN33_A01/accepted.json'),('SCOPE',op/'WF7B_ITEM13_20261222_r2.md')]:pin(path,g[name])
same('s05 binding',g['CHECK'],idx['s05_241.py'])
recipe=parse(b['RECIPE.json'])
env=parse(b['config/environment.json'])
seen=parse((sa/'10436_10.4.42.241/meta.json').read_bytes())
lines=pin(sa/'10436_10.4.42.241/stdout.txt',seen['stdout_sha256']).decode().splitlines()
ident=parse(next(l for l in lines if l.startswith('identity '))[9:])
dist=parse(next(l for l in lines if l.startswith('env '))[4:])
for key,k in [('python','python'),('machine','arch'),('kernel','uname'),('sha','exe_sha256')]:same(k,ident[key],env[k])
for k in ['recordset','count']:same(k,dist[k],env[k])
same('environment source',env['cpu_model'] in (sa/'10437_10.4.42.241/stdout.txt').read_text(encoding='utf-8'),True)
same('python path',ident['exe']==g['PY']==recipe['python']==recipe['writer_static']['python'],True)
same('execution code', {k[5:]:H(v) for k,v in c.items() if k.startswith('code/')}==recipe['sources'],True)
fs=env['runtime_files']
same('sources',len(recipe['sources']),54)
roots=recipe['input_roots'][2:]
same('runtime unique',len({x['path'] for x in fs}),796)
same('runtime under software only',sum(any(L(r) in L(x['path']).parents for r in roots) for x in fs),796)
p=parse(pin(u/'FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'))
pair=parse(pin(a/'PAIR_UNBOUND.json','c9586c8161a0a11ad7c3009444cf02c02fff6f76b3acb2874aad41d38967a4d7'))
for m in ('241','142'):pair[m]['state']='BOUND'
pair['241']['accepted_storage_contract']='owner-approved-s05-accounting'
pair['241']['writer_static']['limit_bytes']=137438953472
same('proposal only, 4 explicit assignments',p==pair,True)
same('both endpoints',p['241']['peer']['sources']==p['142']['sources'],True)
same('installed=PC',p['241']['sources']==recipe['sources'],True)
print('Software expected only, logical bytes',sum(len(x) for x in b.values()),'directories',len({str(p) for x in b for p in L(x).parents if str(p)!='.'}))
print('PASS local only')
