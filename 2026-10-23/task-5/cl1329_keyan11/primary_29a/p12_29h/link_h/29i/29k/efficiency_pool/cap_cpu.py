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
import sys,os,time,subprocess,psutil
mode=sys.argv[1]
ck('mode',mode in ('proof','defined','empty'),True)
case=D/'verify_cpu.py'
h='81cc73f75b694c3ae9838be8600afc09a7cb8825b87ccfaf722850f920fb7a0f'
read(case,h)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS',
          'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):env[k]='1'
cmd=[sys.executable,'-I','-B','-X','utf8','-u',str(case),mode]
seconds=58
limit=512*1024**2
print('isolated case',cmd,'limit seconds',seconds,'sampled tree RSS bytes limit',limit,flush=True)
start=time.monotonic_ns()
p=subprocess.Popen(cmd,env=env,cwd=D)
root=psutil.Process(p.pid)
peak=simultaneous=nsamples=0
peaks={}
seen=set()
abort=None
while p.poll() is None:
    try:
        kids=root.children(recursive=True)
        active=[root]+kids
        rss=0
        for proc in active:
            try:
                mem=proc.memory_info()
                rss+=mem.rss
                peaks[proc.pid]=max(peaks.get(proc.pid,0),getattr(mem,'peak_wset',mem.rss))
                if proc.pid!=p.pid:seen.add(proc.pid)
            except psutil.NoSuchProcess:pass
        peak=max(peak,rss)
        simultaneous=max(simultaneous,len(kids))
        nsamples+=1
        if rss>limit:abort='tree-rss'
        if len(kids)>2:abort='worker-count'
    except psutil.NoSuchProcess:
        pass
    if time.monotonic_ns()-start>=seconds*10**9:abort='time-limit'
    if abort:
        print('safety cap',abort,flush=True)
        if p.poll() is None:
            try:
                for child in root.children(recursive=True):
                    try:child.kill()
                    except psutil.NoSuchProcess:pass
            except psutil.NoSuchProcess:pass
            p.kill()
        break
    time.sleep(0.01)
ret=p.wait()
elapsed=time.monotonic_ns()-start
print('process tree measurements',mode,'wall_ns',elapsed,'root',p.pid,'workers',sorted(seen),
      'samples',nsamples,'peak_sampled_tree_rss',peak,'max_simultaneous_children',simultaneous,
      'observed_individual_peaks',peaks,'sum_individual_peaks',sum(peaks.values()),flush=True)
read(case,h)
ck('no cap',abort,None)
ck('exit',ret,0)
ck('time and sampled memory in budget',(0<elapsed<seconds*10**9,0<peak<=limit),(True,True))
ck('worker coverage',(simultaneous,len(seen)),(0,0) if mode=='proof' else (2,2))
print('RESULT: PASS')
