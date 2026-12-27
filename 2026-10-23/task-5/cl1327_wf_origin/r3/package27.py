"""PC static packaging. Run once in a fresh copy of the PC inputs. No launch or SSH."""
import sys,ast,io,zipfile,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
for name,h in [('origin27.py','265960df8f398c316bafe853c05c9a1e9e2e3d7644fd0db19d2ce9adf517180d'),('receipt27.py','c3aa7e1e03db8f82f27c8a2e6852ae5330fc0b6bda5d1ff0d1d09d6faadbc43a')]:
    if hashlib.sha256((base/name).read_bytes()).hexdigest()!=h:raise ValueError(name)
sys.path.insert(0,str(base))
from origin27 import D,T,C,CPU,OLD,EV,DEC,OWNER,CLAIMS,load,put,one,need,wire,sha,original,delta,json
from receipt27 import adapt
Y=T/'cl1327_keyan10/coord'
reg,regpin,template,tpin=sys.argv[1:]
need(Path(reg).resolve()==Y/'registrar_r3.py' and Path(template).resolve()==Y/'launch_r3.template')
need(regpin=='06416aa1e0beff8d98920bb3aa8fc23e77caddc204eb158227b70df8ae16bab8')
need(tpin=='c79a5c628339a4235f96b32b284d6d6e34472d3b95017bd0bad0e99189798e14')
J=T/'cl_mainline_next_after1326_20261218/NEXT_KEYAN10_AFTER_CL1326_r2.md'
V=J.with_name('CLAIMS_'+J.stem+'.txt')
load(J,OWNER)
need(b'RESULT: PASS' in load(V,CLAIMS))
src=original()
pins9=json.loads(load(D/'PARTIAL9.json','613aa997893cea3479fc4c26782dd335443cf4f86d2f2d254cb750bd5a05f754'))
files={k:load(D/k,v) for k,v in pins9.items()}
files['registrar.py']=load(Path(reg),regpin)
load(Path(template),tpin)
need(set(files)==set(src)-{'receipt26.src','control24.py'})
need({n for n in files if files[n]!=src[n]}=={'registrar.py','server26.py','bridge26.py'})
for k,v in files.items():
    if k.endswith('.py'):ast.parse(v,k)
files['LAYOUT.json']=wire({k:sha(v) for k,v in files.items()})
layout=sha(files['LAYOUT.json'])
r=adapt(src['receipt26.src'].decode(),layout,OLD,EV,DEC).encode()
for token in (b'@ORDER@',b'@FINAL@',b'@DECISION@'):need(r.count(token)==1)
ast.parse(r.split(b"<<'WF_ADMIN_ONLY'\n")[1].split(b'\nWF_ADMIN_ONLY')[0].replace(b'@FINAL@',b'False'))
ctl=one(load(D/'control24.src','2e24e082348e572fb5a688a029227ef0be508fbb87cde3529b70de724ff77a11'),b'@LAYOUT27@',layout.encode())
ast.parse(ctl)
a=load(C/'COLD26C.sh','4ec3d9c56c6e3ca866da2964ba023db917e81d9d716a81176d55626a22beb93e')
pre,body=a.split(b'RAW = {',1)
pre=one(pre,b"NAME = 'WF_COORD26C'",b"NAME = 'WF_COORD27R'")
tail=one(body[body.index(b'DIR = os.O_DIRECTORY'):],b'WF26 COLD_CODE_ONLY',b'WF27 COLD_CODE_ONLY')
raw={k:(sha(v),v.hex()) for k,v in sorted(files.items())}
script=pre+b'RAW = '+repr(raw).encode()+b'\n'+tail
ast.parse(script.split(b"<<'COORD_ONLY'\n")[1].split(b'\nCOORD_ONLY')[0])
z=io.BytesIO()
with zipfile.ZipFile(z,'w') as out:
    for k,v in sorted(files.items()):out.writestr(zipfile.ZipInfo(k),v)
targets=dict(files,**{'control24.py':ctl,'receipt26.src':r})
prior=D.parent
oldpins=json.loads(load(prior/'LAYOUT.json','196fee9021c41768f3f60a48a03d65ad3ff1a4939fff1516f8a492364b8df8eb'))
prev={k:load(prior/k,v) for k,v in oldpins.items()}
prev['LAYOUT.json']=(prior/'LAYOUT.json').read_bytes()
prev['receipt26.src']=load(prior/'receipt26.src','96fa7f844ef724ac87c605ec392ccbda2341c93134f2ecc13f135786e4a718d3')
prev['control24.py']=load(prior/'control24.py','340886eaa9e72f485c343c6049de40afd5def160f1c3866eb36562afc0a683ec')
need({k for k in targets if targets[k]!=prev[k]}=={'bridge26.py','registrar.py','receipt26.src','control24.py','LAYOUT.json'})
for k in ('bridge26.py','receipt26.src','control24.py'):
    need(targets[k]==prev[k].replace(b"WF_COORD27'",b"WF_COORD27R'").replace(sha(prev['LAYOUT.json']).encode(),layout.encode()))
oldtemplate=load(Y/'launch.template','5ec223ba6d75eac73a75c66ada6fdc739d4967ed56f74edf58a73cd8f85bedda')
need(load(Path(template),tpin)==one(oldtemplate,b"WF_COORD27'",b"WF_COORD27R'"))
diff=''.join(delta(prev[k],v,k) for k,v in targets.items() if prev[k]!=v)
diff+=delta(oldtemplate,load(Path(template),tpin),'launch.template')
diff=diff.replace('--- C2/','--- 27/').replace('+++ 27/','+++ r3/').encode()
for n in ('registrar.py','LAYOUT.json','receipt26.src','control24.py'):put(D/n,targets[n])
put(D/'changes.diff',diff)
put(D/'WF27.zip',z.getvalue())
put(D/'COLD27.sh',script)
items=[D/k for k in sorted(targets)]+[D/k for k in ('changes.diff','WF27.zip','COLD27.sh','package27.py','origin27.py','receipt27.py','PARTIAL9.json','control24.src','READ_C2_ONCE.sh')]
items+=[Path(reg).resolve(),Path(template).resolve(),J,V,C/'LAYOUT.json',C/'receipt26.src',CPU]
items+=[T/'cl131_post_seed2_tools/phase_b/ssh_log/9754_10.4.42.241'/k for k in ('stdout.txt','meta.json')]
items.extend([D.parent/'REVIEW.sha256',Y/'launch.template'])
put(D/'REVIEW.sha256',''.join(sha(p.read_bytes())+'  '+p.relative_to(T).as_posix()+'\n' for p in items).encode())
