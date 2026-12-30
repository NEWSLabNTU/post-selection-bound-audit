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
pins={"ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md":"1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba","CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt":"511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c","OWNER_1308_20261226.txt":"e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c","records/owner_aux_matrix28.json":"1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b"}
order,receipt,owner,record=list(pins)
def step():
    v=source(desk/receipt,pins[receipt])
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[pins[order]])
    return source(desk/order,pins[order])

new={"DISPATCH_AUX_ENGINEERING_WOMD_28A.md":"c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4","CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt":"53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"}
def begin():
    body,c=list(new)
    cr=source(desk/c,new[c])
    ck('new last',cr[-1],'RESULT: PASS')
    ck('new bound',[x.split()[-1] for x in cr if x.lower().startswith('draft sha256 after fill:')],[new[body]])
    ds=source(desk/body,new[body])
    old=step()
    for x,k in [(owner,'01a2b0bf-f980-7873-aa98-d3d18493af92'),(record,'01a2ba70-318a-73c0-ba7f-b333b81d6c13')]:
        txt=source(desk/x,pins[x])
        ck(x+' id',any(k in t for t in txt),True)
    return ds,old

ds,old=begin()
for n,t in enumerate(ds,1):
    if t.startswith(chr(96)*3+'claims'):break
    say('dispatch',n,t)
for n,t in enumerate(old,1):
    if t.startswith('- AM'):say('prior',n,t)
for t in ds:
    p=t.split(' | ')
    if len(p)==4 and p[0].startswith('C'):say(p[0],p[1],Path(p[2]).name)
ck('after',sha(src.read_bytes()),sys.argv[1])
