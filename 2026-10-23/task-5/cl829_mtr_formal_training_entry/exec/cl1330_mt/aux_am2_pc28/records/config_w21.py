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

files=[["Z","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/zero_share.py","a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff"],["V","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/verify_zero_seg.py","b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12"],["P","cl829_mtr_formal_training_entry/exec/cl1191_run/REPORT_CL1191_02_PAD_20261214_r2.md","c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0"],["A","cl829_mtr_formal_training_entry/exec/cl1314_mt/acceptance.py","391d993b97983f73c70519b60539e7ba70af89a13af832f7b7ebc94831df5563"],["L","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/ledger41.py",None],["R","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/release41.py",None],["D","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/downstream.py",None],["W","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/worker.py",None],["O","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/highest_order.py",None],["B","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct06.py",None],["J","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct.py",None],["H","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/worker.py",None],["Q","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/highest_order.py",None],["T","cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/RULING_08B_OCERT_20261222.md",None],["I","cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/prepare08.py",None],["U","cl829_mtr_formal_training_entry/exec/cl1330_mt/response_table/read_mtr.py",None]]+[("K", "cl829_mtr_formal_training_entry/exec/cl1186_run/REPORT_CL1186_01_STOP_TOP1_LAST_BATCH_20261214.md","22b3b2d8d0b670fd880257b8e845778782c6008acc069e763fb4beef298c7899"),("N","cl829_mtr_formal_training_entry/exec/cl1172_pad/pad_s0.py",None)]
docs={"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}
# No artifact import or run. Collect configuration clauses only.
for k,(name,h) in docs.items():
    lines=source(root/name,h)
    for n,t in enumerate(lines,1):
        if not (k=='C152' and 16<=n<=20 or k=='C149' and 19<=n<=25 or k=='C135' and 15<=n<=18):continue
        t=re.sub(r'(?i)\S*(?:/|\\|#\d{3,}|[0-9a-f]{12,})\S*','[ref]',t)
        t=re.sub(r'\d+\.\d+|\d{4,}', '[n]',t)
        if t.strip():say(k,n,clean(t)[:750])
for key,name,h in files:
    if key not in {'P','V','O','H','W','K','N','U','T','I','R','J'}:continue
    for n,t in source_lines(key,name,h):
        if key in {'K','P','T'}:
            if not re.search(r'(?i)medium|highest|tf32|precision|精度|截尾|补齐|尾批|补满|原批|不替|不能|补足|不作|不并|影响|补量|判断|不改',t): continue
            t=re.sub(r'(?:\d+\.\d+(?:e-\d+)?|\d{3,}|#\d+|[0-9a-f]{8,})','[n]',t)
            t=re.sub(r'\S*(?:/|\\)\S*','[ref]',t)
        elif key in {'N','I'}:
            if not re.search(r'(?i)medium|highest|tf32|precision|pad|clip|truncate|batch|tail|\.eval\(',t):continue
        elif key=='V' and not 23<=n<=34:continue
        elif key=='U' and n>42:continue
        elif key in {'O','H','W'} and n>43:continue
        elif key=='R' and not (43<=n<=66 or 175<=n<=198):continue
        elif key=='J' and not 32<=n<=49:continue
        say(key,n,t[:388])
ck('after',sha(src.read_bytes()),sys.argv[1])
