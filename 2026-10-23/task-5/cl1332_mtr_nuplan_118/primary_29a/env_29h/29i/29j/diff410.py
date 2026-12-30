"""P06 29J. Assigned sources only, no operational invocation."""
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
 ],
 "C6155": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/scan_29j.py",
  "b9b48a98134b0979b6024044aa3f4508cc41447732b681574bc0208e1d9f30b6"
 ],
 "C6156": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/scan_29j.txt",
  "dcea46ce0a6d1b57a1f79f9c7908fd0c4b3d46003815fd520aff8e78f5c45e10"
 ],
 "C6158": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/resume410.py",
  "5eb05e191a4ca83f840a9833db3effa48e7f4e9754fa30a7ef9e9d3c2613ca51"
 ],
 "C6159": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/resume410.txt",
  "714b283092f6b4b7415c1799c2d1c22dd375d8244b904218d3e4b9182598456d"
 ],
 "C6160": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/DELTA_410_29J.txt",
  "89759eab9e9e595ef9b524eaa4ef7ba2afd9609074bc5254bac38c84824cdaa6"
 ],
 "C6161": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/accept_29j.py",
  "c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723"
 ],
 "C6162": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/PLAN_29J.md",
  "88af1a7508d6310a1f66b705ba200bba5402600cc3a1bd89955596ed39139a43"
 ],
 "C6163": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/CLAIMS_PLAN_29J.txt",
  "8b71e002766ccd6fb638a9984d1079b892268d7643742709f42be249236c98ce"
 ],
 "C6164": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/records/ORIGIN.txt",
  "e14a943b920fa819b6678e61dcfa7b9cea3a888636e14248ac971d96aed1f956"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diff410.txt').open('x',encoding='utf-8') as out:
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
    me()
    old=pair('C6022','C6023')
    new=pair('C6162','C6163')
    a=raw('C6021')
    b=raw('C6161')
    eq('first duplicate identical',raw('C6147')==a,True)
    one=b"        other_body=rows[1][1][0][0]['body']"
    two=b"        other_body=rows[1][1][0]['body']"
    eq('original 410',a.splitlines()[409],one)
    eq('revised 410',b.splitlines()[409],two)
    eq('one location',a.count(one),1)
    eq('byte diff',b==a.replace(one,two),True)
    eq('program unchanged beyond one line',len(a)-len(b),3)
    for plan in (old,new):
        plan[3]=re.sub(r'(?<=台北 )\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',plan[3])
    p1,h1 = pins['C6021']
    p2,h2 = pins['C6161']
    normalized = [r.replace(p1.replace('/',chr(92)),p2.replace('/',chr(92))).replace(h1,h2) for r in old]
    eq('normalized plan differences',[n for n,(x,y) in enumerate(zip(normalized,new),1) if x!=y],[])
    eq('plan complete',normalized==new,True)
    eq('retained first',lines('C6152')[-1],'KeyError: 0')
    eq('diagnostic retained','source 410 '+one.decode() in lines('C6154'),True)
    for k in ('C6018','C6019','C6020'):raw(k)
    me()
    log('RESULT: PASS')
print('Only 410. Pre-run plan and first output retained.')
