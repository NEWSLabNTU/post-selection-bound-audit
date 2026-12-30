"""P06 29J continuation. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "C6143": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/PLAN_29J.md",
  "8f44016b0d44507270abed01a02c5b9624894cf832ffa0c4934a3d64c97a508e"
 ],
 "C6144": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_PLAN_29J.txt",
  "b78f8797f6526322a24645edcd36a09258822e39989ef1c9e15531d44fb4f282"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C6021": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/resume_step0.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    order=pair('C6000','C6001')
    me()
    eq('order.length-key', '本机' in order[7] and '真实调用另令' in order[7],True)
    log('scope',order[7])
    draft=lines('C6143')
    refusal=lines('C6144')
    eq('retained first refusal',refusal[-1],'RESULT: REFUSE')
    eq('first filled',[x for x in refusal if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins['C6143'][1]])
    for line in refusal:
        if 'C6131' in line or 'flags:' in line:log('original',line)
    log('old line',draft[154])
    eq('only change target',draft[154].startswith('C6131 | line | ') and draft[154].endswith(' | 20 | contains "OUTER ="'),True)
    rt=lines('C4607')
    log('20',rt[19])
    log('21',rt[20])
    eq('OUTER location',[i for i,v in enumerate(rt,1) if v.startswith('OUTER =')],[21])
    code=lines('C6021')
    for n in (4,5,89,129,130,415):log('script',n,code[n-1])
    eq('81 checks','len(seen),81' in code[414],True)
    log('source',draft[3])
    v=lines('C1800')
    log('discipline',len(v))
    me()
    log('RESULT: PASS')
print('P06 29J original authority, retained refusal and citation only.')
