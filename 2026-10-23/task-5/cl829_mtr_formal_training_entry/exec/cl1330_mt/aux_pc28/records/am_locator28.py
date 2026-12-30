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

avoid=r'(?i)private|protected|sealed|raw_|label|secret|heldout|truth|sensitive|restricted|vault|auth_token|refus|stop|reject|denied|deny|sample|draft|outputs|failed|failure|result|禁止|封存|私有|样本|输出|标签|旧拒|预测|原始|受限'
for folder in 'response_table terminal08 final07b receive08 fix07 link08 link08prod link08r2 link08wd tail08 exception30 run1_1226_pc postjoint_pc_1227 same_scope_r2_pc_1227 pc_status_1228 pc_release_1226_c pc_prep_1226_b pc_sync_1226_a first_read_final first_read_parent first_read_fields first_read_two_kept review review2 review3 review4 review5 review6 review7 trace241 trace241r2 trace241r3 trace241r4 trace241r5 trace241r6 trace139r1 trace139r2 order139s07 order139s08'.split():
    d=mt/folder
    for glob in ('*.md','CLAIMS_*.txt','*.py'):
        ns=[p.name for p in sorted(d.glob(glob)) if not re.search(avoid,p.name)]
        if ns and (glob!='*.py' or folder=='response_table' or any(re.search(r'(?i)noise|response|zero|prior|legacy|equiv|ledger|source|origin|old_|archive|same_|align|cross|mapping|admin|bridge|provenance',f) for f in ns)):say(folder,glob,ns)
for title,d in [('M14',mt.parent/'cl1314_mt'),('M30',mt)]:
    say(title,'programs',[f.name for f in sorted(d.glob('*.py')) if not re.search(avoid,f.name)])
ck('after',sha(src.read_bytes()),sys.argv[1])
