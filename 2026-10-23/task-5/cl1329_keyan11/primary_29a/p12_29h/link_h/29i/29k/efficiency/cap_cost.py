from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
import os,sys,subprocess,time,json
f=D/'one_block.py'
h='384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472'
read(f,h)
n=int(sys.argv[1])
ck('prefix',n in (2,4,8,16,32),True)
if n>2:
    prev=(R/('cost_'+str(n//2)+'.txt')).read_text(encoding='utf-8-sig').splitlines()
    ck('previous passed',prev[-1],'exit observed 0 expected 0')
    prior,=[float(s.split()[1]) for s in prev if s.startswith('child_seconds ')]
    ck('previous within progression budget',prior<=10,True)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS']:env[k]='1'
cmd=[sys.executable,'-I','-B','-X','utf8','-u',str(f),str(n)]
print('launch',cmd,'child wall limit 58 s, including imports. No retries.',flush=True)
t=time.perf_counter()
try:
    p=subprocess.run(cmd,capture_output=True,env=env,cwd=D,timeout=58)
except subprocess.TimeoutExpired as err:
    print((err.stdout or b'').decode('utf8','replace'))
    print((err.stderr or b'').decode('utf8','replace'))
    print('cap reached; no advance',time.perf_counter()-t)
    raise SystemExit(3)
wall=time.perf_counter()-t
print('child_seconds',wall)
sys.stdout.write(p.stdout.decode('utf8','replace'))
print('stderr',p.stderr.decode('utf8','replace'))
read(f,h)
ck('worker exit',p.returncode,0)
ck('child within 60',wall<60,True)
ck('child tail',p.stdout.decode('utf8').splitlines()[-1],'RESULT: PASS')
ck('measurements',len([s for s in p.stdout.splitlines() if s.startswith(b'case ')]),2)
print('RESULT: PASS')
