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

lib=mt/'first_read_two_kept/code'
for name in ('fit29','primary_local'):
    sub=lib/name
    out('direct package name',name,'observed',sub.is_dir(),'expected locate ordinary software if present')
    if sub.is_dir():
        out(name,'direct .py only',sorted(p.name for p in sub.glob('*.py')))
for name,tag in [('prelabel41.py','P'),('fit29/__init__.py','INIT'),('common41.py','COM'),('ledger41.py','L'),('release41.py','R')]:
    f=lib/name
    if f.is_file():
        source=public_text(tag,f,None)
        for i,t in enumerate(source,1):
            if (tag=='P' and re.search('roster|histor|.index|order|^from |^import |free|release|counts|fixed|^def |^( +)(for|source|src)',t) 
                or tag=='INIT' and not 'private' in t 
                or tag=='COM' and re.search(r'label_free|history|roster|release\\?|^from |^import |^def ',t)
                or tag=='L' and 238<=i<=252
                or tag=='R' and 236<=i<=258):
                print_line(tag,i,t)
end()
