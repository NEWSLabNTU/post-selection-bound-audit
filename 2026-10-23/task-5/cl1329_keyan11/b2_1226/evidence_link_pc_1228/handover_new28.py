from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'CUSTODY_AND_ROOT_CONTINUE_20261228.md','20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b','8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce')

import re,json
def refs(lines):
    out={}
    for s in lines:
        z=s.split(' | ')
        if len(z)==4 and z[1]=='sha' and z[2].startswith('T5\\') and re.fullmatch('C[0-9]+',z[0]):
            out[int(z[0][1:])]=(T/z[2][3:],z[3])
    return out
m=refs(doc)
def cite(k,r=m):
    p,h=r[k]
    print('PIN',k,str(p.relative_to(T)),'|',h)
    return read(p,h)

def project(s):
    s=re.sub(r'(?:[a-zA-Z]:)?(?:[^\s，。；]+[\\/])+[^\s，。；]+','[location]',s)
    return re.sub(r'[a-f0-9]{12,}|[0-9]+[.][0-9]+','[token]',s)[:450]
for k in (3184,3185,3186):
    t=cite(k)
    for i,l in enumerate(t,1):
        if l.startswith(chr(96)*3+'claims'):break
        if re.search('受限|sealed|private|heldout|密钥|Dense|trace.cuts|[0-9][.][0-9]|取值|研究数',l,re.I):continue
        if l.strip():print(k,i,project(l))
    for l in t:
        if l.startswith('C') and ' | ' in l:
            parts=l.split(' | ')
            if len(parts)>=3 and re.search(r'ORDER|HANDOVER|HANDOFF|CLEARANCE|AUTHOR|DISPATCH|RECEIPT|TRANSMIT|DELEG|RELEASE|ACCEPT|REPORT|SIGN|TRANSFER',parts[2],re.I) and not re.search(r'private|restricted|held|donor|secret|sealed|Dense|trace.cut',parts[2],re.I):
                print(k,parts[0],'reference only',Path(parts[2]).name)
R=T/'cl1329_keyan11'
for d in (R,R/'ndp_t1',R/'ndp_t1_prelaunch'):
    print('one level administrative names only',d.name)
    ck('scope '+d.name,d.resolve()==d,True)
    for p in sorted(d.iterdir()):
        if re.search('donor|restricted|held|label|seal|truth|private|secret|sensitive|dense|trace.cut|mixed|result|value|payload|summary|quantit|scenario|metric|ledger|holdout',p.name,re.I):continue
        if re.match('CLAIMS_',p.name):continue
        if re.search('T1|ORDER|HANDOVER|HANDOFF|TRANSFER|CLEARANCE|AUTHOR|DISPATCH|RECEIPT|TRANSMIT|DELEG|RELEASE|ACCEPT|REPORT|SIGN|REJOIN|AUTO|WOMD|BATCH|APPROV|EXECUTE|ARCHIVE|CUSTOD|TAKEOVER|ENTRUST|RECEIV|OWNER|PASS|交接|移交|授权|保管',p.name,re.I):
            if p.suffix.lower() in ('','.md','.txt'):print('name',d.name,p.name)
idx=json.loads('\n'.join(cite(3029)))
for tag,s in [('manifest_reference',idx['AB_manifest_reference']),('missing',idx['AutoBot']['20261006']['missing'])]:
    print('existing administrative pointer only',tag,project(s))
for k in (3117,3118):
    print('prelaunch pointer',k,m[k][0].name)
for k in (2817,2819,2824,3142,3143,3144,3145):
    print('previously handled; no new comparison',k,m[k][0].name)
print('One level filtered directory names. No new work on historical start or reservation.')
