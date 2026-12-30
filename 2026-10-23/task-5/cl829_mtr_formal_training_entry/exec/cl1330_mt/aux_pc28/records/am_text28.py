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

# Static public prose locators only, no project imports or execution.
# Dispatch supplied the references. No target path inventory or check of existence.
def short(l):
    l=re.sub(r'\[(C\d+)\]',r'[\1]',l)
    l=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^\s，。；、）\]\x60]*','…',l)
    l=re.sub(r'(?i)(?<![a-z])(?:sha-?256\s*)?\b[a-f0-9]{10,}\b','[digest]',l)
    l=re.sub(r'(?i)0x[0-9a-f.]+p[+-]?\d+|(?:[+\-−]?\d+\.\d+|\.\d+)(?:[Ee][+-]?\d+)?|(?<!\w)\d{1,3}(?:,\d{3})+','[value]',l)
    l=re.sub(r'(?<![\w.])(?!(?:0[678]|2026\d{4})(?!\d))\d{3,}(?![a-zA-Z])','[count]',l)
    return l
def administrative(k,rows):
    block=False
    for n,l in enumerate(rows,1):
        if l.strip().startswith(chr(96)*3):
            if l.strip().startswith(chr(96)*3+'claims'):break
            block=not block;continue
        if block or not l.strip() or l.lstrip().startswith(('|','>','python ','ssh ','# shell','C0 ')):continue
        if re.search('(?i)sealed|private|restricted|protected|封存件|受限表|机密|禁用文件|私有表|逐窗内容|\\.npz|\\.bin\\b|\\.pkl|原始流|求值输出',l):continue
        if not re.search(r'(?i)^#|^Tier|交付|收悉|交接|验收|转交|核收|主表|入账|同源|来源|账本|旧预测|同一|主线|正式|批次|末批|最后一批|批大小|变更|补件|恢复|例外|裁定|提前|作废|重算|可用|批准|待办|未做|尚未|明确|交件|登记|签发|分开|分批|不得|禁止|不许|改为|后续|放行|[零0]幅|幅零|噪声|噪音|响应表|同批|分流|分离|基线|bias|delivered|handoff|receipt|administrative|baseline|remainder|batch|follow.up|authorized|pending|approved',l):continue
        if not l.lstrip().startswith('#') and (len(re.findall(r'(?:\d+[.]\d+|[+\-−]\d+)',l))>2 or ('|' in l and len(l.split('|'))>3)):continue
        say(k,n,short(l)[:480])

for k,(fn,h) in {"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}.items():
    b=(root/fn).read_bytes()
    ck(k+' authorized admin text '+Path(fn).name,sha(b),h)
    administrative(k,b.decode('utf-8-sig').splitlines())
ck('after',sha(src.read_bytes()),sys.argv[1])
