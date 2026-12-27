from pathlib import Path
import sys,zipfile,hashlib,json,io,difflib
D=Path(__file__).resolve().parent
B=D.parent/'a03/hp29'
R=Path('cl1329_hp_origin/a04')
def sha(b):return hashlib.sha256(b).hexdigest()
def index(b):return dict(reversed(l.split('\t')) for l in b.decode().splitlines())
def contents(b):
 f=zipfile.ZipFile(io.BytesIO(b))
 return {k:f.read(k) for k in f.namelist()}
def put(p,b):
 p.parent.mkdir(exist_ok=True)
 if p.exists():assert p.read_bytes()==b,p
 else:
  with p.open('xb') as w:w.write(b)
raw=(B/'FILES.tsv').read_bytes()
assert sha(raw)=='67caa4a0f5cf95b4bd426c15bab0459e03794a97afd8c7630348b30786b7bf0a'
m=index(raw); old={}
for n,h in m.items():
 k=Path(n).name
 old[k]=(B/k).read_bytes()
 assert sha(old[k])==h
z='bound24_r2.zip'
zb=(R/z).read_bytes()
assert sha(zb)==sys.argv[1] and len(zb)<1048576
prev=contents(old[z]);now=contents(zb)
assert prev.keys()==now.keys() and len(now)==22
assert {k:sha(b) for k,b in now.items()}==json.loads((R/'bindings.json').read_bytes())['members']
assert prev['PLAN.tsv'].replace(b'HP07-a03',b'HP07-a04')==now['PLAN.tsv']
for n,h in index(now['pins.tsv']).items():assert sha(now[n.replace('\\','/')])==h,n
for d in json.loads(now['projection.json'])['modules'].values():assert sha(now[d['path']])==d['sha256']
pins={sha(old[z]):sha(zb),**{sha(prev[k]):sha(v) for k,v in now.items()}}
def update(b):
 s=b.decode().replace('HP07-a03','HP07-a04').replace('HP07_A03','HP07_A04').replace('HP07a03','HP07a04').replace('pair1303_a03','pair1303_a04')
 for a,h in pins.items():
  if a!=h:s=s.replace(a,h).replace(a[:16],h[:16])
 return s.encode()
new={z:zb}
for k in ['OWNER_HP24.txt','PC_OFF_241.txt']+[k+'.py' for k in 'registry24 prepare24_split split24 host24_r2 accept24_split load24 event241_r2 origin_inputs24 custody24 registrar24 coordinator24 supply25 quota26 hp25 disk26'.split()]:
 b=old[k]
 new[k]=update(b) if k.endswith('.py') else b
 pins[sha(b)]=sha(new[k])
assert old.keys()==new.keys()
for k,b in new.items():
 if k.endswith('.py'):
  assert update(old[k])==b,k
  compile(b,k,'exec')
assert len(new['registrar24.py'])==2884
L=D/'hp29'
rows='';diff=''
for n,h in m.items():
 k=Path(n).name
 b=new[k]
 put(L/k,b)
 rows+=sha(b)+'\t'+update(n.encode()).decode()+'\n'
 if k.endswith('.py'):diff+=''.join(difflib.unified_diff(old[k].decode().splitlines(True),b.decode().splitlines(True),fromfile='a/'+k,tofile='b/'+k))
for k,b in [('FILES.tsv',rows.encode()),('delta.diff',diff.encode())]:
 put(L/k,b);print(k,sha(b))
for k in ('parent29.py','receive29.py','schedule29.py','verify_order29.py','one29.src'):
 b=update((D.parent/'a03'/k).read_bytes())
 if k=='parent29.py':
  v='    '+(D/'previous.inc').read_text().strip()+'\n'
  v=v.replace('\n    ', '\n    ')
  i=b.index(b'    uid=o[')
  b=b[:i]+v.encode()+b[i:]
  b=b.replace(b'44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da',b'991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada')
  assert b.count(b"HP07-a03.coord")==1 and b.count(b"HP07-a02.coord")==1
  b=b.replace(b"    o=json.loads(raw['offer29.json'])",b"    need(sha(raw['clearance'])==d['clearance'] and d['clearance_from']<=time.time_ns()<=d['clearance_by'])\n    need(d['handback']=='a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1')\n    o=json.loads(raw['offer29.json'])")
 if k=='verify_order29.py':b=b.replace(b'cl1329_keyan10/a03',b'cl1329_keyan10/a04').replace(b'cl1329_hp_origin/a03',b'cl1329_hp_origin/a04')
 if k.endswith('.py'):compile(b,k,'exec')
 put(D/k,b);print(k,sha(b))
