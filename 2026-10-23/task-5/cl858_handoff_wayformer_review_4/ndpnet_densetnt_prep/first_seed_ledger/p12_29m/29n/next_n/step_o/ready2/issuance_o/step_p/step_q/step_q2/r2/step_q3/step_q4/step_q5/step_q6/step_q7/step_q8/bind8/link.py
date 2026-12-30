from pathlib import Path
import difflib
from hashlib import sha256
D=Path(__file__).resolve().parent
def h(s):return sha256(s.encode()).hexdigest()
def src(n,p):
    s=(D/n).read_bytes().decode()
    assert h(s)==p
    return s
def edit(s,a,b):
    assert s.count(a)==1
    return s.replace(a,b)
def add(n,a,b):
    with (D/n).open('xb') as f:f.write(b.encode())
    differences.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'before',n))
    return h(b)
differences=[]
v=src('binding.txt','0664ff9aeb393822419bef5a6f077fdebbe515b0edc813ff4cd6da97c0248ca7')
v=v[:v.index('    for p in dict.fromkeys')]+"""    need(observer not in channels)
    # The independent observer's own grant must specify its actual rights.
    for p in channels[:2]:
        for mode in ['READ','WRITE']:
            yield mode+' | 241 | '+p
    yield 'WRITE | 241 | '+channels[-1]
"""
v=edit(v,'Add observer and account channels','Add account channels')
j=src('join30a.py','de76bbe3c0107ae5e53ad2c032e359a36ceb9a42a4ab90866caae85c7c4228ba')
p=src('pack30a.py','d4efaf8cbb6b4dbf4b9640a0c7d6a5de837ccdf9d60fc1b72d6868bc0984c2fe')
s=src('dispatch30a.ps1','defbe6c81779268e519a347824c47347c76239508e50314053e62ae73f7631c2')
new=edit(j,'    I.authorize(grant,J.REQUEST,epoch,now)',"""    # This process does not open POSIX paths. Keep the live issuer intact on 241.
    need(set(grant)==set(I.FIELDS) and grant['request_sha']==J.REQUEST==I.REQUEST
         and grant['purpose']=='P12-NDPNet-F0-29' and grant['epoch']==epoch)
    need(J.absolute(grant['reference']) and J.absolute(grant['landing']) and grant['reference']!=grant['landing'])
    need(tuple(J.ROLES)==tuple(I.ROLES) and set(grant['files'])==set(grant['proofs'])==set(J.ROLES))
    start,end=grant['confirmed_row'][3:]
    used=grant['admitted_ns']
    need(all(type(t) is int for t in (start,end,used,now,grant['valid_from_ns'],grant['valid_until_ns']))
         and grant['valid_from_ns']<=used and start<=used<end and used<=now
         and used+86400*10**9<=grant['valid_until_ns'] and now<min(grant['valid_until_ns'],used+86400*10**9))""")
join=add('join_live.py',j,new+'\n'+v)
binder=add('pack_live.py',p,edit(edit(edit(p,h(j),join),'join30a.py','join_live.py'),'dispatch30a.ps1','dispatch_live.ps1'))
entry=add('dispatch_live.ps1',s,edit(edit(s,h(p),binder),'pack30a.py','pack_live.py'))
with (D/'link.diff').open('xb') as f:f.write(''.join(differences).encode())
print('NDP_CONTROL_ONCE | P12_ND_29Q06 | P12_ND_29Q_AUDIT06 | 1 | 241 | 172800 | 1798598370 | 1798619400 | '+' | '.join([entry,binder,'bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e','33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672',join]))
