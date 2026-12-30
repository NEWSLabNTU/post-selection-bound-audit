from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[14]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def pair(p,q):
    text=q.read_text(encoding='utf-8-sig').splitlines()
    eq(q.name,text[-1],'RESULT: PASS')
    eq('filled',text[1],'draft sha256 after fill: '+h(p.read_bytes()))
def ref(p,i):
    r,=[l for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    _,_,name,pin=r.split(' | ')
    x=T/name[3:]
    read(x,pin)
    print(r)
    return x
import types,sys,json,ast,zlib
def module(name,p,raw):
    m=types.ModuleType(name)
    m.__file__=str(p)
    exec(compile(raw,str(p),'exec',dont_inherit=True),vars(m))
    return m
def output(name,b):
    with (D/name).open('xb') as f:f.write(b)
    eq(name,h((D/name).read_bytes()),h(b))
    print('size',name,len(b))
z=D/'records/zero4.txt'
read(z,'0a8433664f1683843f41249feeb83bdcccea41505a0d43029e9621d0fd9ccf48')
eq('zero',z.read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
side=read(D/'side4.py','dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0')
Y=module('side4',D/'side4.py',side)
def reject(k,reason,fn):
    try:fn()
    except ValueError as e:v=str(e)
    else:v='accepted'
    eq(k,v,reason)
orig=ref(z,7909).read_bytes()
files={p.name:p.read_bytes() for p in (ref(z,7619),ref(z,7620),D.parent/'deploy_q2.py')}
Y.exact(files)
head=orig.split(b'\n',7)
launch=b'\n'.join(head[:7]).replace(b'ND_SUPPORT_ONLY_29Q',b'ND_SIDE_ONLY_29Q4')+b'\n'
guard=orig[orig.index(b'# C6430 above'):orig.index(b'    decode=lambda')]
payload=side+b'\nimport sys\n'+guard+b"""    data={k:zlib.decompress(bytes.fromhex(v)) for k,v in BLOB.items()}
    exact(data)
    for _ in range(2):
        fs=os.statvfs(BASE)
        charge,objects=cost(data,max(4096,fs.f_frsize))
        capacity(fs.f_bavail*fs.f_frsize,fs.f_favail,charge,objects,
            resource.getrlimit(resource.RLIMIT_FSIZE)[0],resource.getrlimit(resource.RLIMIT_NOFILE)[0],
            max(map(len,data.values())))
    result=place(BASE,data)
    print(json.dumps(dict(state='SIDE_READ_BACK',files=result,bytes=sum(map(len,data.values())),
                       time_ns=time.time_ns()),sort_keys=True,separators=(',',':')),flush=True)
HOME=BASE.parent
BLOB="""+repr({k:zlib.compress(v,9).hex() for k,v in files.items()}).encode()+b"""
try:main()
except BaseException as e:
    print('HOLD',type(e).__name__,flush=True)
    raise SystemExit(1)
"""
compile(payload,'side_script','exec')
req=launch+payload+b'ND_SIDE_ONLY_29Q4\n'
w=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
wrapper=module('ssh_log',w,read(w,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'))
eq('static deny',wrapper.DENY.search(req.decode()) is None,True)
eq('static removal',wrapper.RM.findall(req.decode()),[])
env=module('offline',D/'derive.py',payload.split(b'\ntry:main()')[0])
decoded={k:zlib.decompress(bytes.fromhex(v)) for k,v in env.BLOB.items()}
eq('exact payload',decoded==files,True)
base=D/'records/local'
base.mkdir(mode=0o700)
ack=env.place(base,decoded)
eq('installed',ack,Y.PINS)
eq('readback',Y.verify(base/Y.SIDE.name)==files,True)
reject('occupied','occupied',lambda:Y.place(base,files))
reject('bad worker','pin',lambda:Y.exact(dict(files,**{'worker_q3.py':files['worker_q3.py']+b'!'})))
reject('wrong receipt','receipt',lambda:Y.service(base/Y.SIDE.name,{}))
print('raw bytes',sum(map(len,files.values())),'4096 cost',Y.cost(files,4096))
output('side_only.sh',req)
output('side_expected.json',(json.dumps(Y.PINS,sort_keys=True,separators=(',',':'))+'\n').encode())
print('RESULT: PASS')
