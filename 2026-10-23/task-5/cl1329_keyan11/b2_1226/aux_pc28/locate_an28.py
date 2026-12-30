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

import re
R=T/'cl1329_keyan11'
Q=T/'cl436_womd_reader_implementation'
omit=re.compile(r'(?i)private|results?|raw|restricted|\.old|outputs?|trace.cut|held|donor|sealed|truth|data|label|holdout|forecast|logs?|records?|history|dense|sensitive|backup|refus|reject|旧拒|封存|受限|私有|拒件|逐窗|数据|混存|预测')
topic=re.compile(r'(?i)noise|zero|t3|幅|十窗|ten|strict|k2|check10|womd|b[123]|speed|resp|dyn|ndp|hand|sched|batch|layer|deep|strat|transfer|range|table|sign|cl13|keyan|coord|follow|supp|task|deliver|extend|second|decomp|统筹|验收|交接|摘要|分档|补量|实验')

def pick(d,dirs=False):
    ck('designated '+d.name,d.resolve()==d,True)
    out=[]
    for p in sorted(d.iterdir()):
        s=p.name
        if omit.search(s) or re.search('^CLAIMS_|^STOP_|error|refuse|rejected|failed|hold_|return_|cache|^tmp|^scratch|^fix|staging|^bad|^replay|^test|^mt[0-9]+',s,re.I):continue
        if p.suffix.lower()=='.md' or (p.suffix.lower() in ('.txt','.py') and re.search('SCHEDUL|OWNER|HAND|COVER|MEMO|README|REVIEW|PROTOCOL|DISPATCH|DELEG|INDEX|order|sign|noise|zero|strict|ten[_0-9]|check10|tenwindow|t3|k2',s,re.I)) or (dirs and not p.suffix and not re.search('^(deliv|private|exec|files|data|out|store|old|payload|read|raw|result|manifests|snap|run|artifact|test|logs|temp|reports|bundle|res|origin|object|local|backup|archiv|monitor|numbers|sealed|reject|values|artifact|blobs|matrix|records|tsv|tables|csv|prod|response|images|abc|dt)$',s,re.I)):
            out.append(s)
    print('public names',d.relative_to(T),' '.join(out))

def admin(k,p,h=None):
    if h is None:
        ck('office '+str(k),p.is_file() and p.resolve()==p,True)
        b=p.read_bytes()
        h=hashlib.sha256(b).hexdigest()
        t=b.decode('utf-8-sig').splitlines()
    else: t=read(p,h)
    print('PIN',k,p.relative_to(T),'|',h)
    return t
def lines(k,t,pattern):
    for i,s in enumerate(t,1):
        if s.startswith(chr(96)*3+'claims'):break
        if any(x in s for x in (' | sha | ',' | line | ',' | exec | ')) or re.search(r'/home/|/mnt/|restricted|密钥|禁传|保护件|受限|私表|旧拒|heldout|[\\/](?:private|ssh_log|records)|trace.cuts|密表|[0-9][.][0-9]|领域外|[−+-]\d+\s*mm',s,re.I): continue
        if '|' in s and re.search(r'\|\s*[+-]?\d+[,.]?\d*\s*\|',s):continue
        if re.search(pattern,s,re.I):
            z=re.sub(r'\S*[\\/]\S+|\d{4,}|[a-f0-9]{9,}','[ref]',s)
            print(k,i,z[:220])

for d in (Q/'k31_cl1027/nd',Q/'k31_cl1027/cl1330_ndp',Q/'k31_cl1027/cl1330_ndp_t1_pc',R/'ndp243/tables2',R/'ndp243/fourwin',R/'ndp_s5_port/src'):
    pick(d,True)
for d in (R,Q):
    print('additional public names',d.name,' '.join(p.name for p in sorted(d.iterdir()) if p.suffix.lower()=='.md' and not p.name.startswith(('CLAIMS_','STOP_','REFUSE_')) and not omit.search(p.name) and not topic.search(p.name)))
doc=read(A/'ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md','1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba')
for s in doc:
    if s.startswith('C167 | sha | '):
        _,_,p,h=s.split(' | ')
        ck('AN 167',T/p[3:],R/'TABLES243_SECTION_KEYAN11_20261220.md')
        text=admin(167,T/p[3:],h)
        lines(167,text,'^#|零幅|十窗|严格|K2|T3|噪声|签发|验收|正幅|偏移|入口')
        for l in text:
            if l.startswith('C') and ' | ' in l:
                a=l.split(' | ')
                if len(a)>2 and not omit.search(a[2]) and a[2].lower().endswith(('.md','.py')):
                    print('admin index only',a[0],Path(a[2]).name)
for i,fn in enumerate(('ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md','ORDER_TONGCHOU_B2_BATCH2_20261226.md','ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md','ORDER_TONGCHOU_DEEPEN_FOLLOWUP_V4_20261225.md'),3410):
    lines(i,admin(i,R/fn),'^#|批|响应|动态|速度|交付|补量|分档|NDPNet|其他格')
print('Static only, no payload or session opened.')
