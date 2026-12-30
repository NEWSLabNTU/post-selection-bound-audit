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

import os,datetime
doc=pair(T/'cl_mainline_coord_resume_20261226/takeover/RUN_PRINT_PAIR_28G_r3.md','9156a76514436e49a8c740f1c18881d7474761b1b6b2a32de1f72e10dbcc160d','5555025d443386a22a13756675bc9f99451fc74baf63e2682029a89b2d241382')
for i,s in enumerate(doc,1):
    if s.startswith('```claims'):break
    if ' | 241 | ' not in s:print('order',i,s)
owner=read(T/'cl_mainline_coord_resume_20261226/takeover/records/owner_print_28g.json','87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b')
print('owner text',owner[9])
pair(T/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRINT_28G_PC_r2.md','adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b','8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac')
pair(T/'cl1329_keyan11/four_tables_28g_print/PLAN_PRINT_PC.md','3bedb8af6979cee5995cefb3867d827f1379c13ff79dac4ccc97032190afeb6e','bde5574b4fea062bd7695a67b362752236d9f215c5ca0453e9cdefb462e849ea')
pair(T/'cl1329_keyan11/four_tables_28g_print/HANDOFF_PRINT_PC.md','e0a846d110e05ef3ea56700c06b7aede043c7016f0ab8e036c2ed4290ee25a04','25bf797ad1a4adda4028ea0dc40461e2bd3c452b1314763d52f35d74c92995b7')
read(T/'cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
read(T/'cl1329_keyan11/four_tables_28g_print/print_pair.sh','346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40')
read(T/'cl1329_keyan11/four_tables_28g_print/receive_pair.py','9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f')
read(T/'cl_mainline_coord_resume_20261226/takeover/private_print28g_01/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
old=read(T/'cl1329_keyan11/four_tables_28g_print/records/prove_print.txt','05cd9c577db6e7485c688839c656f167909bcccd6f110035a06d1870e9a4fbaf')
ck('local prove',old[-3],'RESULT: PASS')
ck('local exit',old[-1],'exit observed 0 expected 0')
for notes in [read(T/'cl_mainline_coord_resume_20261226/takeover/records/acl_native_module_print28g.txt','62ac5892ccbe7bbd40930abe9bf377168a0d05e24266dd21776ab14da12af517'),read(T/'cl_mainline_coord_resume_20261226/takeover/records/print28g_prior_01.txt','0cc25543deb67a85b1811ae25a322ce03745b247f167ba57a4af54562478cdb6')]:
    print('admin',notes[-5:])
box=A/'private_print28g_01'
for p in (box/'ssh_log',box/'delivery',R/'print_once_observation.json'):ck(p.name+' occupied',os.path.lexists(p),False)
print('Taipei observed',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat())
print('RESULT: PASS')
