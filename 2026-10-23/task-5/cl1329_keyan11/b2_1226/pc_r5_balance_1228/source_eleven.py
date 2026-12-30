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
doc=pair(A/'DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.md','e191fa3415f7b67c1842886eed551623ff5762696c7c3ddcf7ecfac1c41bdd7d','e051d5dc78d6316e8c2a2d7af952ec0c71315c382fbf5e50c57e65f363add1d5')

b={int(l.split(' | ')[0][1:]):(T/l.split(' | ')[2][3:],l.split(' | ')[3]) for l in doc if ' | sha | ' in l}
vv={}
for k,(p,h) in b.items():
    vv[k]=read(p,h)
for k in (1804,1806,2591,2715,2787,2790,2792,2793,2794):
    if k in (2792,2793):
        r=b[k][0].with_name('CLAIMS_'+b[k][0].stem+'.txt')
        ck('adjacent receipt present',r.is_file(),True)
        data=r.read_bytes()
        print('adjacent',r.relative_to(T),'|',hashlib.sha256(data).hexdigest())
        t=data.decode('utf-8-sig').splitlines()
    else:
        t=vv[2795 if k==2794 else k+1]
    ck('C'+str(k)+' binding',t[1],'draft sha256 after fill: '+b[k][1])
    ck('tail',t[-1],'RESULT: PASS')
print('Original wording subset, no referenced assets')
for k in [2792,2793,2794,1804,2790]:
    print('SOURCE',k)
    for i,l in enumerate(vv[k],1):
        if l.startswith(chr(96)*3+'claims') or (k in (2792,2793,2794) and l.startswith('#') and ('前提' in l or '命令' in l)):break
        if k==1804 and not (39<=i<=58 or 95<=i<=118 or 147<=i<=151):continue
        if k==2790 and not (9<=i<=45 or 87<=i<=99):continue
        if not l.strip() or any(w in l for w in ('/mnt/','/home/','私表','受限路径','DenseTNT')): continue
        print(i,l)
