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
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 [
  "cl1329_keyan11/range_a04_28h_wf/wf_route.py",
  "bd6984a4bfd0243e8d30032fd291c91f36fd2fd6f8004287946a9ea5532ee15d"
 ],
 [
  "cl1329_keyan11/range_a04_28h_wf/verify_wh.py",
  "b06d6f4861199aa572fb00fdbd68c1bb8b09a08065523ab3c4bb0484929148b1"
 ],
 [
  "cl1329_keyan11/range_a04_28h_wf/PLAN_WF_ROUTE.md",
  "7ff1eb8d25e6f4dac6fa6716c2ad4ff43efa1d0bb0692a245479000a8c91cab4"
 ],
 [
  "cl1329_keyan11/range_a04_28h_wf/CLAIMS_PLAN_WF_ROUTE.txt",
  "f20f3efa70820831c67cef34c63e296157de56ed499dd2b3009e00eaf4aadf80"
 ]
]
def verify():
    for p,h in files[:3]:read(T/p,h)
    pair(T/files[3][0],files[3][1],files[4][1])
verify()
cmd=[sys.executable,'-IB','-X','utf8','-u',str(T/files[2][0])]
print('Wayformer route supplement only',cmd,flush=True)
status=subprocess.run(cmd,cwd=D,stdin=subprocess.DEVNULL)
verify()
ck('case exit',status.returncode,0)
print('RESULT: PASS')
