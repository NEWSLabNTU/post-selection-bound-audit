"""P06 29J. Approval for one local fixture correction. Assigned sources only, no operational invocation."""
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
 "C6021": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ],
 "C6154": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/diag_case410.txt",
  "64b34eafa3e1d2abc16d13356ff73bf78f3f120ad22b334a7b642962e985a4c9"
 ],
 "C6153": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/diag_case410.py",
  "c6a46b0ea3a039eeaa02900334d0bfcd2869187d289f838e603cd310e16a49de"
 ],
 "C6147": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ],
 "C6152": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/records/accept_29j.txt",
  "fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2"
 ],
 "C6022": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/PLAN_29J.md",
  "969abd705467a44f14f7ee195b1dcef20c2785576f55d5f9133cc8b583e9e1a2"
 ],
 "C6023": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/CLAIMS_PLAN_29J.txt",
  "50628a4b4206b8b7e40b87d3fcd9215488d075406a97e9995edd49fe6162d5a7"
 ],
 "C6018": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py",
  "c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"
 ],
 "C6019": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
  "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
 ],
 "C6020": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py",
  "4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd"
 ],
 "C6157": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/JS_DRAFT_ERROR_29J.txt",
  "4359f15e6157dd2c1fd8af189d438e956c369eb64bfdce01b225f1b951dbc0dd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/resume410.txt').open('x',encoding='utf-8') as out:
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
    eq('PC only','本机' in order[7] and '真实调用另令' in order[7],True)
    pair('C6022','C6023')
    old=raw('C6021')
    eq('first script unchanged',raw('C6147')==old,True)
    diag=lines('C6154')
    raw('C6153')
    first=lines('C6152')
    eq('prior stop',first[-1],'KeyError: 0')
    for n,token in [(189,'return dict(scope='),(196,'raw_disk = packet('),(206,'return [raw_disk,'),(219,'rows.append((svc,args))'),(410,"other_body=rows[1][1][0][0]['body']")]:
        line=old.decode().splitlines()[n-1]
        log(n,line)
        eq('original L'+str(n),token in line,True)
        eq('diagnostic L'+str(n),'source '+str(n)+' '+line in diag,True)
    for k in ('C6018','C6019','C6020'):raw(k)
    for s in lines('C6157'):log('raw draft JS',s)
    me()
    log('RESULT: PASS')
print('Original decision and first PC diagnostic retained. No fixture run.')
