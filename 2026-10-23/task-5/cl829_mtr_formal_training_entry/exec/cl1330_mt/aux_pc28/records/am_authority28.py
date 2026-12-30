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

# Static administration and software structure, never load any product.
def display(t):
    t=re.sub(r'\[C\d+\]|\[N\d+\]','',t)
    t=re.sub(r'(?i)(?:[A-Za-z0-9_-]+[/\\])*[A-Za-z_0-9.-]+\.(?:jsonl?|npz|csv|tsv|bin|txt|pkl|pt|npy|parquet|tar|gz)\b','[item]',t)
    t=re.sub(r'\b(?:0[678]|s0[678])\b',lambda m:{'06':'SIX','07':'SEVEN','08':'EIGHT','s06':'SIX','s07':'SEVEN','s08':'EIGHT'}[m.group()],t)
    return re.sub(r'\d+','*',short(t))
def loc(k,p,rx):
    b=p.read_bytes();v=b.decode('utf-8-sig').splitlines()
    say(k,'source',p.name,'observed',sha(b),'expected static administrative or program text only')
    block=False
    for n,t in enumerate(v,1):
        if t.startswith(chr(96)*3):
            if t.startswith(chr(96)*3+'claims'):break
            block=not block;continue
        if not t.strip() or block or re.search('(?i)private|restricted|sealed|token|secret|protected|禁止文件|受限|私有|封存件|真值|/mnt/|/home/|\\|\\s*sha\\s*\\||[A-Fa-f0-9]{25}',t):continue
        if re.search(rx,t) and not t.startswith('|'):
            say(k,n,display(t)[:350])
        if n<15 and re.search(r'2026[-./]?\d{2}[-./]?\d{2}',t):
            say(k,n,'date in text',re.findall(r'2026[-./]?\d{2}[-./]?\d{2}',t))

fn,h=["cl1017_ndp08_243_and_118_reuse/USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md","3c191ecec23015117863cb4b0025518af932492e164668ba0cad8f3aaee7e000"]
b=(root/fn).read_bytes()
ck('original noise authority named by AM dispatch',sha(b),h)
for n,t in enumerate(b.decode('utf-8-sig').splitlines(),1):
    if t.startswith(chr(96)*3+'claims'):break
    if re.search('(?i)噪声|主线|读取|MTR|另批|分开',t) and not re.search(r'(?i)private|restricted|sealed|protected|旧拒|受限|[0-9a-f]{24}',t):say('C127',n,display(t)[:310])
for k,fn in [('M14A',mt.parent/'cl1314_mt'/'acceptance.py'),('M14L',mt.parent/'cl1314_mt'/'local_record.py'),('M30A',mt/'prepare06.py'),('M30B',mt/'issue07.py'),('M30C',mt/'link08prod'/'prepare08.py'),('M30D',mt/'terminal08'/'owner08.py'),('M30T',mt/'response_table'/'test_read_mtr.py')]:
    loc(k,fn,r'(?i)^"""|^# |noise|_nois|zero_amp|amplitude|零幅|正幅|噪声|response_table|model_response|existing prediction|prior prediction|previous prediction|旧预测|旧账|同源|legacy|original.*(?:model|checkpoint)|checkpoint.*(?:compare|match|require|original)|F_ledger|order_control')
ck('after',sha(src.read_bytes()),sys.argv[1])
