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
refs.update({k:name for k,name,_ in [["Z","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/zero_share.py","a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff"],["V","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/verify_zero_seg.py","b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12"],["P","cl829_mtr_formal_training_entry/exec/cl1191_run/REPORT_CL1191_02_PAD_20261214_r2.md","c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0"],["A","cl829_mtr_formal_training_entry/exec/cl1314_mt/acceptance.py","391d993b97983f73c70519b60539e7ba70af89a13af832f7b7ebc94831df5563"],["L","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/ledger41.py",None],["R","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/release41.py",None],["D","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/downstream.py",None],["W","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/worker.py",None],["O","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/highest_order.py",None],["B","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct06.py",None],["J","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct.py",None],["H","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/worker.py",None],["Q","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/highest_order.py",None],["T","cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/RULING_08B_OCERT_20261222.md",None],["I","cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/prepare08.py",None],["U","cl829_mtr_formal_training_entry/exec/cl1330_mt/response_table/read_mtr.py",None]]})
# Only administrative clauses and function definitions. No raw investigation of the old runs.
for k,inds in {'M':[1,3,4,5,6,7,8],'G':[1,3,4,5,6,7,8],'X':range(135,168),'S':[168],'O':range(73,97),'T':[1,3,4,5,6],'Z':[245,246,247],'V':[28,29,30]}.items():
    t=(root/refs[k]).read_text(encoding='utf-8-sig').splitlines()
    for n in inds:
        if n>len(t):continue
        if not t[n-1].strip():continue
        s=t[n-1]
        s=re.sub(r'(?i)[A-Z]:[\\/]\S+|\/(?:home|mnt|root|data|srv|var)\/\S+|[0-9a-f]{8,}|\d{4,}(?:\.\d+)?|\d+\.\d+\.\d+\.\d+|#\d{3,}|[a-z0-9._-]+@[a-z0-9._-]+','[omitted]',s)
        if 'Path(' in s or 'GPU' in s or 'ssh' in s.lower():continue
        say(k,n,s[:490])
ck('after',sha(src.read_bytes()),sys.argv[1])
