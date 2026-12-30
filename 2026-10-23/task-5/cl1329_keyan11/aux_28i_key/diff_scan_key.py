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
import difflib
orig=read(D/'audit_key.py','2c3694b45297f3debb35b1c4c03fb531b3880715876625cabe9df5215b077dc6')
corr=read(D/'audit_key_e1.py','e352402b87e270e2ddada9378bf47b5e11824e5e9cde6347dce6eff50a540955')
ck('same number of lines',len(corr),len(orig))
ck('source changes',[i for i,(u,v) in enumerate(zip(orig,corr),1) if u!=v],[58,62,188,194])
print('\n'.join(difflib.unified_diff(orig,corr,'audit_key.py','audit_key_e1.py',n=1,lineterm='')))
print('RESULT: PASS')
