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

order={"DISPATCH_AUX_ENGINEERING_WOMD_28A.md":"c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4","CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt":"53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"}
def bound():
    k=list(order)[0]
    v=source(desk/k,order[k])
    return {x[0]:(x[2][3:].replace(chr(92),'/'),x[3]) for x in [t.split(' | ') for t in v] if len(x)==4 and x[1]=='sha' and x[2].startswith('T5'+chr(92))}

tab=bound()
for k,(p,h) in {"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}.items():
    ck(k+' inherited evidence',tab[k],(p,h))
for k in ('C13','C27','C172','C173','C174','C1800','C206'):
    say('ref',k,*tab[k])
fn,h=tab['C206']
for i,t in enumerate(source(root/fn,h),1):
    if re.search(r'(?i)private|restricted|sealed|[/\\]mnt|/home/|绝密|私有表|受限件',t):continue
    say('admin',i,t[:1000])
ck('after',sha(src.read_bytes()),sys.argv[1])
