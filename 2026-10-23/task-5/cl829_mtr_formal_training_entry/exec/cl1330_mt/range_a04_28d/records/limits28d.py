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

def public_text(tag,name,h):
    file=root/name
    check('source '+tag+' present',file.is_file(),True)
    raw=file.read_bytes()
    if h:check('source '+tag+' hash',sha(raw),h)
    else:out('source',tag,'observed',sha(raw),'expected catalogue only')
    return raw.decode('utf-8-sig').splitlines()
def print_line(tag,i,line):
    if not line.strip() or len(line)>380 or re.search(r'(?i)T5\\|[a-z]:[\\/]|/mnt/|/root/|/home/|/var/|/dev/|/tmp/|/data/|[a-z0-9_-]+@[a-z0-9.-]+|^\s*ssh\b',line):return
    out(tag,i,re.sub(r'(?i)[a-f0-9]{14,}|\d{6,}|(?:\d{1,3}\.){3}\d{1,3}', '[id]',line).rstrip())

for k in ('C274','C275'):
    out('reference',k,ref[k][0].relative_to(root).as_posix())
receipt(*ref['C275'],ref['C274'][1])
for i,t in enumerate(bound(*ref['C274']),1):
    if t.startswith(chr(96)*3+'claims'):break
    if re.search(r'\bA04\b|W21\b|MTR WOMD.*(?:尺子|范围表|历史动态|响应表)',t) and not re.search(r'(?i)private|restrict|seal|secret|\\|/home/|/mnt/',t):
        print_line('C274',i,t)
lib=mt/'first_read_two_kept/code'
for name,k,pairs in [('fit29/cache_build.py','K',[(1,6)]),('fit29/cl247_core.py','C',[(12,18),(88,109)]),('fit29/features_v1.py','G',[(38,47),(145,161)]),('prelabel41.py','P',[(57,88),(116,121)]),('release41.py','R',[(11,17),(279,286),(301,318)]),('common41.py','COM',[(92,105)]),('ledger41.py','L',[(214,234)])]:
    for i,t in enumerate(public_text(k,lib/name,None),1):
        if any(a<=i<=b for a,b in pairs):print_line(k,i,t)
end()
