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
from datetime import datetime,timezone
import sys,subprocess
fixed={
  "PLAN_A04_DISTANCE_28D_01.md": "4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0",
  "CLAIMS_PLAN_A04_DISTANCE_28D_01.txt": "785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590",
  "records/gate_plan_d1.txt": "f9aedcad590e316ab3ae461ea2398f9d9d1fa51d7ac658bf5755116586efcabc",
  "start_d1.py": "4ec022ff1146400cb35251fa83cabb4d64486ccc086cc1e18c37f22acd5179f7",
  "records/start_d1.txt": "eb23271b1ca8dc9f9a769391d6926f599613483ffb776b79fb898039957ca4fd",
  "derive_d1.py": "89508478afba6c64756df940733795fc39ba47a311c995e01e94bc9729c32c63",
  "records/derive_d1.txt": "8b0de59d7cacf3fdffa997f16564dfdae2723d44336821fc409f79b6337579bc",
  "records/distance_d1.diff": "2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2",
  "history_d1.py": "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281",
  "summary_d1.py": "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36",
  "cases_d1.py": "c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16",
  "verify_d1.py": "1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971",
  "gate_d1.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
}
prior={'history28d.py':'03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04',
       'summary28d.py':'06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59'}
def verify(stage):
    for path,pins in [(D,fixed),(D.parent/'range_a04_28d',prior)]:
        for p,h in pins.items():
            ck(stage+' '+p,hashlib.sha256((path/p).read_bytes()).hexdigest(),h)
verify('before')
print('BOUND',datetime.now(timezone.utc).isoformat(),flush=True)
p=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(D/'verify_d1.py')],cwd=D)
print('EXIT',datetime.now(timezone.utc).isoformat(),flush=True)
verify('after')
ck('child exit',p.returncode,0)
print('RESULT: PASS')
