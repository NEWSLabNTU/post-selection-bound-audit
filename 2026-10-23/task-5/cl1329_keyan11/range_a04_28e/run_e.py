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
  "start_e.py": "0adf3a33638268b590833e62ba32e4fbe5f6d65a01fd85369692c83d7b683658",
  "records/start_e.txt": "ac5c3e8c83a5c796c2f12b0ed342094292005045e2804db350581f3c063a4783",
  "sources_e.py": "d3dbc2ececda4404bd7e83b1e78dd05a96a6a16cd55640b13b8875719be9416b",
  "records/sources_e.txt": "53f5740237b519d2f2d6a1e78a2a171ef2ff632b09e4bb9602dfdc5d8d5b3ded",
  "records/writer_change_e.txt": "f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb",
  "counts_e.py": "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb",
  "cases_e.py": "593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629",
  "verify_e.py": "7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d",
  "gate_e.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
  "PLAN_A04_COUNTS_28E.md": "e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea",
  "CLAIMS_PLAN_A04_COUNTS_28E.txt": "7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb",
  "records/gate_plan_e.txt": "d5bd632f26b908824787d929116d1f6bb7b6ee713efd8d0d20c3c8ac573f7979"
}
prior={
  "history_d1.py": "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281",
  "summary_d1.py": "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
}
def verify(stage):
    for path,pins in [(D,fixed),(D.parent/'range_a04_28d_distance',prior)]:
        for p,h in pins.items():
            ck(stage+' '+p,hashlib.sha256((path/p).read_bytes()).hexdigest(),h)
verify('before')
print('BOUND',datetime.now(timezone.utc).isoformat(),sys.version,flush=True)
p=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(D/'verify_e.py')],cwd=D)
print('EXIT',datetime.now(timezone.utc).isoformat(),flush=True)
verify('after')
ck('child exit',p.returncode,0)
print('RESULT: PASS')
