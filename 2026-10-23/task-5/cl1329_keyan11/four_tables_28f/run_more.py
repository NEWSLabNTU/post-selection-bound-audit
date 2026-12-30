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
 "start_f.py": "6769c1cd1bca153518106f8fd1debf492d27cc137dc502237c493210bd468a9e",
 "records/start_f.txt": "886eed552eb337c2dfc7fc3c8a1257d41c19c25a2148ae659ff4089c691c1d26",
 "sources_f.py": "7c861c18d4beebea9af513977689e5bbe20e249f6adcaef25f9406487bd0741b",
 "records/sources_f.txt": "9149f2ae6b49ea955b3022371ad26a64497d5330e7fcb04ac9a529db711cacb1",
 "bind_f.py": "64a8be6be435cb97c9598f1333320e19c5f462fde7f85bc30d0ae93ee15ec050",
 "records/bind_f.txt": "730c158f4af57711af6637b33d3ef82c7f3ebb911b04f20acb20fe856639b6c3",
 "gate_f.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
 "table2.py": "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30",
 "hand2.py": "6000036a4ece258ebb8f8650d0b15f5a80afa5581ccb36e620655d9ff177a2b0",
 "check2.py": "f3f82df49db029716b4a491d8947fcc82ac43982bfb0c8cd750c19aa314f2420",
 "PLAN_T2_28F.md": "5f294080739ab67db7b8ccbbe019dc6e93b3c1029682293c2b334374a2159a03",
 "CLAIMS_PLAN_T2_28F.txt": "b47420469af6a01f4ca6ca11ff7223b38d251badf0ea7a8e241332e494d8917d",
 "records/gate_plan2.txt": "26820166f4de02972b81f713a3c42f3035ca8aed92524badc918aa51d52abe5b",
 "run2.py": "e404945aaeb4840d3458d9d6c6a00326c715e8c329b10bb75447f33c77302e7c",
 "records/run2.txt": "0146413c96cd9b116c0bee281bc73af06d99a5cd3c4124db61938cf621aa1b91",
 "records/calls2.json": "23cb17508916cf2e24278210fc6a92a63b1983961808ce1cd7fa3c198c30b71f",
 "audit2.py": "ed3544cf76e08389b7740d5c92bc81ab8b4f095af6a8b22f2efe1558b0e8e303",
 "records/audit2.txt": "1bd6656273311f582f663bcc33c84d1438719dc9f323ace0db6d047559c8ac46",
 "HANDOFF_T2_28F.md": "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1",
 "CLAIMS_HANDOFF_T2_28F.txt": "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c",
 "records/gate_t2.txt": "2c33cf3282aade9e8d70d17dae86f0be86724dd3a6c7445d0f4a2cbe56814d90",
 "extensions.py": "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe",
 "more_hand.py": "827e6e7e59a02d1f651ddd47040da8762d7e4757ed0b1c1ab6d3051f69f284e7",
 "check_more.py": "8dd5063f6393b44867818031d28ef282fd7b23ecd731e78afd4132f39b8b94b6",
 "PLAN_MORE_28F.md": "2504c876fe8f8da95c9bd834f568fc3c74f3152bac3c21eb7d61f020262d4f97",
 "CLAIMS_PLAN_MORE_28F.txt": "490ea49077af14629138eae5b98e36710ca227dbc4abc2d85e83d3ccd95ac0b7",
 "records/gate_plan_more.txt": "717098ea036145b0a3026b1f07580eb98c5b314293e31ef43e62dc438d09a2fd"
}
def bind(stage):
    for p,h in fixed.items():
        ck(stage+' '+p,hashlib.sha256((D/p).read_bytes()).hexdigest(),h)
bind('before')
orig=read(T/"cl1329_keyan11\\b2_1226\\b2_item4b_01.py",'b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683')
ck('rand_m exact C730 lines',('\n'.join(orig[167:179])+'\n') in (D/'table2.py').read_text(encoding='utf-8'),True)
print('BOUND',datetime.now(timezone.utc).isoformat(),sys.version)
proc=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(D/'check_more.py')],cwd=D)
print('EXIT',datetime.now(timezone.utc).isoformat())
bind('after')
ck('child exit',proc.returncode,0)
print('RESULT: PASS')
