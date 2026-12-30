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
for name in ('ledger41.py','fit29.py','native.py','cl247_core.py','items18_k31.py','primary_local.py','physical.py','made35.py','parent41.py'):
    f=lib/name
    out('program locator',name,'observed',f.is_file(),'expected identify direct software only, no requirement about location')
    if f.is_file() and name in ('ledger41.py','fit29.py','parent41.py'):
        lines=public_text(name,f,None)
        for i,t in enumerate(lines,1):
            if name=='ledger41.py' and (127<=i<=139 or 189<=i<=196):
                print_line('L',i,t)
            if name=='fit29.py' and re.search(r'^from |^import |^def |^class |^sys.path|native\.|cand_ids|s0_obj|history|current_distance|menu\(|angle|heading|speed|velocity',t,re.I):
                print_line('FIT',i,t)
            if name=='parent41.py' and re.search(r'roster|index|check\(|prelabel|pre_label|n_windows|release|label_free|s\.ids|histories',t,re.I):
                print_line('PAR',i,t)
out('direct software names only',sorted(p.name for p in lib.glob('*.py') if re.search('native|menu|k31|primary|physic|247|stage|roster|input|prep|histor|fit|feature|(?:cl[0-9]+_)|approach|action|selector|^made|stamp|admit|^rules|motion|support|window',p.name,re.I)))
end()
