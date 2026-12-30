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

for n,(p,h) in enumerate([["cl1329_keyan11\\four_tables_28f\\table2.py","347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"],["cl1329_keyan11\\four_tables_28f\\extensions.py","92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"],["cl1329_keyan11/four_tables_28g/additions_g.py","6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"],["cl1329_keyan11/four_tables_28g/job_g_wf.py","7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"],["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],["cl1329_keyan11/four_tables_28g/receive_g_resume.py","4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"]]):
    lines=read(T/p,h)
    if n<=1:
        for i,l in enumerate(lines,1):
            if i<=40 or any(s in l for s in ('def ','return ','invalid_draws','missing','point','A95','by_layer','table1','table2','table3','table4')):print(n,i,l)
print('RESULT: PASS')
