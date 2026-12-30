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

# Nonrecursive indexing of ordinary engineering handover topics in assigned directories.
avoid=r'(?i)^\W|^\d{4}|^s(?:eed)?\d{2}\b|^records|^site|^run$|^stage|^archive|^results|^raw|^src|^code|^lib|^artifacts|^cache|^storage|^samples|^venv|^node_modules|data|logs|originals|predic|private|protected|sealed|label|secret|heldout|truth|sensitive|restricted|vault|kept_|auth_token|refus|stop|reject|denied|deny|禁止|封存|私有|样本|输出|标签|旧拒|receipts|storage|^outputs|^weights|^model'
for tag,base in [('M14',mt.parent/'cl1314_mt'),('M30',mt)]:
    for f in sorted(base.iterdir()):
        if re.search(avoid,f.name):continue
        if f.is_dir():say('ADMIN GROUP',tag,f.name)
        elif re.search('(?i)(?:hand|claim|report|deliver|response|receipt|note|plan|issue|ruling|accept|order|zero|noise|readme)',f.name) and f.suffix.lower() in ('.md','.txt','.py','.rst'):say('ADMIN NAME',tag,f.name)
for k,(fn,h) in {"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}.items():
    b=(root/fn).read_bytes()
    ck(k+' public source heading',sha(b),h)
    for i,text in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search(avoid[4:].replace('^\\W|',''),text,re.I) or '|' not in text:continue
        fields=text.split('|')
        if not re.fullmatch(r'C[0-9]+',fields[0].strip()):continue
        if len(fields)<3:continue
        f=Path(fields[2].strip())
        if f.suffix.lower()=='.md' or (f.name.lower().endswith('.py') and 'accept' in f.name.lower()):
            say('PUBLIC TITLE',k,i,fields[0].strip(),f.parent.name,f.name)
ck('after',sha(src.read_bytes()),sys.argv[1])
