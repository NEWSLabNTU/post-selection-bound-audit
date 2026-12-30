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

# Only dispatches explicitly within this office's one-level scope.
# Keep only assignment and recipient cues. No underlying reports or logs.
old=D/'records/handover_new28.txt'
seen=read(old,'324153bdb7a1b7116e18c18daeccdd46d018c71148955e69565a82ec33737a7d')
def cues(key,lines):
    for i,s in enumerate(lines,1):
        if s.strip().startswith(chr(96)*3+'claims'):break
        if not (i==1 or re.search(r'审批|批准|科研|保管|接收|签收|委托|交班|出具|移交|交给|转交|汇交|交统筹|交主线|交回|交付|拿到|原岗|接手|派给|受托|回报|递交|回我|转发|转来|核发|持件|接续|回传|另目录|旁目录|接件|AutoBot|接收者|交予|由谁|原主表|主管|CLAUDE CODE|courier|custod|owner|recipient|handover',s,re.I)):continue
        if re.search(r'受限|restricted|sealed|private|heldout|密钥|Dense|trace.cuts|[0-9][.][0-9]|取值|研究数|/home/|/mnt/|禁传|不得传|机密',s,re.I):continue
        text=re.sub(r'\S*[\\/]\S+|[a-fA-F0-9]{9,}','[ref]',s)
        print('administrative cue',key,i,text[:320])
for k,name in enumerate(["ORDER_OWNER_RECEIPT_T1_20261222_r2.md","ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md","ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md","ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md","ORDER_TONGCHOU_B01_LISTING_20261226.md"],3305):
    ck('named administrative order '+str(k),'name cl1329_keyan11 '+name in seen,True)
    p=T/'cl1329_keyan11'/name
    ck('regular in own top level '+str(k),p.is_file() and p.resolve()==p,True)
    raw=p.read_bytes()
    print('PIN',k,str(p.relative_to(T)),'|',hashlib.sha256(raw).hexdigest())
    cues(k,raw.decode('utf-8-sig').splitlines())
for k in (3117,3118):
    t=cite(k)
    print('prelaunch administrative cover only',k)
    cues(k,t[:10])
    for i,s in enumerate(t,1):
        if s.startswith(chr(96)*3+'claims'):break
        if i>10 and re.search('保管人|独立签收|持件人|移交给|接收人|托管人|转交给|原保管',s):
            print('prelaunch role term',k,i,re.findall('保管人|独立签收|持件人|移交给|接收人|托管人|转交给|原保管',s))
order=cite(3186)
print('reply line 5 roles',re.findall('科研（11）|主线总表|统筹|负责人|接收人|保管人|独立签收|移交给|正式交接|登记人',order[4]))
# Only admin references already contained in the index. Does it point to an issuer or a dispatch?
index=json.loads('\n'.join(cite(3029)))
ab=index['AutoBot']
print('AB administrative keys only',sorted(ab['20261006']))
for name,rec in sorted(ab.items()):
    print('AB issuer keys',name,[k for k in rec if re.search('issuer|owner|custod|sender|receiv|accept|hando|receipt|author',k,re.I)])
    print('AB dispatch references',name,sorted({x for v in rec.values() if isinstance(v,str) for x in re.findall(r'\b(?:ORDER|HANDOFF|DISPATCH|REPORT|RECEIPT|COVER|AUTHORIZATION|RELEASE|DELIVERY)[_A-Za-z0-9-]*\.md\b',v,re.I)}))
print('AB manifest pointer is digest only',bool(re.fullmatch('[0-9a-f]{64}',index['AB_manifest_reference'])))
print('No previous launch, payload, mixed record or actual holder object requested.')
