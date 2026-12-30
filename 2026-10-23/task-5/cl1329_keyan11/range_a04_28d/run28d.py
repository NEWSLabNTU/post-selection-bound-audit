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
import sys,subprocess
from datetime import datetime,timezone
fixed={
  "method28d.txt": "dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e",
  "history28d.py": "03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04",
  "summary28d.py": "06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59",
  "verify28d.py": "357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1",
  "records/start28d.txt": "972fd621719b459c45970aca6775fa9a21b5ae9b1cec587e5956ea928c5ff028",
  "records/scope28d.txt": "d72950ed3cb02aefdf9fa1dd41ecb71327387b5ae54561ec254b1489629f4c00",
  "records/sources28d.txt": "0ade2de07f75ad0b44abecb40e44f2cfda689a52a2873b719419d501638f17a7",
  "start28d.py": "87a32f94b08394e3752e19186a864f6ffd4b7cd392eeb0fc67e0b484f463e606",
  "scope28d.py": "278f45e6367423c7c756bd168992030e3d7945cef2f59575e10eac28b721ee67",
  "sources28d.py": "73e70e44cbcb3c31295064e97c296fbd4b1baf3d66f214c6d8259f6d9e2a0636",
  "PLAN_A04_28D.md": "a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5",
  "CLAIMS_PLAN_A04_28D.txt": "e959a50b47e667ac690195b94213aa5603cfe8ddb3f0cc15f1b846a4068df6fd",
  "records/gate_plan28d.txt": "245f82ee5caad5c83fab5eaaa6102c22488455e49b79173a28c872eec4758ccc",
  "gate28d.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
}
cl=T/'cl162_policy_pipeline_code/code/cl162/features_v1.py'
ruler=T/'cl1329_keyan11/ruler_1225/t2_01.py'
def pins(stage):
    for p,h in fixed.items():
        ck(stage+' '+p,hashlib.sha256((D/p).read_bytes()).hexdigest(),h)
    for p,h in [(cl,'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5'),
                (ruler,'003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc')]:
        ck(stage+' '+p.name,hashlib.sha256(p.read_bytes()).hexdigest(),h)
pins('before')
print('BOUND',datetime.now(timezone.utc).isoformat(),flush=True)
p=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(D/'verify28d.py')],cwd=D)
pins('after')
ck('child exit',p.returncode,0)
print('RESULT: PASS')
