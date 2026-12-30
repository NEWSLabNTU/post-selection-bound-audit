from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_PC_REGISTER_PARENT_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='e7b0c06764150996a7beb50645a71be3b55017aa53f45111a1fb5e9ef6ab5368'
claims_hash='8a5b9e7779c7f464a9865b3d27bbd0cad9b7c8afadfc5e999edf03222cf55806'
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

d,r,o,a=header()
c=manifest(d)
ck('count',len(c),10)
b={}
for n,(k,v,h) in c.items():
    rows=[t for t in r if t.startswith('C'+str(n)+' '+k+' ')]
    ck('receipt C'+str(n),len(rows)==1 and rows[0].endswith('expected '+h+' | observed '+h+' | MATCH'),True)
    b[n]=pinned('C%d'%n,loc(v),h)
ck('engineering order',c[82][2],'3fd5e56620ec0c077bb74a15869ddff5327dc1a43b00f66895f6704fa48d8903')
ck('engineering receipt',c[83][2],'1c6fc26b9c32c251b89a040951b1ec55e42a9a0067baf48fb03c337fb2821748')
ck('same operator',json.loads(b[84])['thread'],'01a2747b-aabd-7103-94aa-b78314d8e14e')
prior=desk.parent/'custody_engineering_am28_01'
s=pinned('setup',prior/'setup.py','c9139ccf90241afc9be68fed24742f0f523971afb3ebed024a7d530a3e944637').decode('utf-8').splitlines()
g=pinned('guard',prior/'custody28.py','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88').decode('utf-8').splitlines()
raw=(prior/'records/setup.post').read_text(encoding='utf8').splitlines()
for label,v in [('setup',s[66:77]),('guard',g[158:162]),('observed',raw[-12:])]:
    print(label,*v,sep='\n')
ck('first failure',raw[-1].endswith('Hold: new-parent'),True)
ck('original line',s[73].strip(),"lock.put(rec/'initial.anchor',code.encode('ascii'))")
ck('original check',g[159].strip(),"require(path.parent in self.state,'new-parent')")
ck('new parent previously registered',any('lock.chain(rec)' in l for l in s[66:73]),False)
ck('later and separate acquisition',s[75].strip(),'lock.chain(rec)')
ck('failed before creation',os.path.lexists(prior/'records/initial.anchor'),False)
ck('no active production marker',os.path.lexists(work/'records/ACK28.spent'),False)
ck('first instance index',os.path.lexists(prior/'auditA/ssh_log/index.jsonl'),False)
ck('first instance wrapper',sha((prior/'auditA/ssh_log.py').read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
ck('earlier wrapper matching', 'byte-preserved observed= True expected= True' in raw,True)
print('ADMIN first refusal localized to missing auxiliary parent in the first handle context. Prior bytes and refusal retained; 10 new pins checked.')
