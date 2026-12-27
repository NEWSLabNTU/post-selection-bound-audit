from pathlib import Path
import sys,zipfile,hashlib,json,io,difflib
D=Path(__file__).resolve().parent
B=D.parent/'hp29'
R=Path('cl1329_hp_origin/a02')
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
assert sha(raw)=='8df213de9cb2d8476f538312df868bf8b6db9735b1b305616fb46e92d625d7df'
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
assert prev['PLAN.tsv'].replace(b'HP07-a01',b'HP07-a02')==now['PLAN.tsv']
for n,h in index(now['pins.tsv']).items():assert sha(now[n.replace('\\','/')])==h,n
for d in json.loads(now['projection.json'])['modules'].values():assert sha(now[d['path']])==d['sha256']
pins={sha(old[z]):sha(zb),**{sha(prev[k]):sha(v) for k,v in now.items()}}
def update(b):
 s=b.decode().replace('HP07-a01','HP07-a02').replace('HP07_A01','HP07_A02').replace('HP07a01','HP07a02').replace('pair1303','pair1303_a02')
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
 b=update((D.parent/k).read_bytes())
 if k=='parent29.py':
  v="""    prior=BASE/'HP07-a01.coord'
    private(prior)
    read(prior/'P','403cfc555a1c2846cf6b3a627cd65a61568000905f09b435816145b153690ab1')
    read(prior/'PA','821eaaae4364584365720ecb8a72bd00749adf401637c6250defb74db55ae432')
    read(BASE/'HP07-a01.slot24','01ade0b7277152ee553cdf62048df002d7c32688a292f256003cb71e44466f3a')
    need(set(os.listdir(prior))=={'P','PA'})
    need(not os.path.lexists(BASE/'pair1303'/'HP07-a01'))
    need(not os.path.lexists(BASE/'pair1303'/'HP07-a01.bound'))
    need(sha(Path('/usr/bin/unshare').read_bytes())=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
"""
  b=b.replace(b'def fresh(o):\n',b'def fresh(o):\n'+v.encode())
  b=b.replace(b"    o=json.loads(raw['offer29.json'])",b"    need(d['successor']==sha(raw['OWNER.txt'])=='"+sha((D/'OWNER.txt').read_bytes()).encode()+b"')\n    o=json.loads(raw['offer29.json'])")
 if k=='verify_order29.py':b=b.replace(b"Path('cl1329_keyan10')",b"Path('cl1329_keyan10/a02')").replace(b"Path('cl1329_hp_origin')",b"Path('cl1329_hp_origin/a02')")
 if k.endswith('.py'):compile(b,k,'exec')
 put(D/k,b);print(k,sha(b))
