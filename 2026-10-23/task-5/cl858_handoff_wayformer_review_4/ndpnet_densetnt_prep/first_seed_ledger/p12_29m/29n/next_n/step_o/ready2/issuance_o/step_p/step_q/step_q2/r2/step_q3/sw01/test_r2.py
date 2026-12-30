from pathlib import Path
import types,hashlib,difflib
O=Path(__file__).resolve().parent
D=O.parent
T=D.parents[13]
K=T/'cl_mainline_coord_resume_20261226/takeover'
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(x):return hashlib.sha256(x).hexdigest()
def get(p,s):
    raw=p.read_bytes()
    eq(p.name,h(raw),s)
    return raw
get(O/'PLAN_R2.txt','5674192caa3b1b44a8f98f08750c73a3e662d08b2696aee69e277218749a0218')
old=get(D/'support_bind.py','d405e04d236f620754ef6a8a545c3f109189e5ddb6ae578361d974c2d1d26336')
new=get(D/'support_bind_r2.py','c411fa53085c27407e95f756e0844ffdf42f9dca2ae9916b09cd1f6cd6e0209f')
ps=get(D/'dispatch3.ps1','401ecb1f8f086271b933dd11d5452a2b6bcda1098216a31b4f5b4c0d28255ab3')
nps=get(D/'dispatch3_r2.ps1','1fdbb5b4512f5c6c7f37940e62d46245c8a525cac8aa1ed71aea45f75a0072a6')
eq('binder changes',new.replace(b'unique([(',b'unique((').replace(b',x)])',b',x))').replace(b'dispatch3_r2.ps1',b'dispatch3.ps1')==old,True)
eq('entry changes',nps.replace(h(new).encode(),h(old).encode()).replace(b'support_bind_r2.py',b'support_bind.py')==ps,True)
with (O/'records/repair.diff').open('x',encoding='utf8',newline='') as f:
    for a,b,n in [(old,new,'binder'),(ps,nps,'entry')]:
        f.writelines(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),n,n+'_r2'))
B=types.ModuleType('offline')
B.__file__=str(D/'support_bind_r2.py')
exec(compile(new,B.__file__,'exec'),vars(B))
x=get(K/'ND_SUPPORT8_ONCE_29Q.md','cbb66798d1b2191199200cd17e4153c4167322ee62ea3a2a4de7d6de0870317f').decode('utf8')
B.A=O/'records/fixture'
B.A.mkdir()
text=x.replace('dispatch3.ps1','dispatch3_r2.ps1').replace(h(ps),h(nps)).replace(h(old),h(new)).replace('support_bind.py','support_bind_r2.py')
def case(k,s,want):
    raw=('OFFLINE FIXTURE ONLY\n'+s).encode()
    name=k+'.md'
    ack=('commit_gate v6 on OFFLINE FIXTURE\ndraft sha256 after fill: '+h(raw)+'\nRESULT: PASS\n').encode()
    with (B.A/name).open('xb') as f:f.write(raw)
    with (B.A/('CLAIMS_'+k+'.txt')).open('xb') as f:f.write(ack)
    try:y=B.check_order(name,h(raw),h(ack),D/'support_only.sh')
    except ValueError as e:y=str(e)
    eq(k,y,want)
case('valid',text,1798557900)
for cid in ('C7601','C7602'):
    line,=[l for l in text.splitlines() if l.startswith(cid+' | ')]
    case('duplicate_'+cid,text.replace(line,line+'\n'+line),'support-hold')
case('stale_entry',text.replace(h(nps),h(ps)),'support-hold')
print('RESULT: PASS')
