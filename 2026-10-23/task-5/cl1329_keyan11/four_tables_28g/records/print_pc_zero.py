from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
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

import json
d=pair(T/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRINT_28G_PC_r2.md','adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b','8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac')
for i,s in enumerate(d,1):
    if s.startswith('```claims'):break
    print('order',i,s)
o=read(T/'cl_mainline_coord_resume_20261226/takeover/records/owner_print_28g.json','87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b')
for i,s in enumerate(o,1):
    if 'overall.json' in s and 'additional.json' in s:print('owner',i,s[:310])
pair(T/'cl_mainline_coord_resume_20261226/takeover/RESUME_WOMD_THREE_ORIGINAL_28G_r2.md','fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0','d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c')
pair(T/'cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md','95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f','23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53')
e=pair(T/'cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md','f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec','6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c')
for i,s in enumerate(e,1):
    if i>10:break
    print('receipt',i,s)
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
x=json.loads(''.join(read(R/'admin_g_resume.json','11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566')))
ck('admin identity',[x[k] for k in ('n','order','host','rc','overall','additional')],[12762,'W28G-01','10.4.42.241',0,'IN_DOMAIN_READBACK','STORED'])
print('RESULT: PASS')
