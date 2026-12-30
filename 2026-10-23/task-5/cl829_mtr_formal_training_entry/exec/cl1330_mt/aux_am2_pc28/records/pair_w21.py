from pathlib import Path
import hashlib,json,re,sys,traceback
from datetime import datetime, timezone, timedelta
src=Path(__file__).resolve()
rec=src.parent
home=rec.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
desk=root/'cl_mainline_coord_resume_20261226/takeover'
mt=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
frecord=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=frecord)
def say(*x):print(*x,file=frecord,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(k,got,want):
    say(k,'observed',got,'expected',want)
    if got!=want:raise SystemExit(2)
def source(path,h):
    ck(path.name+' present',path.is_file(),True)
    raw=path.read_bytes()
    ck(path.name+' sha',sha(raw),h)
    return raw.decode('utf-8-sig').splitlines()
ck('script',sha(src.read_bytes()),sys.argv[1])
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())


# Text only, no imports, no execution or inspection of any experimental product.
def clean(t):
    t=re.sub(r'(?i)[\w:-]*[/\\](?:mnt|home|users|codex|data|project|root|media|T5)[/\\]\S*','[omitted]',t)
    t=re.sub(r'(?i)(?:[0-9a-f]{24,}|\b\d{7,}\b)','[id]',t)
    t=re.sub(r'(?i)(?:gpu-)?[0-9a-f]{8}(?:-[a-f0-9]+){4,}|(?:/var/|/opt/|/srv/)\S+','[omitted]',t)
    t=re.sub(r'(?i)\b(?:R0[678]|GPU[0-9]+|MAIN|HOME)\s*=.*','[machine omitted]',t)
    return t
def source_lines(key,name,expected):
    b=(root/name).read_bytes()
    if expected:ck('static '+key+' '+Path(name).name,sha(b),expected)
    else:say('catalog',key,Path(name).name,sha(b),'observed static text only expected unbound source reference, not deployed ID')
    lines=b.decode('utf-8-sig').splitlines()
    block=False
    for n,t in enumerate(lines,1):
        if t.strip().startswith(chr(96)*3):
            if 'claims' in t.lower():break
            block=not block;continue
        if block or not t.strip() or len(t)>510 or re.search(r'(?i)private|restricted|sealed|restricted|protected|secret|^ *(?:ssh |scp |python |C\d+ \| sha)|\.codex|/mnt/|/home/|[a-z]:\\|/data/|^ *\|.+\||\bheldout\b|^\$|^ *#? *token\s*=',t):continue
        yield n,clean(t).strip()

refs={"X":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/original.py","Y":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/original.py","M":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/ORDER_HIGH.md","G":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/ORDER_HIGH.md","E":"cl829_mtr_formal_training_entry/exec/cl1330_mt/prepare06.py","F":"cl829_mtr_formal_training_entry/exec/cl1330_mt/issue07.py","S":"cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md"}
use=mt/'link08prod/overlay/pair139.py'
decl=(root/refs['M']).read_text(encoding='utf-8-sig').splitlines()[2]
# Locate only the program explicitly linked by ORDER_HIGH within the named role folder.
loc='cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/overlay/pair139.py'
if loc in decl and use.is_file():
    blob=use.read_bytes()
    say('Y2',loc,'observed text only, linked in M3, expected reference only')
    for n,t in source_lines('Y2',loc,None):
        if re.search(r'precision|medium|highest|determin|benchmark|tf32|batch|epoch|clip|truncate|real_tail|selection_sha|input_sha|\.eval\(',t,re.I):
            say('Y2',n,t[:235])
else:say('Y2','observed no direct same-scope program reference available','expected permitted reference only or leave unverified')
for k,low,high in [('C149',53,60),('C135',34,36)]:
    fn,h={"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}[k]
    parts=source(root/fn,h)
    for n in range(low,high+1):
        t=parts[n-1]
        if k=='C135':
            say(k,n,'subject only',clean(t[:12]),'text version retained in C206')
        else:
            t=re.sub(r'\d+\.\d+|\d{3,}|#\d+|\S*[\\/]\S*','[n]',t)
            say(k,n,clean(t)[:280])
ck('after',sha(src.read_bytes()),sys.argv[1])
