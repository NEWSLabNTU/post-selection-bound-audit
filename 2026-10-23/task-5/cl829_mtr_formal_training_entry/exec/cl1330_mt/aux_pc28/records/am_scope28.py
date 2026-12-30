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

items=[('F','first_read_fields/DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md',(26,28,82,83,84)),('G','first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md',(168,169,170,171,172,173,174)),('E','first_read_final/DELIVERY_FIRST_READ_FINAL_MTR_20261224.md',(10,11,12,13,14,15,16,17)),('A','response_table/read_mtr.py',(1,2,29,35,39,40))]
for k,fn,nums in items:
    v=(mt/fn).read_text(encoding='utf-8-sig').splitlines()
    for n,t in enumerate(v,1):
        if not t.strip() or re.search(r'(?i)restricted|private|sealed|protected|旧拒|受限|封存件',t):continue
        if n in nums or k=='G' and '[C55]' in t:
            say(k,n,display(t)[:700],re.findall(r'\[C\d+\]',t))
        if k=='G' and t.startswith(('C55 |','C74 |')):
            say(k,n,'public handover',t.split(' | ')[2:4])
        if k=='E' and t.startswith(('C45 |','C51 |')):
            say(k,n,'title',Path(t.split(' | ')[2]).name)
        if k=='A' and n==2:say('science note title only',re.findall(r'NOTE_[A-Z_0-9]+[.]md',t))
ck('after',sha(src.read_bytes()),sys.argv[1])
