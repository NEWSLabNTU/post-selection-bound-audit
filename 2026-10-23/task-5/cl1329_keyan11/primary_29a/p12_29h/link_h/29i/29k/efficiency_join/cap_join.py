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
import sys,os,json,time,subprocess
mode=sys.argv[1]
ck('mode',mode in ('2','4','8','base','joined'),True)
f=D/'compare_join.py'
h='807b040f15c491010ece8602b4c7f9265571d0afdc09b72e08108624c7a10247'
read(f,h)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS']:env[k]='1'
cmd=[sys.executable,'-I','-B','-X','utf8','-u',str(f),mode]
print('child',cmd,'cap seconds 58',flush=True)
start=time.perf_counter()
try:
    p=subprocess.run(cmd,env=env,cwd=D,capture_output=True,timeout=58)
except subprocess.TimeoutExpired as e:
    print((e.stdout or b'').decode('utf8','replace'))
    print((e.stderr or b'').decode('utf8','replace'))
    print('CAP no replay',time.perf_counter()-start)
    raise SystemExit(3)
wall=time.perf_counter()-start
print('child wall seconds including verification',wall)
text=p.stdout.decode('utf8','replace')
sys.stdout.write(text)
print('stderr',p.stderr.decode('utf8','replace'))
read(f,h)
ck('child return',p.returncode,0)
ck('within 60',wall<60,True)
ck('child result',text.splitlines()[-1],'RESULT: PASS')
def only(t,name):
    return [json.loads(s[len(name)+1:]) for s in t.splitlines() if s.startswith(name+' ')]
if mode in ('base','joined'):
    rows=only(text,'equiv')
    ck('both cases',[s['defined'] for s in rows],[True,False])
    if mode=='joined':
        before=read(R/'join_base.txt',sys.argv[2])
        ck('reference exit',before[-1],'exit observed 0 expected 0')
        origin=only('\n'.join(before),'equiv')
        ck('equality, both',len(origin),len(rows))
        for a,b in zip(rows,origin):
            ck('name order',tuple(a),tuple(b))
            for key in a:ck(str(a['defined'])+' '+key,a[key],b[key])
            if a['defined']:
                ck('one changed fixed endpoint',dict(a['bands'],B1='changed')==b['bands'],False)
else:
    cases=only(text,'measurement')
    ck('both cases',[s['step'] for s in cases],['point','first'])
    for c in cases:
        t=c['consume_ns']+(c['solve_ns'] or 0)
        print('local',mode,c['step'],'previous_us',round(c['original_ns']/1000),'candidate_us',round(t/1000),
              'rss',c['after']['rss'],'peak_before_old_oracle',c['after']['peak_wset'],
              'original_phase_peak',c['original_after']['peak_wset'],'gap_over',c['gap_over'])
print('RESULT: PASS')
