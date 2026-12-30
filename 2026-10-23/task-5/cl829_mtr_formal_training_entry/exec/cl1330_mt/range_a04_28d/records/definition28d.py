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
files={"N":"native.py","F":"features.py","G":"features_v1.py","I":"independent.py","C":"cl247_core.py","M":"main.py","K":"cache_build.py"}

lib=mt/'first_read_two_kept/code/fit29'
pick={'N':[(30,60),(68,85),(126,137)],'F':[(1,40)],'G':[(1,34),(85,144),(180,204)], 'C':[(74,89)],'I':[(217,235)]}
for key,name in files.items():
    if key not in pick and key!='K':continue
    lines=public_text(key,lib/name,None)
    ego=False
    for i,t in enumerate(lines,1):
        if key=='K':
            if re.match('^(?:def |class )',t):ego=t.startswith('def ego_features')
            if ego or re.search(r'(^[A-Z0-9_]+ *= *|^def .*hist|speed|velocity|heading|m/s|metre|yaw|sin|cos|current_distance|valid_hist|last_valid)',t,re.I) and not re.match(r'^( {1,}|[^#]\S*)(=|.*correction)',t):
                print_line('K',i,t)
        elif any(a<=i<=b for a,b in pick[key]):print_line(key,i,t)
end()
