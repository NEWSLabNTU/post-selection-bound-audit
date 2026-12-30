from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_ACK28_01_INDEPENDENT_AM'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='bde4f8bbbb8ec46ac2babda38cdc2e4dc73535cdc47a2b9532cc278ae8421a26'
claims_hash='569dd598a3a619ed4f5cbc710bb6f4c4e86ef86c12af6d6c493a386edfa763fc'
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
    a=pinned('prior admin',evidence,admin_hash).decode('utf-8-sig')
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
def validate():
    d,r,o,a=header()
    j=json.loads(o)
    ck('authority thread',j['thread'],'01a278fd-4f4d-72d1-9018-7cd1f5bd5826')
    ck('authority message',j['message'],'01a2b889-85d1-78d3-92c8-b8cbab3f3711')
    ck('owner response',j['source']['answer'],'同意，限缺项各一次')
    ck('original holder','DenseTNT 只由原保管人办' in j['source']['question'],True)
    ex=(1925,3232,3233,3234,3263)
    names=manifest(d)
    ck('declared',len(names),25)
    ck('scope exec',sorted(n for n in names if names[n][0]=='exec'),list(ex))
    ck('authority ID',names[3079][2],owner_hash)
    ck('attestation',names[3326][2],admin_hash)
    ck('user task and custody',all(s in d for s in ('DENSE241_ACK28_01','DenseTNT-CL1330-T1-a01','独占时段','无撤回','不得变更原权限')),True)
    ck('original order',names[3088][2],'31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd')
    ck('exact request',names[3263][2],'72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628')
    ck('prior order and request in release',names[3088][2] in d and names[3263][2] in d,True)
    ck('approved wrapper',names[1925][2],'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    privacy=desk.parent
    privdoc=pinned('private list',privacy/'DENSE_ACK28_ACCESS.md','cdd9782f60f410f25b4a792e49927e27b28d397402e407bc16f7f21107e5004c')
    privreceipt=pinned('private receipt',privacy/'CLAIMS_DENSE_ACK28_ACCESS.txt','63199ca1432e35bbd4192899d799ae12565f44e237932da437e41c18bd33e0eb').decode('utf-8-sig').splitlines()
    ck('internal linkage',privreceipt[1],'draft sha256 after fill: '+sha(privdoc))
    ck('internal decision',privreceipt[-1],'RESULT: PASS')
    pd=privdoc.decode('utf8')
    priv=manifest(pd)
    ck('private references',len(priv),20)
    ck('private access entries',len(pd.split(chr(96)*3+'access\n',1)[1].split(chr(96)*3,1)[0].splitlines()),82)
    ck('shared approval',priv[4501],names[3288])
    ck('shared approval receipt',priv[4502],names[3289])
    direct={}
    for n,(kind,file,h) in names.items():
        rows=[l for l in r if l.startswith('C'+str(n)+' '+kind+' ')]
        ck('C%d claim'%n,len(rows)==1 and rows[0].endswith('expected '+h+' | observed '+h+' | MATCH'),True)
        if n in priv:ck('C%d shared identity'%n,priv[n]==names[n],True)
        if n in (40,41,42,43):continue
        if n in (3079,3326):continue
        direct[n]=pinned('C%d'%n,loc(file),h)
    ck('direct incl owner, attestation',len(direct)+2,21)
    ck('five private executable pins',{n for n,v in priv.items() if v[0]=='exec'}==set(ex),True)
    for doc,site in ((pd,'private'),(d,'release')):
        runs={(s.split('|')[1].strip(),s.split('|')[2].split('#')[0].strip()) for s in doc.splitlines() if s.startswith('RUN ')}
        ck(site+' five RUN authorities',runs=={('241' if n==3263 else 'pc',names[n][1]) for n in ex},True)
    ck('request bytes',len(direct[3263]),4982)
    ck('candidate binding',direct[3246].decode('utf-8-sig').splitlines()[7].split()[-1],sha(direct[3263]))
    ck('request in original custody',loc(names[3263][1])==work/'ACK28_once.sh',True)
    ck('C3379 same wrapper',any(l.startswith('C3 | sha | ') and l.split(' | ')[2:]==list(names[1925][1:]) for l in direct[3379].decode('utf-8-sig').splitlines()),True)
    ck('unchanged T1 reference',b'DenseTNT-CL1330-T1-a01' in direct[3233],True)
    for leaf in ('spent','local','out','err','status'):
        ck('prior '+leaf,os.path.lexists(work/'records'/('ACK28.'+leaf)),False)
    return names,direct
names,direct=validate()
print('ADMIN matched 25 references incl 21 direct; private list and five programs matched; no prior claim marker; C3379 applies')
