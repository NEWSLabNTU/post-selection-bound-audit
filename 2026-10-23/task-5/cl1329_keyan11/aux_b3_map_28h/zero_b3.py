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
files=[
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_STATIC_28H.md",
  "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_B3_STATIC_28H.txt",
  "b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef"
 ],
 [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r10.html",
  "8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565"
 ],
 [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
]
for i,s in enumerate(pair(T/files[0][0],files[0][1],files[1][1]),1):
    if s.startswith('```claims'):break
    print(i,s)
read(T/files[5][0],files[5][1])
print('RESULT: PASS')
