from pathlib import Path
import hashlib,json,difflib
D=Path(__file__).resolve().parent
T=D.parents[5].parents[19]
N=D.parent/'q09'
O=N/'candidate_30J'
C=D/'c'
def h(b):return hashlib.sha256(b).hexdigest()
def get(p,pin):
    b=p.read_bytes()
    assert p.resolve(strict=True)==p and p.stat().st_nlink==1 and h(b)==pin
    return b
def wire(x):return (json.dumps(x,indent=2,sort_keys=True)+'\n').encode()
reg='b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1'
q=json.loads(get(T/'cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q10_30L_register.json',reg))
assert q['admitted_ns']==1798610943111245000 and q['cpu']==23 and q['row'][:3]==['NDPNet',86400,32<<30] and q['expires_ns']==1798705800000000000
pins=dict(r.split() for r in get(O/'manifest.txt','4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030').decode().splitlines())
base={n:get(O/n,x) for n,x in pins.items()}
ip0='a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2'
mp0='b4f34a29c98af5eee15eb6ec04ed623fe79e903ebc7624b5f2be309be9af3aae'
im=json.loads(base['image09.json'])
local=json.loads(get(D.parent/'fixed/local08.json',ip0))
main=json.loads(get(O/'ordinary09.json',mp0))
prior='ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0'
new='f977bc47f7a378cbcb7c84bc60ad502a71e245fd78fad95f3166e6c418971534'
assert local['S'][1]==im['side/service_q3.py'][1]==prior
outputs={}
delta=[]
def add(n,b,old=None):
    if isinstance(b,str):b=b.encode()
    if n.endswith('.py'):compile(b,n,'exec')
    if old is not None:delta.extend(difflib.unified_diff(old.decode().splitlines(True),b.decode().splitlines(True),'old/'+n,n))
    assert n not in outputs
    outputs[n]=b
    return [(C/n).relative_to(T).as_posix(),h(b)]
def gen(s):
    return s.replace('29Q09','29Q10').replace('AUDIT09','AUDIT10').replace('ND09_','ND10_').replace('E30J','E30L').replace('_30J_register','_30L_register').replace('FOREGROUND_09','FOREGROUND_10').replace('09.','10.').replace('bind09','bind10').replace('proposed09','proposed10')
def one(s,a,b):
    assert s.count(a)==1,a[:10]
    return s.replace(a,b)
for k,f in [('S','service_q3.py'),('W','worker_q3.py'),('Z','deploy_q2.py')]:
    key='side/'+f
    old=get(T/im[key][0],im[key][1])
    assert local[k][1]==h(old)
    b=get(N/'list_k/service_q3.py',new) if k=='S' else old
    pair=add(key,b,old if k=='S' else None)
    if k=='S':local[k]=im[key]=pair
for k,n in [('issue','issue_l.py'),('side','side4.py'),('phase','phase.py')]:
    assert im[k]==main[k]
    b=get(T/im[k][0],im[k][1])
    s=b.decode()
    if k!='issue':s=one(s,'P12_ND_29Q09','P12_ND_29Q10')
    if k!='phase':s=one(s,prior,new)
    im[k]=main[k]=add(n,s,b)
lp=add('local10.json',wire(local))[1]
mp=add('ordinary10.json',wire(main))[1]
ip=add('image10.json',wire(im),base['image09.json'])[1]
j0=base['join09.py']
j=gen(j0.decode()).replace("d=HERE.parents[1]/'fixed'","d=HERE").replace("d/'local08.json'","d/'local10.json'").replace("Y.verify(HERE.parents[1]/'fixed/side')","Y.verify(HERE/'side')")
for old,v in [(mp0,mp),(ip0,lp),('dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d',reg),('1798608376774082700',str(q['admitted_ns']))]:j=one(j,old,v)
jp=add('join10.py',j,j0)[1]
fg=base['foreground09.py']
fp=add('foreground10.py',gen(fg.decode()),fg)[1]
p0=base['pack09.py']
p=gen(p0.decode())
for k,v in [('join09.py',jp),('image09.json',ip),('foreground09.py',fp)]:p=one(p,pins[k],v)
pp=add('pack10.py',p,p0)[1]
d0=base['dispatch09.ps1']
add('dispatch10.ps1',one(gen(d0.decode()),pins['pack09.py'],pp),d0)
add('manifest.txt',''.join(gen(n)+' '+h(outputs[gen(n)])+'\n' for n in pins))
add('revision.diff',''.join(delta))
C.mkdir()
(C/'side').mkdir()
for n,b in outputs.items():
    with (C/n).open('xb') as f:assert f.write(b)==len(b)
    assert get(C/n,h(b))==b
print('manifest.txt',h(outputs['manifest.txt']))
print(outputs['manifest.txt'].decode())
print('registered without debit. S length',len(outputs['side/service_q3.py']))
