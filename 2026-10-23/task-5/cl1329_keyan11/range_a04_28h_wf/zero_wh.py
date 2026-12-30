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
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_WF_REUSE_CHECK_28H.md",
  "939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt",
  "14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 [
  "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 [
  "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
  "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
 ],
 [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 [
  "cl1328_wf_origin/range_a04_28h/wf_a04_28h.py",
  "4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526"
 ],
 [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
]
for i in (0,2,4,6):
    p,h=files[i]
    lines=pair(T/p,h,files[i+1][1])
    for j,s in enumerate(lines,1):
        if s.startswith('```claims'):break
        if not s.strip():continue
        if i==2 and j not in (5,9,10,11,18):continue
        if i==4 and not (18<=j<=38):continue
        print('doc',i,j,s)
for i in (11,8,9,10):
    p,h=files[i]
    for j,s in enumerate(read(T/p,h),1):
        if i==11:continue
        if i==10 and not (7<=j<=15 or 41<=j<=136 or 193<=j<=200):continue
        if s.strip():print('source',i,j,s)
print('RESULT: PASS')
