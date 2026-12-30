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
fix=pair(A/'ENGINEERING_RESUME_PC_WRITER_28E.md','5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b','5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54')
doc=pair(A/'DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md','bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f','74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4')
read(A/'records/pc_writer_stop_28e.json','44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391')
answer=read(A/'records/owner_28e.json','ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12')
ref={int(l.split(' | ')[0][1:]):l.split(' | ')[2:] for l in doc if l.startswith('C') and ' | sha | ' in l}
def prior(k):
    p,h=ref[k]
    return read(T/p[3:],h)
for i,j in [(574,575),(616,617),(629,630),(658,659),(675,676)]:
    p,h=ref[i]
    pair(T/p[3:],h,ref[j][1])
for i in [585,650,651,570,572,181,183,185,186,187,188,27]:
    prior(i)
for p,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),
            ('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    read(T/'cl958_reviewer_tools_v6/r3'/p,h)
print('RESULT: PASS')
