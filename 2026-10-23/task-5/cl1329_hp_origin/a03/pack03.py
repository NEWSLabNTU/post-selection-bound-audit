from pathlib import Path
import ast,base64,io,json,zipfile,difflib,hashlib,re
D=Path(__file__).resolve().parent
J=D.parent.parent/'cl1329_keyan10'
A=J/'a03'
J=J/'a02'
P=A/'hp29'
H=lambda b:hashlib.sha256(b).hexdigest()
def rd(n):return (P/n).read_bytes()
import sys
M,delta_pin=sys.argv[1:]
assert H((J/'hp29/FILES.tsv').read_bytes())=='c56f9aa4545049d1936de49634dc053da1f90db2733b7486a7c5172b7b77bedf'
assert H(rd('FILES.tsv'))==M and H(rd('delta.diff'))==delta_pin
groups={}
flat={}
for l in rd('FILES.tsv').decode().splitlines():
 h,p=l.split('\t')
 sub,n=p.split('/')
 assert re.fullmatch(r'[A-Za-z0-9._-]+',sub) and re.fullmatch(r'[\w.]+',n) and n not in flat
 b=rd(n)
 assert H(b)==h
 flat[n]=b
 groups.setdefault(sub,{})[n]=(h,base64.b64encode(b).decode())
assert len(flat)==18 and sorted(map(len,groups.values()))==[1,4,6,7]
assert ''.join(h+'\t'+d+'/'+n+'\n' for d in sorted(groups) for n,(h,_) in sorted(groups[d].items())).encode()==rd('FILES.tsv')
z='bound24_r2.zip'
assert flat[z]==(D/z).read_bytes() and H(flat[z])=='78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0'
def content(b):
 with zipfile.ZipFile(io.BytesIO(b)) as v:return {n:v.read(n) for n in v.namelist()}
old={n:(J/'hp29'/n).read_bytes() for n in flat}
inner=content(flat[z])
base=content(old[z])
def aliases(m,n):
 return {H(v):H(n[k]) for k,v in m.items() if v!=n[k]}
mp={**aliases(old,flat),**aliases(base,inner)}
def normal(b):
 b=b.replace(b'HP07-a02',b'HP07-a03').replace(b'pair1303_a02',b'pair1303_a03')
 for x,y in mp.items():b=b.replace(x.encode(),y.encode()).replace(x[:16].encode(),y[:16].encode())
 return b
delta=[]
for n,b in flat.items():
 if n.endswith('.py'):
  assert normal(old[n])==b,n
  ast.parse(b,feature_version=(3,10))
  delta.extend(difflib.unified_diff(old[n].decode().splitlines(True),b.decode().splitlines(True),fromfile='a/'+n,tofile='b/'+n))
 elif n!=z:assert b==old[n]
assert ''.join(delta).encode()==rd('delta.diff')
for n in ['receive29.py','schedule29.py','parent29.py','one29.src','OWNER.txt']:
 b=(A/n).read_bytes()
 print(n,H(b))
 if n.endswith('.py'):ast.parse(b,feature_version=(3,10))
 if n in ('receive29.py','schedule29.py'):assert b==normal((J/n).read_bytes())
for n in ['accept24_split','load24','custody24']:
 t=ast.parse(flat[n+'.py'])
 table=next(ast.literal_eval(x.value) for x in t.body if isinstance(x,ast.Assign) and x.targets[0].id=='PINS')
 for name,h in table.items():
  if '.' not in name:name+='.zip' if name=='bound24_r2' else '.py'
  assert H(flat[name])==h
for k,v in {'coordinator24':'registrar24','registrar24':'custody24','hp25':'coordinator24 supply25','disk26':'hp25 quota26','event241_r2':'load24 accept24_split','origin_inputs24':'load24 event241_r2'}.items():
 for x in v.split():assert H(flat[x+'.py']).encode() in flat[k+'.py']
for k in ['hp25','supply25','disk26']:
 assert H(flat[k+'.py']).encode() in (A/('parent29.py' if k=='hp25' else 'receive29.py')).read_bytes()
assert len(flat['registrar24.py'])==2884
assert {k.split('/')[0] for k in (x.split('\t')[1] for x in rd('FILES.tsv').decode().splitlines())}=={
 'HP07-a03.cold.'+H(flat['accept24_split.py'])[:16],'HP07-a03.link.'+H(flat['event241_r2.py'])[:16],
 'KEYAN10_CL1329_HP_'+H(flat['disk26.py'])[:16],'KEYAN10_CL1329_coord_hp_'+H(flat['coordinator24.py'])[:16]}
template=(D.parent/'install.src').read_text()
template=re.sub(r'^need\(set\(G\)==.*$',"need(tuple(sorted(G))=="+repr(tuple(sorted(groups)))+")",template,flags=re.M)
template=template.replace("k.startswith('HP07-')","k.startswith('HP07-a03.')")
code=template.replace('@GROUPS@',repr(groups)).replace('@MAN@',M)
assert 'HP07-a02' not in code and code.isascii()
ast.parse(code.split("<<'INSTALL'\n")[1].split('\nINSTALL')[0],feature_version=(3,10))
with (D/'install03.sh').open('xb') as f:f.write(code.encode())
print(H(code.encode()),sum(map(len,flat.values())))
