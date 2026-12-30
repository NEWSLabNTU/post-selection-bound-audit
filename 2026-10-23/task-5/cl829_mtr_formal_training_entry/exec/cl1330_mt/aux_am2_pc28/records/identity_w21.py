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

import ast
books={"X":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/original.py","Y":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/original.py","M":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/ORDER_HIGH.md","G":"cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/ORDER_HIGH.md","E":"cl829_mtr_formal_training_entry/exec/cl1330_mt/prepare06.py","F":"cl829_mtr_formal_training_entry/exec/cl1330_mt/issue07.py","S":"cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md"}
files={k:name for k,name,_ in [["Z","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/zero_share.py","a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff"],["V","cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/verify_zero_seg.py","b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12"],["P","cl829_mtr_formal_training_entry/exec/cl1191_run/REPORT_CL1191_02_PAD_20261214_r2.md","c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0"],["A","cl829_mtr_formal_training_entry/exec/cl1314_mt/acceptance.py","391d993b97983f73c70519b60539e7ba70af89a13af832f7b7ebc94831df5563"],["L","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/ledger41.py",None],["R","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/release41.py",None],["D","cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/downstream.py",None],["W","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/worker.py",None],["O","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/highest_order.py",None],["B","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct06.py",None],["J","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s08/construct.py",None],["H","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/worker.py",None],["Q","cl829_mtr_formal_training_entry/exec/cl1330_mt/order139s07/highest_order.py",None],["T","cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/RULING_08B_OCERT_20261222.md",None],["I","cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/prepare08.py",None],["U","cl829_mtr_formal_training_entry/exec/cl1330_mt/response_table/read_mtr.py",None]]}

def fields(key):
    data=ast.parse((root/files[key]).read_text(encoding='utf-8-sig'))
    result={}
    for p in data.body:
        if isinstance(p,ast.Assign) and isinstance(p.targets[0],ast.Name) and p.targets[0].id in ('FORMAL','FORMAL_LEDGER_SHA','INPUT_SHA','DATA','SEL'):
            if isinstance(p.value,(ast.Constant,ast.Dict)):
                result[p.targets[0].id]=ast.literal_eval(p.value)
    return result
def note(left,right,x,y):
    state='unpaired' if x is None or y is None else ('same' if x==y else 'distinct')
    say(left,right,'observed',state,'expected classify same, distinct or unpaired only. No run or proof of custody.')
a,b,c,d=map(fields,('Z','V','O','Q'))
for seed in ['06','07','08']:
    note('Z35-37','V24-25 '+seed,a.get('FORMAL_LEDGER_SHA',{}).get(seed),b.get('FORMAL',{}).get(seed))
for lab,z in [('O',c),('Q',d)]:
    note('V26 INPUT_SHA',lab+'23 DATA',b.get('INPUT_SHA'),z.get('DATA'))
    note('V no selection literal for Z205',lab+'24 SEL',None,z.get('SEL'))
for key,name in books.items():
    for n,t in source_lines(key,name,None):
        if key in ('M','G','S'):
            if not re.search(r'(?i)精度|噪声|highest|medium|N2|顺序对照|缩短|截尾|模式|轨迹|tf32|复用|原始动作|批次|批大小|高精度',t):continue
            if re.search('ssh|GPU|第[0-9]+号|进程|实测|^C[0-9]',t,re.I):continue
            t=re.sub(r'\S*(?:/|\\|#\d{3,}|[a-f0-9]{10,})\S*','[ref]',t)
            t=re.sub(r'(?:\d+\.\d+(?:e-\d+)?|\d{4,})','[n]',t)
        elif key in ('E','F'):
            if not re.search(r'(?i)highest|medium|precision|n2|batch|formal_sha|ledger_sha|readback|seed|checkpoint|clip|truncate',t):continue
        elif not re.search(r'(?i)highest|medium|precision|def compare|def run_n2|all_equal|batch|a_type|kept_ids|top1|formal|noise|clip|truncate|truncation',t):continue
        say(key,n,t[:295])
ck('after',sha(src.read_bytes()),sys.argv[1])
