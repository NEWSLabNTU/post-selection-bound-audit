"""PC assembly only. Read the prior pins, never import the candidate."""
import ast,difflib,hashlib,io,json,zipfile
from pathlib import Path
B=Path(__file__).resolve().parent
D=B.parent
T=D.parent
Y=T/'cl1326_keyan10'/'coordB2'
def need(ok):
    if not ok:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p,h):
    data=p.read_bytes()
    need(sha(data)==h)
    return data
def put(name,data):
    p=B/name
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('xb') as f:need(f.write(data)==len(data))
    need(p.read_bytes()==data)
    print(name,sha(data))
def only(data,old,new):
    need(data.count(old)==1)
    return data.replace(old,new)
def wire(d):return (json.dumps(d,sort_keys=True,separators=(',',':'))+'\n').encode()
old=json.loads(load(D/'LAYOUT.json','5a9f9fa9ef1a27560c9ae33d6f918a7b16fe50c87a9cc8c26f476d61ae8d5a52'))
load(Y/'launch.template','ab637944f1bfb405dea66ab74a27edf38f06dbd2bf23414adb133822581e05a8')
src={k:load((T/'cl1326_keyan10'/'coord' if k=='registrar.py' else D if k in ('bridge26.py','contract26.py') else D/'stage')/k,h) for k,h in old.items()}
files=src.copy()
files['registrar.py']=load(Y/'registrar.py','1375239251ad69f46c737d8c14913f51ba7986bea56dd7b7730f826132c3e613')
draft=load(D/'B/bridge26.py','38d6872dce8a6061b1ae42e7bba0088dadfcc0f3c59526fdde56a0fdd825923a')
draft=only(draft,b"    need({p.name for p in m.STATE.iterdir()}=={'READY'})\n",b'')
files['bridge26.py']=only(draft,b"display('='+target+':')",b"display(target+':')")
files['server26.py']=load(D/'B/stage/server26.py','f1c5506db5947d703bdf2be9191e86103b95fe88de49f27eaf1fabd1b8ddb773')
msg=load(D/'B/receipt26.src','f6ddfcffc3c26b2484d50896a796d2d5fae7354c7e712e556dd139ebe643b1b5')
pins={k:sha(b) for k,b in files.items()}
need(len(files)==10 and {k for k in pins if pins[k]!=old[k]}=={'bridge26.py','server26.py','registrar.py'})
need(pins['contract26.py']=='d1695885e979b8b357967c54382e61224e0a809c3e08cd8ea421a16bbde83381')
msg=only(msg,b'@LAYOUT@',sha(wire(pins)).encode())
for token in (b'@FINAL@',b'@ORDER@',b'@DECISION@'):need(msg.count(token)==1)
ast.parse(msg.split(b"<<'WF_ADMIN_ONLY'\n")[1].split(b'\nWF_ADMIN_ONLY')[0].replace(b'@FINAL@',b'False'))
for k,b in files.items():
    if k.endswith('.py'):ast.parse(b,k)
diff=[]
for k in ('registrar.py','bridge26.py','server26.py','receipt26.src'):
    prev=src[k] if k in src else load(D/k,'d1e281ffb5b26fa763b32c963a01b268442051f47599db4fb33dd2b7200671da')
    new=files.get(k,msg)
    diff.extend(difflib.unified_diff(prev.decode().splitlines(True),new.decode().splitlines(True),'A/'+k,'B2/'+k))
files['LAYOUT.json']=wire(pins)
a=load(D/'COLD26.sh','893068bbd4eb592b5da4f1f9cbaff560b5aad60bbcccd0dddc4f196cd2ffe177')
prefix,body=a.split(b'RAW = {',1)
tail=body[body.index(b'DIR = os.O_DIRECTORY'):]
prefix=only(prefix,b"NAME = 'WF_COORD26'",b"NAME = 'WF_COORD26B'")
raw={k:(sha(v),v.hex()) for k,v in sorted(files.items())}
script=prefix+b'RAW = '+repr(raw).encode()+b'\n'+tail
ast.parse(script.split(b"<<'COORD_ONLY'\n")[1].split(b'\nCOORD_ONLY')[0])
out=io.BytesIO()
with zipfile.ZipFile(out,'w') as z:
    for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v)
for k,v in sorted(files.items()):put(k,v)
put('receipt26.src',msg)
put('changes.diff',''.join(diff).encode())
put('WF26B.zip',out.getvalue())
put('COLD26B.sh',script)
items=[B/n for n in sorted(files)]+[B/k for k in ('receipt26.src','changes.diff','WF26B.zip','COLD26B.sh','package26B.py')]
items.extend([Y/'registrar.py',Y/'launch.template',D/'LAYOUT.json',D/'diag26/READ_ONLY26.sh'])
items.extend(T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)/f for n in (9741,9742,9743) for f in ('stdout.txt','meta.json'))
put('REVIEW.sha256',''.join(sha(p.read_bytes())+'  '+p.relative_to(T).as_posix()+'\n' for p in items).encode())
