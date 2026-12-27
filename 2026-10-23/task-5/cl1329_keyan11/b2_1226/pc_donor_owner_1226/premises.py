from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'_2.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
paper=pair(T/'cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_DENSETNT_DONOR_ROW_20261226.md','57e782a9a4e599e598b2305843a80ccb802b9fbe691fd5722fddc9d5839f6a44','6cf5bbbaca668bd3f28220a5ac9071be3639e6c3273a68e7f3db71c2a1d3dfcc')
import sys,importlib.util,re
from pathlib import Path
b=D.parent
code=read(b/'b2_item4_03.py','890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30')
for i in [70,72,95,103,586,587,594,595,596,599,638,748,749,814,815,816,817,830,831,832]:
    print('source',i,code[i-1])
for i,n in [(70,24),(831,25)]:
    ck('C%02d excerpt'%(n-22),paper[n-1].split('contains "',1)[1][:-1] in code[i-1],True)
# Only the two named administrative lines. No table or numerical outputs.
with (b/'look_item4_03_done.txt').open('rb') as f:
    for i in range(1,573):
        line=f.readline()
        if i in [569,572]:
            x=paper[25 if i==569 else 26].split('contains "',1)[1][:-1]
            ck('admin L'+str(i),x if x.encode() in line else 'not matched',x)
wrapper=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
blob=wrapper.read_bytes()
print('current PC wrapper',wrapper,'binding for review',hashlib.sha256(blob).hexdigest())
for token in ("'10.4.42.241'","'StrictHostKeyChecking=yes'","'thsxw@' + a.host","(d / 'stdout.txt').write_bytes(so)","(d / 'stderr.txt').write_bytes(se)","(d / 'meta.json').write_text","sys.stdout.write(so.decode","return 0"):
    ck('wrapper '+token,token.encode() in blob,True)
for name,h in zip(['commit_gate.py','review_rules.py'],["784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]):
    read(T/'cl958_reviewer_tools_v6/r3'/name,h)
print('local Python',sys.version,sys.executable)
for mod in ('cryptography','tkinter','nacl'):
    found=importlib.util.find_spec(mod)
    print('PC library inventory only',mod,getattr(found,'origin',None))
print('Evidence: original aggregate, not a standing right. Local channel planning only. No contact, no live keys.')
