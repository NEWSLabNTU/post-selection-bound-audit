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
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

d=pair(A/'DISPATCH_B3_SPEED_SYNTH_20261226.md','2b5d1babe4d54ac4a6f8eee20c8a644863b4e84062f37c6dbd5bd29ac9ac98b3','3cef781b71e04c55f3750313ee4dc0657935be4089ef34e04a3c09017995935e')
a=pair(A/'RECEIPT_B3_SPEED_SYNTH_20261226.md','38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d','15467cf0aad6e50bdfccd09b4ecfae4fdad7fe32fce0687e89d8c795016e2d9c')
for name,lines in [('receipt',a),('dispatch',d)]:
    for n,s in enumerate(lines,1):
        if s.startswith(chr(96)*3+'claims'): break
        if s:print(name,n,s)
