from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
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

import os
doc=pair(A/'RUN_WOMD_THREE_ORIGINAL_28G_r3.md','9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c','8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4')
for i,line in enumerate(doc,1):print('order',i,line)
owner=read(A/'records/owner_28g.json','31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324')
for i in [10,17]:print('owner',i,owner[i-1])
pair(D/'PLAN_G_WF_HEADER.md','4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02','7fc966a465582e912ded632f6d2673cdb10aa8ad98b6c81ec583637112e5f0ed')
for p,h in [["request28g_wf.sh","ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"],["receive_g_wf.py","7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"],["check_g_wf.py","6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"],["synthetic_g_wf.py","5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"],["records/pack_g_wf.txt","a3c83975b8136be9c8ae632a699de2ad2dcc1ff9dd83f18e8f5a38a4bcebafec"],["job_g_wf.py","7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"],["records/session_cursor_first_error_g.txt","c666669ccbb3e9fe6cec6b1b6913de999abbb36ac380587fc4a4d60eee9cd0ad"]]:read(D/p,h)
read(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
data=read(R/'check_g_wf.txt','a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24')
ck('first acceptance',data[-3],'RESULT: PASS')
ck('acceptance exit',data[-1],'exit observed 0 expected 0')
for n in ['claimed_g.json','admin_g.json']:ck(n+' occupied',os.path.lexists(R/n),False)
print('RESULT: PASS')
