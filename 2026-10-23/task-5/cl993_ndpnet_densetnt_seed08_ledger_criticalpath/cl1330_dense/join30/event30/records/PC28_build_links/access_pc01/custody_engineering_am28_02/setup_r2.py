from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_CUSTODY_ENGINEERING_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='3fd5e56620ec0c077bb74a15869ddff5327dc1a43b00f66895f6704fa48d8903'
claims_hash='1c6fc26b9c32c251b89a040951b1ec55e42a9a0067baf48fb03c337fb2821748'
owner_hash='9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb'
admin_hash='100300c7eaa6167fad7af02e15a66c65f893569e2e1c9e7da33a2b7a8cf54c8c'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(prop,obs,exp):
    print(prop,'observed=',obs,'expected=',exp,flush=True)
    if obs!=exp:
        print('ADMIN HOLD',prop,flush=True)
        raise SystemExit(2)
def pinned(prop,p,h):
    st=p.lstat()
    ck(prop+' identity',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck(prop+' bytes',sha(b),h)
    return b
def header():
    r=pinned('release receipt',claims,claims_hash).decode('utf-8-sig').splitlines()
    ck('result',r[-1],'RESULT: PASS')
    ck('receipt to release',r[1],'draft sha256 after fill: '+mandate_hash)
    d=pinned('release',mandate,mandate_hash).decode('utf-8-sig')
    o=pinned('owner scope',owner,owner_hash).decode('utf-8-sig')
    a=pinned('delegation',adm/'records/ENGINEERING_DELEGATION_AM28.json','4dc5c17e70a0470d47ef1c649508d2012c2c484194002c22851cf72e276455f4').decode('utf-8-sig')
    return d,r,o,a
def manifest(doc):
    d={}
    for l in doc.splitlines():
        if re.match(r'^C[0-9]+ \| (sha|exec) \| ',l):
            n,k,v,h=l.split(' | ')
            q=int(n[1:])
            ck('no duplicate '+n,q not in d,True)
            d[q]=(k,v,h)
    return d
def loc(s):
    p=base/Path(s).relative_to('T5')
    ck('relative reference',p.is_relative_to(base) and '..' not in p.parts,True)
    return p

import types,ast
def module(path,expected):
    body=pinned(path.name,path,expected)
    m=types.ModuleType(path.stem)
    m.__file__=str(path)
    exec(compile(body,str(path),'exec'),m.__dict__)
    return m
d,r,o,a=header()
c=manifest(d)
g=module(desk.parent/'custody_engineering_am28_01'/'custody28.py','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88')
src=pinned('C1925',loc(c[1925][1]),g.WRAPPER)
def program(n):return module(loc(c[n][1]),c[n][2])
def tag():return desk/'auditB'

ck('original program identity',sha(src),c[1925][2])
ck('no active reservation',os.path.lexists(work/'records'/'ACK28.spent'),False)
with g.Locked(work) as lock:
    lock.chain(desk)
    lock.chain(rec)
    lock.chain(work/'records')
    code=g.setup(lock,tag(),'DENSE_ACK28_PRIVATE_B',g.REQUEST,src)
    ck('byte-preserved',lock.read(tag()/'ssh_log.py',65536)==src,True)
    ck('no index',os.path.lexists(tag()/'ssh_log'/'index.jsonl'),False)
    ck('no permanent return',os.path.lexists(tag()/'link.json'),False)
    lock.put(rec/'initial.anchor',code.encode('ascii'))
with g.Locked(work) as lock:
    lock.chain(rec)
    code=lock.read(rec/'initial.anchor',64).decode('ascii')
    r=g.validate_domain(lock,tag(),'DENSE_ACK28_PRIVATE_B',g.REQUEST,code)
    ck('protected active domain',r['domain']=='DENSE_ACK28_PRIVATE_B' and r['wrapper']==g.WRAPPER,True)
    ck('receipt scope',r['tag']==g.TAG and r['order']==g.ORDER,True)
    ck('same root',r['source_chain']==[lock.ids[p] for p in (*reversed((tag()/'ssh_log').parents),tag()/'ssh_log',tag()/'ssh_log.py')],True)
print('ADMIN dedicated byte-identical wrapper and guarded empty log ready. Root-to-leaf handles checked and released. No index, number, receipt or live call.')
