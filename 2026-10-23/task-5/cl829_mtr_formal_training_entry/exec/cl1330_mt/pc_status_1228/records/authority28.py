from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and re.search(rx,l) and not re.search('private|sealed|^python |受限目录|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
items=["DISPATCH_MTR_SAME_SCOPE_R2_20261227","DISPATCH_SC_GIVEWAY_241_PC_20261227_r3","DISPATCH_MTR_SCG_RESUME_ONCE_20261227","DISPATCH_MTR_SPEED_CUSTODIAN_20261227","PREP_SPEED_SOURCE_PC_20261227_r2","SUPP_SPEED_SEGMENTS_PC_20261227","RECEIPT_JOINT_AND_POSTJOINT_PC_20261227","RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226","MTR_SPEED_ROUTE_PC_20261227"]
r0,r1,r3=refs(items[0]),refs(items[1]),refs(items[3])
for idx,codes in [(r0,'C1226 C1228'),(r1,'C1500 C1516'),(r3,'C560 C28 C337 C617 C680 C1200 C721 C820')]:
    for k in codes.split():
        v=admin(idx,k)
        if k in ('C1228','C1516','C560'):
            excerpts(k,v,r'同意|批准|授权|转交|原岗')
        elif k in ('C1226','C1500'):excerpts(k,v,r'^\s*(#|[123456789一二三四五]|[-*])|缺|口径|借|只给|清点|原生|仅|修正|上界')
        elif k in ('C28','C337'):excerpts(k,v,r'补位|四差|行|同窗|已批|合计|一批|许可')
        else:excerpts(k,v,r'需|缺|未|范围|依赖|覆盖|原批|补位|速度|后续|受托|批准|保留|核收|入口')
ck('after',sha(src.read_bytes()),sys.argv[1])
