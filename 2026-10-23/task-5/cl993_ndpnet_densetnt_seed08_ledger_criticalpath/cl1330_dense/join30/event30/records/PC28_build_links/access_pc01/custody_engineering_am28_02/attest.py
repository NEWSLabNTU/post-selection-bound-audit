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

ref=desk.parent/'custody_engineering_am28_01'
report=pinned('private list',desk/'PRIVATE_EXEC_B.md','3d5c94ece4aa4bd21b96fb6e3a925c42c65073e90bf8779a77552f6faf740bca')
receipt=pinned('private receipt',desk/'CLAIMS_PRIVATE_EXEC_B.txt','36f69360f16748bf59367485f1dfcc3f50b43a7699935e25c847bda0dfdf42ce').decode('utf8').splitlines()
ck('accepted gate',receipt[-1],'RESULT: PASS')
ck('exact draft',receipt[1],'draft sha256 after fill: '+sha(report))
ck('clean gate','flags: 0' in receipt,True)
log=(rec/'verify_b.log').read_text(encoding='utf8').splitlines()
for s in ('tool rc=0','SUMMARY entries=120 refusals=0','SUMMARY bound=49 refusals=0','claims: 49 (deferred to executor: 0)','flags: 0','RESULT: PASS'):
    ck('verified '+s,s in log,True)
c=manifest(report.decode('utf8'))
ck('49',len(c),49)
ck('executables',sorted(k for k,v in c.items() if v[0]=='exec'),[3232,3233,3234,3263,5710,5711,5712])
ck('byte identity',c[1925][2],c[5710][2])
ck('no shared path',c[1925][1]!=c[5710][1],True)
ck('order',c[5720][2],mandate_hash)
ck('receipt',c[5721][2],claims_hash)
ck('earlier HOLD',(ref/'records/setup.post').read_text(encoding='utf-8').splitlines()[-1].endswith('Hold: new-parent'),True)
for k in ('step0','cause','static','setup_r2','fixture','bind_private'):
    ck(k,(rec/(k+'.post')).read_text(encoding='utf8').splitlines()[0],'script_plan_same=True rc=0')
observed=(rec/'fixture.post').read_text(encoding='utf8').splitlines()
for item in ('overbroad grant observed= not-private expected= not-private','omitted parent observed= new-parent expected= new-parent','negative no write observed= False expected= False','standin wrapper exit 0 observed, expected 0','single route observed= [\'mock\', \'local-child\'] expected= [\'mock\', \'local-child\']','outer and inner observed= (0, 0, True) expected= (0, 0, True)','same number blocked observed= index-present expected= index-present','permanent link observed= True expected= True','whole index observed= True expected= True','whole metadata observed= True expected= True'):
    ck('observed '+item,item in observed,True)
prior=pinned('earlier bindings',desk.parent/'DENSE_ACK28_ACCESS.md','cdd9782f60f410f25b4a792e49927e27b28d397402e407bc16f7f21107e5004c').decode('utf8')
p=manifest(prior)
for n in (3232,3233,3234,3263):ck('same C'+str(n),c[n]==p[n],True)
ck('C1925 -> C5710',p[1925][2]==c[5710][2],True)
ck('unchanged site', [l for l in report.decode('utf8').splitlines() if ' | 241 | ' in l]==[l for l in prior.splitlines() if ' | 241 | ' in l],True)
safe=['DENSE241_ACK28_01 | DenseTNT-CL1330-T1-a01 | DENSE_ACK28_PRIVATE_B | LOCAL ENGINEERING PASS | NO RELEASE',
      'Private instance A retired. First local HOLD retained. Corrected registration in an independent location before auxiliary file creation. No edit to the guard, original sources, permissions, shared index, or old objects.',
      'Original 5 roles: C5710 byte-identical C1925 sibling instance + original C3263 C3233 C3234 C3232. Additional custody controls C5711 and C5712. No additional station access.',
      'Internal gated list: 120 access entries; 49 references; 7 executable roles. Access and supersession refusals 0. v6 flags 0. No deferrals. Gate and handover digest passed.',
      'Internal gated document and receipt retained by the custodian. No private paths or object identifiers are exported. Coordinator can refer to this attestation and alias.',
      'Root-to-leaf handles and same identity recheck, owner-exclusive inherited permissions at private boundary and below. Ancestors outside the boundary retain original permissions. Reopen requires matching the private identity chain.',
      'Inert local fixture with real child and wrapper exits. No station command. Full request log including native newlines, both streams, metadata, local status and full index. Cross-reference reopened by identity.',
      'Domain tag + independent instance + authentic local wrapper number to be joined after a real receipt. No placeholder, shared number or second allowance.',
      'Next: original coordinator supplies a new authenticated release and matching receipt for this episode. Retired C52 cannot be reused. Custodian rechecks identity, unspent status, exclusivity, time, no withdrawal, code and original four lookup keys before the only call.',
      'Original order C3088, exact request C3263. No station action, real claim or business sequence allocated in this round. No conclusion about remote evidence.',
      'Public order SHA256 '+mandate_hash,'Public order receipt SHA256 '+claims_hash]
for n in (5710,5711,5712,5731,5732,5733,5734,5735):
    safe.append('C%d technical code or local fixture evidence SHA256 '%n+c[n][2])
safe.extend(observed[observed.index('overbroad grant observed= not-private expected= not-private'):][:3])
safe.extend(l for l in observed if l.startswith(('outer and inner observed','whole index observed','whole metadata observed','same number blocked observed','permanent link observed','standin wrapper exit 0')))
with (rec/'safe_admin.txt').open('xb') as f:f.write(('\n'.join(safe)+'\n').encode('ascii'))
print('ADMIN verified safe administrative extract; no release or claim.')
