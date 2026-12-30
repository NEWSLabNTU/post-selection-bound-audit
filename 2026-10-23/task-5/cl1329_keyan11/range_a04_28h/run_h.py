from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
import subprocess,sys
files=[
 [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 [
  "cl1329_keyan11/range_a04_28h/verify_h.py",
  "21be042f54c473e92cce77a670351821134c760adca0ec0552a9ca8c465c212a"
 ],
 [
  "cl1329_keyan11/range_a04_28h/PLAN_ROUTE_H.md",
  "a1928e1d6b534a01edf004f252d1ba2a2451cc6575f4f0b04aba9fb01b8bfaab"
 ],
 [
  "cl1329_keyan11/range_a04_28h/CLAIMS_PLAN_ROUTE_H.txt",
  "da1057da534c40b13aa883a80dd4b06509042cb6e7f66e806068e01c8f00b501"
 ]
]
def verify():
    for p,h in files[:4]:read(T/p,h)
    pair(T/files[4][0],files[4][1],files[5][1])
verify()
cmd=[sys.executable,'-IB','-X','utf8','-u',str(T/files[3][0])]
print('local new cases only',cmd,flush=True)
status=subprocess.run(cmd,cwd=D,stdin=subprocess.DEVNULL)
verify()
ck('case exit',status.returncode,0)
print('RESULT: PASS')
