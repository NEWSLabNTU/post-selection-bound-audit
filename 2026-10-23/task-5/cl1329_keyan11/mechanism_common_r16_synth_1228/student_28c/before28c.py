from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
from datetime import datetime,timezone
import json
print('PREFLIGHT',datetime.now(timezone.utc).isoformat())
pins={
  "sample28c.py": "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365",
  "student28c.py": "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca",
  "check28c.py": "56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3",
  "run28c.py": "3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df",
  "records/sample28c.npz": "8a8cb70effab3fb41072f3a56aee9c5a88a6705d0d204af5f2ca1942c622d657",
  "records/sample28c.txt": "1fbeede3f3ba5513393f796675f06a0892fb3007483b91627d0c98095b0bcabc",
  "PLAN_STUDENT_28C.md": "7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f",
  "CLAIMS_PLAN_STUDENT_28C.txt": "ea91bbb1b4615aa69b03004ae313dcc169b96c6669b713be2c4a8d4bcb1eb91b",
  "records/gate_plan28c.txt": "c3b697bcb3fd447747ece1b2052f958d2a4088d7e761b0710c3f94d5c2288c6c"
}
for p,h in pins.items():ck(p,hashlib.sha256((D/p).read_bytes()).hexdigest(),h)
q=R/'pins28c.json'
with q.open('x',encoding='utf-8') as fp:json.dump(pins,fp,sort_keys=True,indent=2)
ck('pin readback',json.loads(q.read_text(encoding='utf-8'))==pins,True)
print('pins28c',hashlib.sha256(q.read_bytes()).hexdigest())
print('FIXED',datetime.now(timezone.utc).isoformat())
