from pathlib import Path
import difflib
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parent
def h(b):return sha256(b).hexdigest()
def src(n,pin):
    b=(W/n).read_bytes()
    assert h(b)==pin
    return b.decode()
def once(s,a,b):
    assert s.count(a)==1
    return s.replace(a,b)
def emit(n,content):
    b=content.encode()
    with n.open('xb') as f:f.write(b)
    assert n.read_bytes()==b
    return h(b)
def delta(a,b,n):
    t=n.replace('_live','_live_e')
    diff=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),n,t))
    emit(D/(n+'.diff'),diff)
    return emit(W/t,b)
p=src('pack_live.py','32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8')
s=src('dispatch_live.ps1','3ed76479768457a047efe04f386ee0d2edd9fb08b4c30b2b70901f4a858bf533')
body="""PUBLIC_REFS=('C8236','C8235','C8237','C8238','C8234')
PRIVATE_REFS=('C31','C32','C33','C34','C35','C36')
def cited_fields(text,key,refs):
    lines=[s for s in text if s.lstrip().startswith(key)]
    need(len(lines)==1 and lines[0].startswith(key+' | '))
    suffix=' '+''.join('['+k+']' for k in refs)
    need(lines[0].endswith(suffix))
    row=lines[0][:-len(suffix)].split(' | ')
    need(len(row)>=len(refs) and row[0]==key)
    for tag,digest in zip(refs,row[-len(refs):]):
        need(re.fullmatch('[0-9a-f]{64}',digest))
        claims=[s for s in text if s.split('|',1)[0].strip()==tag]
        need(len(claims)==1)
        claim=[v.strip() for v in claims[0].split('|')]
        need(len(claim)==4 and claim[1] in ('sha','exec') and claim[2] and claim[3]==digest)
    return row
"""
v=once(p,'def order(md,ack,now,pins):',body+'def order(md,ack,now,pins):')
v=once(v,"row,=[x.split(' | ') for x in text if x.startswith(PREFIX[0])]","row=cited_fields(text,PREFIX[0],PUBLIC_REFS)")
v=once(v,"links,=[s.split(' | ') for s in access.decode('utf-8-sig').splitlines() if s.startswith('ND06_PRIVATE')]","links=cited_fields(access.decode('utf-8-sig').splitlines(),'ND06_PRIVATE',PRIVATE_REFS)")
v=once(v,"HERE/'dispatch_live.ps1'","HERE/'dispatch_live_e.ps1'")
binder=delta(p,v,'pack_live.py')
v=once(once(s,"'pack_live.py'","'pack_live_e.py'"),h(p.encode()),binder)
entry=delta(s,v,'dispatch_live.ps1')
row=(W/'records/link.txt').read_text(encoding='utf-8-sig').strip().split(' | ')
assert len(row)==13 and row[8:10]==[h(s.encode()),h(p.encode())]
row[8:10]=entry,binder
print(' | '.join(row)+' [C8236][C8235][C8237][C8238][C8234]')
