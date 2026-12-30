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

for tag in ('response_table','run1_1226_pc','final07b','terminal08','receive08','pc_status_1228','review','review2','review3','review4','review5','review6','review7'):
    d=mt/tag
    for pat in ('*.txt','*.rst','*.py'):
        ns=[f.name for f in sorted(d.glob(pat)) if (pat=='*.py' or re.search('(?i)^(?:notice|handoff|deliver|report|claims|ruling|order|approve|receipt|readme|request|note|memo|说明|交班|交付)',f.name)) and not re.search(r'(?i)private|protected|sealed|label|testdata|samples|raw|restricted|refus|reject|hold|stop|failed|输出|受限|私有|封存',f.name)]
        if ns:say('public or source only',tag,ns)
rx=r'(?i)^(\s*def |\s*class |#|"""|.{1,8}description)|official|old\b|noise|existing|previous|s0\b|batch|checkpo|baseline|handoff|manif|receipt|source|score|joint|arm|version|sign|旧预测|账本|响应|噪声|已交'
for k,file in [('A','response_table/read_mtr.py'),('B','response_table/test_read_mtr.py')]:
    loc(k,mt/file,rx)
for k,file in [('D','first_read_two_kept/DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md'),('E','first_read_final/DELIVERY_FIRST_READ_FINAL_MTR_20261224.md'),('F','first_read_fields/DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md'),('G','first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md'),('H','order139s07/ORDER_HIGH.md'),('I','order139s08/ORDER_HIGH.md'),('J','tail08/RULING_08B_OCERT_20261222.md')]:
    loc(k,mt/file,r'(?i)^# |zero[-_ ]?(?:amp|noise|path|response)|nois[e_y]|response|older prediction|legacy|previous prediction|旧预测|噪声|零幅|响应表|同源|旧账|原预测|旧表')
ck('after',sha(src.read_bytes()),sys.argv[1])
