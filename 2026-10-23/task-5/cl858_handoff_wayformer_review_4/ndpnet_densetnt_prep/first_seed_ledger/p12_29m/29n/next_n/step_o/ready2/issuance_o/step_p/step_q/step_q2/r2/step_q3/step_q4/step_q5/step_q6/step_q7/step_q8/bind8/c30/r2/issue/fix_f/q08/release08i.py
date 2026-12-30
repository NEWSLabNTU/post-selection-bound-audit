from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

T=q.T
dest=D/'release'
loc=json.loads((q.W.parent/'local8.json').read_bytes())
main=json.loads((q.W/'ordinary30a.json').read_bytes())
inv={**loc,**main}
newbill=q.get(D/'SOFTWARE08.tsv','c162c3c8447008a85d561a4fc1f5de10ae5012b6930e60db0b0fe94a87d2e5f0')
oldZ=load(T/inv['Z'][0],read('Z'))
bundle=oldZ.package(T)
newpins={h(bill):h(newbill)}
dirs={}
def put(k,p,data,extra=False):
    p.parent.mkdir(exist_ok=True,parents=True)
    ph=save(p,data)
    if p.suffix=='.py':compile(data,p.name,'exec')
    if not extra:
        (loc if k in loc else main)[k]=[p.relative_to(T).as_posix(),ph]
    dirs[k]=p
def rep(raw):
    for x,y in newpins.items():raw=raw.replace(x.encode(),y.encode())
    return raw
def update(k,p,raw,out,extra=False):
    newpins[h(raw)]=h(out)
    if raw!=out:
        print('update',k,len(raw),len(out))
    put(k,p,out,extra)
def ordinary(k,p,custom=None):
    raw=read(k)
    update(k,p,raw,rep(raw) if custom is None else custom(rep(raw)))
def wire(d):return (json.dumps(d,sort_keys=True,indent=2)+'\n').encode()
for text in newbill.decode().splitlines():
    lane,kind,n,pin=text.split('\t')
    if lane!='software':continue
    k=Path(n).name
    key=a[k][1]
    if key!=pin:
        now=q.get(D/'rev'/k,pin)
        newpins[key]=pin
        if k=='owner_bridge.py':put('bridge',dest/k,now)
        if k=='load_n2.py':put('loader',dest/k,now)
put('bill',dest/'SOFTWARE.tsv',newbill)
# Keep all source-relative software checks. The two old admin receipts remain at their original location.
Q=dest/'step_o/ready2/issuance_o/step_p/step_q'
L=(T/inv['legacy'][0]).parents[1]
assert L==(T/inv['landing'][0]).parents[1]
levels=list(Q.parents[3].parents).index(L)
ordinary('A',Q/'assemble.py',lambda b:b.replace(b'L=D.parents[3]',('L=D.parents[%d]'%levels).encode()))
ordinary('keeper',Q/'keeper_n.py')
ordinary('issuer',Q/'step_q2/issuer_joint.py')
sp=(T/inv['bill'][0]).with_name('software.py')
sw=q.get(sp,'cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82')
update('sw',dest/'step_o/preflight/software.py',sw,rep(sw),True)
for file in ['join2.py','kit_o.py','client_q.py','events_p.py','parent_inproc.py','parent_q.py','control_q2.py','live_q2.py']:
    key={'join2.py':'J','kit_o.py':'K'}.get(file,file)
    raw=bundle[file]
    update(key,dest/'support'/'parent'/file,raw,rep(raw),key not in inv)
ordinary('M',Q/'step_q2/control_joint.py')
outer=q.get((T/inv['M'][0]).with_name('outer.py'),'1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69')
update('outer',dest/'support'/'outer.py',outer,rep(outer),True)
def rep_paths(b):
    for n,(rel,pin) in oldZ.BUNDLE.items():
        assert b.count(rel.encode())==1
        b=b.replace(rel.encode(),(dest/'support'/'parent'/n).relative_to(T).as_posix().encode())
    return b
ordinary('Z',dest/'side/deploy_q2.py',rep_paths)
ordinary('W',dest/'side/worker_q3.py')
ordinary('S',dest/'side/service_q3.py')
ordinary('phase',dest/'phase.py',lambda b:b.replace(b"TARGET=BASE/'support_q3'",b"TARGET=BASE/'P12_ND_29Q08'/'support_q3'"))
ordinary('side',dest/'side4.py',lambda b:b.replace(b"SIDE=BASE/'side_q4'",b"SIDE=BASE/'P12_ND_29Q08'/'side_q4'"))
ordinary('issue',dest/'nd_issue_30i.py')
for k,p in dirs.items():
    src=p.read_bytes()
    assert not any(x.encode() in src for x,y in newpins.items() if x!=y),k
print('local',save(dest/'local08.json',wire(loc)))
print('programs',save(dest/'ordinary08.json',wire(main)))
out=load(dirs['outer'],dirs['outer'].read_bytes())
for n,k in [('kit','K'),('join','J'),('software','sw')]:
    assert out.PARTS[n]==dirs[k].read_bytes()
    out.unpack(n)
A,M,S,Y,F,Z,I,J,K=[load(dirs[k],dirs[k].read_bytes()) for k in ('A','M','S','side','phase','Z','issue','J','K')]
assert A.L==L and (A.D.parent/'owner_bridge.py')==dirs['bridge'] and M.D==dirs['sw'].parent
assert set(K.slots(newbill).values())==J.shape(newbill,read('table'))[0]
assert K.originals(dirs['loader'].read_bytes())==load(T/inv['K'][0],read('K')).originals(read('loader'))
I.check(S=S,M=M,A=A,J=J,K=K,Z=Z)
assert S.GUARD==h(read('W')) and S.BILL==h(newbill) and S.DEPLOY==h(dirs['Z'].read_bytes())
assert S.ALLOWED_ENV==load(T/inv['S'][0],read('S')).ALLOWED_ENV
assert dirs['W'].read_bytes()==read('W') and dirs['S'].read_bytes()==rep(read('S'))
side=Y.verify(dest/'side')
files=Z.package(T)
assert F.verify(Z,dest/'support')==F.image(Z,files,dirs['outer'].read_bytes())
live=Z.load_live(dest/'support'/'parent',Z.BUNDLE[Z.LIVE][1])
assert live.RT_PIN==newpins[a['runtime_n.py'][1]] and live.BILL_PIN==h(newbill)
assert M.ASM==h(dirs['A'].read_bytes()) and M.PARENT==h(files['parent_q.py'])
assert I.PINS['outer']==F.OPIN==h(dirs['outer'].read_bytes())
assert Y.SIDE.parent==F.TARGET.parent
for k,raw,pin in [('J',read('J'),h(dirs['J'].read_bytes())),('bill',bill,K.BILL),('rt',a['runtime_n.py'][2],live.RT_PIN)]:
    assert h(raw)!=pin
print('software pin consistency, original pair constants and immutable guard verified')
