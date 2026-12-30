"""Text only: dispatch and named development handoff, own PC donor software. No result access."""
from pathlib import Path
import hashlib,re,json
d=Path(__file__).resolve().parent
t=Path.cwd()
def check(k,a,b):
    print(k,'expected',a,'observed',b,file=o,flush=True)
    if type(b)!=type(a) or a!=b:raise SystemExit(2)
def get(path,h=''):
    raw=path.read_bytes()
    observed=hashlib.sha256(raw).hexdigest()
    if h:check(path.name,h,observed)
    else:print('background program',path.relative_to(t),observed,file=o)
    return raw.decode('utf8')
with (d/'records/custody5.txt').open('x',encoding='utf8',newline='\n') as o:
    p=t/'cl_mainline_coord_resume_20261226/takeover'
    q='CUSTODY_AND_ROOT_CONTINUE_20261228'
    h='20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b'
    order=get(p/(q+'.md'),h)
    claim=get(p/('CLAIMS_'+q+'.txt'),'8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce').splitlines()
    check('draft','draft sha256 after fill: '+h,claim[1])
    check('last','RESULT: PASS',claim[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',order,re.M)
    check('cross-record text only',len(rows),sum(claim.count(f'{k} sha {t/path} expected {pin} | observed {pin} | MATCH')==1 for k,path,pin in rows))
    sel={k:(t/path,pin) for k,path,pin in rows}
    contents={k:get(*sel[k]) for k in ['C3082','C3146','C3147','C3148','C3187']}
    check('decision',True,any('5／7' in x['source']['question'] and x['source']['answer']=='只准查已有汇总' for x in json.loads(contents['C3082'])))
    ack=contents['C3147'].splitlines()
    check('C3147 end','RESULT: PASS',ack[-1])
    check('C3147 binds report','draft sha256 after fill: '+sel['C3146'][1],ack[1])
    for i in (13,15,17,21):print('C3146',i,contents['C3146'].splitlines()[i-1],file=o)
    request=json.loads(contents['C3148'])
    check('only two status inquiries',['B4_PAIRED_DIFFERENCE','B4_SAME_FIRST'],sorted(request['allowlist']))
    for k in ('objects','operational_order','request_authority'):check('request '+k,None,request[k])
    nd=t/'cl1328_wf_origin/nuplan_donor_pc22'
    names=['donor','donor_r2','donor_r3','donor_r4','donor_r5','check_r2','check_r3','check_r5',
           'calibration_v1/check_daily','calibration_v1/check_three','calibration_v1/daily3','calibration_v1/three']
    for name in names:
        text=get(nd/(name+'.py'))
        print(name,'header',text.splitlines()[0][:140],file=o)
        hits=[i for i,s in enumerate(text.splitlines(),1) if re.search(
           r'(?i)\b(?:CL1010|CL1015|B4_SAME_FIRST|B4_PAIRED_DIFFERENCE|B4)\b|开发集|签收|持件|custodian|same_first',s)]
        print(name,'possible administrative pointers (line numbers, not evidence of custody)',hits,file=o)
    print('No unfilled request called. Original CL1010/CL1015 handoff names not inferred. No private content.',file=o)
