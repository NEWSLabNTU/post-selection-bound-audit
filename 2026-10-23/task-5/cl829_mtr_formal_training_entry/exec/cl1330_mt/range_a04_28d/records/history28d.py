from pathlib import Path
import sys,hashlib,re,json,traceback
from datetime import datetime,timezone,timedelta
src=Path(__file__).resolve()
rec=src.parent
base=rec.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
desk=root/'cl_mainline_coord_resume_20261226/takeover'
mt=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
record=(rec/(src.stem+'.txt')).open('x',encoding='utf-8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=record)
def out(*x):print(*x,file=record,flush=True)
def sha(data):return hashlib.sha256(data).hexdigest()
def check(key,observed,expected):
    out(key,'observed',observed,'expected',expected)
    if observed!=expected:raise SystemExit(2)
def bound(f,h):
    check(f.name+' present',f.is_file(),True)
    data=f.read_bytes()
    check(f.name+' digest',sha(data),h)
    return data.decode('utf-8-sig').splitlines()
def receipt(f,h,docsha):
    v=bound(f,h)
    check(f.name+' last',v[-1] if v else None,'RESULT: PASS')
    selected=[line for line in v if re.search(r'(?<![a-f0-9])'+docsha+r'(?![a-f0-9])',line,re.I)]
    check(f.name+' binds dispatch',bool(selected),True)
    for line in selected:out('receipt field',re.sub(r'(?:[A-Z]:[\\/]|/home/|/mnt/)\S+','[path]',line,re.I)[:200])
def end():check('script after',sha(src.read_bytes()),sys.argv[1])
check('script before',sha(src.read_bytes()),sys.argv[1])
out('PC Taipei',datetime.now(timezone(timedelta(hours=8))).isoformat())
pins={"DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md":"d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c","CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt":"5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"}
doc=next(iter(pins))
def refs():
    r={}
    for row in bound(desk/doc,pins[doc]):
        m=row.split(' | ')
        if len(m)==4 and m[1]=='sha' and m[2].startswith('T5'+chr(92)):
            r[m[0]]=(root/m[2][3:].replace(chr(92),'/'), m[3])
    return r
ref=refs()

for k in ('C570','C571','C572','C173','C174','C206','C213','C27','C1800'):
    out('named source',k,ref[k][0].relative_to(root).as_posix())
receipt(*ref['C571'],ref['C570'][1])
hist=bound(*ref['C570'])
ans=bound(*ref['C572'])
for n,t in enumerate(hist,1):
    if t.startswith(chr(96)*3+'claims'):break
    if t.strip():out('C570',n,re.sub(r'(?:[a-zA-Z]:[\\/]|/home/|/mnt/|T5[\\/])[^ ]+','[path]',t)[:760])
for n,t in enumerate(ans,1):
    if re.search('历史|动态|模型|留出|锚点|候选|范围|检查|评测|A04|开发|WOMD|同意|自车|可换|速度|波动',t,re.I):
        out('C572',n,re.sub(r'[a-f0-9-]{18,}|(?:[a-zA-Z]:[\\/]|/home/|/mnt/|T5[\\/])[^ ]+','[omitted]',t)[:1100])
for k in ('C173','C174','C206','C213'):
    out('credit',k,'prior binding name',ref[k][0].name,'no prior work rerun')
end()
