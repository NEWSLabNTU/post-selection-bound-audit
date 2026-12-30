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

d,r,o,a=header()
c=manifest(d)
ck('17 references',len(c),17)
for n,(kind,path,h) in c.items():
    rows=[t for t in r if t.startswith('C'+str(n)+' '+kind+' ')]
    ck('C%d receipt'%n,len(rows)==1 and rows[0].endswith('expected '+h+' | observed '+h+' | MATCH'),True)
b={n:pinned('C%d'%n,loc(v[1]),v[2]) for n,v in c.items() if n not in (80,3079)}
ck('owner binding',c[3079][2],owner_hash)
ck('engineering authority binding',c[80][2],'4dc5c17e70a0470d47ef1c649508d2012c2c484194002c22851cf72e276455f4')
ck('independent release withdrawn','旧实发单终止' in d and c[52][2]=='bde4f8bbbb8ec46ac2babda38cdc2e4dc73535cdc47a2b9532cc278ae8421a26',True)
ck('same operator session',json.loads(b[59])['thread'],'01a2747b-aabd-7103-94aa-b78314d8e14e')
ck('held','未占号' in json.loads(b[59])['report'],True)
old=manifest(b[52].decode('utf8'))
private=desk.parent
pm=pinned('previous list',private/'DENSE_ACK28_ACCESS.md','cdd9782f60f410f25b4a792e49927e27b28d397402e407bc16f7f21107e5004c')
pr=pinned('previous receipt',private/'CLAIMS_DENSE_ACK28_ACCESS.txt','63199ca1432e35bbd4192899d799ae12565f44e237932da437e41c18bd33e0eb').decode('utf8').splitlines()
ck('private accepted',pr[-1],'RESULT: PASS')
ck('linked',pr[1],'draft sha256 after fill: '+sha(pm))
p=manifest(pm.decode('utf8'))
ck('extent',len(p),20)
for n in (1925,3232,3233,3234,3263):
    ck('C%d prior exec'%n,p[n]==old[n] and p[n][0]=='exec',True)
    if n!=3263:ck('C%d current pin'%n,c[n][1:]==p[n][1:],True)
ck('original request named',loc(p[3263][1])==work/'ACK28_once.sh',True)
ck('original request commitment',p[3263][2],b[3246].decode().splitlines()[7].split()[-1])
ck('original wrapper',p[1925][2],'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
ck('relative log',b"HERE = pathlib.Path(__file__).resolve().parent" in b[1925] and b"LOG = HERE / 'ssh_log'" in b[1925],True)
ck('relative receiver',b"here=self.w.parent/'ssh_log'" in b[3234] and b'wrapper.is_relative_to(home)' in b[3234],True)
ck('no fixed path in caller or verifier',all(b'phase_b' not in b[n] and b'cl131_post_seed2_tools' not in b[n] for n in (3232,3233,3234)),True)
for n in (1925,3232,3233,3234):
    ck('index refs '+str(n),b[n].count(b'index.jsonl'),int(n==1925))
for t in ('spent','out','local','err','status'):
    ck('unused '+t,os.path.lexists(work/'records'/('ACK28.'+t)),False)
print('ADMIN release 17 full pins matched. Prior 5 pins linked. Caller supports a byte-identical instance. Old dispatch retired and no local claim.')
