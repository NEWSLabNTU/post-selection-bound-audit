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

def consent_text(t):
    t=re.sub(r'\[C\d+\]|\[N\d+\]','',t)
    t=re.sub(r'(?i)\b(?:cl)?\d{4}[-/]\d{1,2}[-/]\d{1,2}\b', '[date]', t)
    t=re.sub(r'[a-zA-Z_0-9.-]+\.(?:jsonl?|npz|csv|tsv|bin|txt|pkl|pt|npy|parquet)','[item]',t)
    t=re.sub(r'\b(?:0[678]|s0[678])\b',lambda m:{'06':'SIX','07':'SEVEN','08':'EIGHT','s06':'SIX','s07':'SEVEN','s08':'EIGHT'}[m.group()],t)
    return re.sub(r'\d+','*',short(t))
for k,(fn,h) in {"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}.items():
    b=(root/fn).read_bytes()
    ck(k+' admin text',sha(b),h)
    for i,t in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if not t.strip() or t.startswith(chr(96)*3+'claims'): 
            if t.startswith(chr(96)*3+'claims'):break
            continue
        if ((k=='C135' and 33<=i<=37) or (k=='C152' and (7<=i<=9 or 11<=i<=21)) or (k=='C149' and 53<=i<=57)):
            say('status',k,i,consent_text(t)[:750])
        if (re.match('(?i)^.{0,18}(?:2026|date|台北|时间)',t)):
            say('date in heading',k,i,re.findall(r'2026[/.\-年月]?\d{2}[/.\-年月]?\d{2}',t))
for tag,sub in [('M14',mt.parent/'cl1314_mt'),('M30',mt)]:
    for fp in sorted(sub.glob("*.md")):
        if re.search('(?i)private|sealed|restricted|label|draft|reject|refus|fail|stop|原始|实物|逐窗|保护|旧拒|封存|禁用|机密|标签|受限|私表|私有',fp.name):continue
        say('ADMIN_TITLE',tag,fp.name)
ck('after',sha(src.read_bytes()),sys.argv[1])
