"""PC static packaging. Run once in a fresh copy of the PC inputs. No launch or SSH."""
import sys,ast,io,zipfile,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
for name,h in [('origin27.py','5a31d231c2d6a05c00ba855a9842da252e672a1729333a9063f2e0d5256265a6'),('receipt27.py','a7c96c81bf9a83a57489c523017b9d131790a8b0e64f7fead38405159f94d6d6')]:
    if hashlib.sha256((base/name).read_bytes()).hexdigest()!=h:raise ValueError(name)
sys.path.insert(0,str(base))
from origin27 import D,T,C,CPU,OLD,EV,DEC,OWNER,CLAIMS,load,put,one,need,wire,sha,original,delta,json
from receipt27 import adapt
Y=T/'cl1327_keyan10/coord'
reg,regpin,template,tpin=sys.argv[1:]
need(Path(reg).resolve()==Y/'registrar_r2.py' and Path(template).resolve()==Y/'launch.template')
need(regpin=='22ddbf586cd25917644802b185209b71ab42c26d191e2488315d0d4c99014210')
need(tpin=='5ec223ba6d75eac73a75c66ada6fdc739d4967ed56f74edf58a73cd8f85bedda')
J=T/'cl_mainline_next_after1326_20261218/NEXT_KEYAN10_AFTER_CL1326_r2.md'
V=J.with_name('CLAIMS_'+J.stem+'.txt')
load(J,OWNER)
need(b'RESULT: PASS' in load(V,CLAIMS))
src=original()
pins9=json.loads(load(D/'PARTIAL9.json','84d33f27c2e67267b0a15a8142347872a41c03a87d1c4f9dd7e077967e65403d'))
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
ctl=one(load(D/'control24.src','97cd229c39407cf3dcbf350cbae325efaf23b06b6ab3dca1f4a653c41591eba2'),b'@LAYOUT27@',layout.encode())
ast.parse(ctl)
a=load(C/'COLD26C.sh','4ec3d9c56c6e3ca866da2964ba023db917e81d9d716a81176d55626a22beb93e')
pre,body=a.split(b'RAW = {',1)
pre=one(pre,b"NAME = 'WF_COORD26C'",b"NAME = 'WF_COORD27'")
tail=one(body[body.index(b'DIR = os.O_DIRECTORY'):],b'WF26 COLD_CODE_ONLY',b'WF27 COLD_CODE_ONLY')
raw={k:(sha(v),v.hex()) for k,v in sorted(files.items())}
script=pre+b'RAW = '+repr(raw).encode()+b'\n'+tail
ast.parse(script.split(b"<<'COORD_ONLY'\n")[1].split(b'\nCOORD_ONLY')[0])
z=io.BytesIO()
with zipfile.ZipFile(z,'w') as out:
    for k,v in sorted(files.items()):out.writestr(zipfile.ZipInfo(k),v)
targets=dict(files,**{'control24.py':ctl,'receipt26.src':r})
diff=''.join(delta(src[k],v,k) for k,v in targets.items() if k in src and src[k]!=v).encode()
for n in ('registrar.py','LAYOUT.json','receipt26.src','control24.py'):put(D/n,targets[n])
put(D/'changes.diff',diff)
put(D/'WF27.zip',z.getvalue())
put(D/'COLD27.sh',script)
items=[D/k for k in sorted(targets)]+[D/k for k in ('changes.diff','WF27.zip','COLD27.sh','package27.py','origin27.py','receipt27.py','PARTIAL9.json','control24.src','READ_C2_ONCE.sh')]
items+=[Path(reg).resolve(),Path(template).resolve(),J,V,C/'LAYOUT.json',C/'receipt26.src',CPU]
items+=[T/'cl131_post_seed2_tools/phase_b/ssh_log/9754_10.4.42.241'/k for k in ('stdout.txt','meta.json')]
put(D/'REVIEW.sha256',''.join(sha(p.read_bytes())+'  '+p.relative_to(T).as_posix()+'\n' for p in items).encode())
