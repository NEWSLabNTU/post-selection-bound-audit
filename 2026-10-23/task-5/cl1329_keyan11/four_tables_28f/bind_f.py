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
import numpy,sys
print(sys.version,numpy.__version__)
for p,h in [["T5\\cl1329_keyan11\\b2_1226\\b2_sec2_01.py","91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"],["T5\\cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],["T5\\cl1329_keyan11\\b2_1226\\pc_fallback_same_windows_1226\\columns.py","c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976"]]:
    read(T/p[3:],h)
print('RESULT: PASS')
