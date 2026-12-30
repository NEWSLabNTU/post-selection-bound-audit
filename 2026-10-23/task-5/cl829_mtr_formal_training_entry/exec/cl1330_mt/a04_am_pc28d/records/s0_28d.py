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
doc,claims=pins
receipt(desk/claims,pins[claims],pins[doc])
lines=bound(desk/doc,pins[doc])
for i,line in enumerate(lines,1):
    if line.strip().startswith(chr(96)*3+'claims'):break
    if not line.strip():continue
    if re.match(r'^\s*[-*#\d. 　]*([A-Z]{1,3}\d?|[^\s]{0,7})[\s　:：]*(?:DenseTNT|AutoBot|NDPNet|Wayformer)',line,re.I) and not re.search(r'MTR|AM\b',line):continue
    out('order',i,line)
for i,line in enumerate(lines,1):
    fields=line.split(' | ')
    if len(fields)>=3 and re.fullmatch(r'C\d+',fields[0]):
        out('reference',i,fields[0],fields[1],fields[2].replace(chr(92),'/').split('/')[-1] if fields[1]=='sha' else 'other')
end()
