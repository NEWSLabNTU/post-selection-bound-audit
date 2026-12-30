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

for k,fn,h in [["Z","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/zero_share.py","a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff"],["V","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/verify_zero_seg.py","b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12"],["P","cl829_mtr_formal_training_entry/exec/cl1191_run/REPORT_CL1191_02_PAD_20261214_r2.md","c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0"],["A","cl829_mtr_formal_training_entry/exec/cl1314_mt/acceptance.py","391d993b97983f73c70519b60539e7ba70af89a13af832f7b7ebc94831df5563"],["L","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/ledger41.py",None],["R","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/release41.py",None],["D","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/downstream.py",None],["W","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/worker.py",None],["O","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/highest_order.py",None],["B","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct06.py",None],["J","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct.py",None],["H","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/worker.py",None],["Q","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/highest_order.py",None],["T","cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/RULING_08B_OCERT_20261222.md",None],["I","cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/prepare08.py",None],["U","cl829_mtr_formal_training_entry/exec/cl1330_mt/response_table/read_mtr.py",None]]:
    for n,t in source_lines(k,fn,h):
        if fn.endswith('.md'):
            if re.match(r'^(?:#+ |Tier|写于|Date|对照|机器|批大小|精度|程序|范围)',t):
                say(k,n,re.sub(r'\d+\.\d+','[number]',t)[:156])
        elif re.match(r'^(?:class |def |import |from |[A-Z_0-9]+ *=)',t):
            say(k,n,t[:185])
ck('after',sha(src.read_bytes()),sys.argv[1])
