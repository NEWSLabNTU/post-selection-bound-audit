set -euo pipefail
umask 077
cd /home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -u - <<'ADMIN_ONLY'
"""This template is rendered only for an externally issued grant. No arguments on import."""
import os,sys,json,hashlib,time,base64,subprocess,signal,socket
from pathlib import Path
def need(v):
    if not v:raise ValueError('S5 one-shot contract')
def sha(v):return hashlib.sha256(v).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def check(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    data=p.read_bytes()
    need(sha(data)==h)
    return data
def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def proc(pid):
    status=(Path('/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    return int(status[19])
def environment():
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)
    need(ROOT.resolve(strict=True)==ROOT and ROOT==Path.cwd() and ROOT.name=='cl1330_ndp_s5_'+ATTEMPT)
    need(boot()==BOOT)
    for d in (ROOT,ADMIN,ROOT/'restricted',CODE):
        st=d.stat()
        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==1000090 and st.st_mode&0o077==0)
def verified(raw):
    need(sha(raw)==EXTERNAL)
    r=json.loads(raw)
    need(pack(r)+b'\n'==raw and r['root']==str(ADMIN))
    a,t=r['scope'],r['ticket']
    need(a['owner_sha256']==OWNER and a['request_sha256']==REQUEST and a['package_sha256']==PACKAGE)
    need(a['delta_sha256']==DELTA)
    need(a['receipt_sha256']==RECEIPT and a['site_review']==REVIEW and a['resources']['boot']==BOOT)
    need(t['context']==sha(pack(a))==CONTEXT and t['attempt']==ATTEMPT)
    return r

ATTEMPT='E9-S5-125705-a01-r3'
OWNER='d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b'
REQUEST='feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3'
PACKAGE='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
READER='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
RECEIPT='7f167f9cd3d13b2dda2dc8b9fb8b72cc621de4b891bd8049264a4198ce9e0216'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
EXTERNAL='c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819'
REVIEW='99204f32c64493f5e1c2c6a048b3323efba77c21608cf6f73753ba301d9a94db'
CONTEXT='090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0'
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
DELTA='1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b'
ROOT=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3')
CODE=ROOT/'code'
ADMIN=ROOT/'admin'
GRANT=ROOT/'grant.json'
def observe():
    # Administrative files only. No opening, hashing or listing the restricted directory's contents.
    environment()
    r=verified(check(GRANT,EXTERNAL))
    out=dict(attempt=ATTEMPT,context=CONTEXT,grant_sha=EXTERNAL,at_ns=time.time_ns())
    def get(name):
        p=ADMIN/name
        if not os.path.lexists(p):return None
        need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
        raw=p.read_bytes()
        need(raw.endswith(b'\n'))
        a=json.loads(raw)
        need(a['context']==CONTEXT and a['attempt']==ATTEMPT)
        out.setdefault('sha',{})[name]=sha(raw)
        return a
    def select(a,*keys):return {k:a[k] for k in keys if k in a}
    outer=get('outer.exit.json')
    if outer:
        need(outer['grant_sha']==EXTERNAL and outer['package']==PACKAGE and outer['boot']==BOOT)
        out['outer']=select(outer,'pid','tick','supervisor','supervisor_tick','launch_ns','end_ns','rc')
    stop=get('stopped.json')
    if stop:out['stopped']=select(stop,'at_ns','reason','finished','unstarted')
    close=get('closed.json')
    used,exits={},{}
    for j in (1,*range(2,20),0):
        a=get('used.json' if j==1 else 'b%02d.used.json'%j)
        if a:
            need(a['bucket']==j and a['cpu'] in r['ticket']['cpu_set'])
            if j==1:need(a['ticket']==r['ticket'])
            used[j]=select(a,'at_ns','pid','cpu','free','sample')
        x=get('b%02d.exit.json'%j)
        if x:
            need(x['bucket']==j and (not a or x['pid']==a['pid']))
            exits[j]=select(x,'at_ns','pid','rc','state','done','error','packet_sha')
    out.update(used=used,exits=exits)
    if outer or not stop:
        samples=sorted(ADMIN.glob('capacity_??????.json'))
        if samples:
            sample=samples[-1]
            need(sample.resolve(strict=True)==sample and sample.stat().st_nlink==1)
            raw=sample.read_bytes()
            snap=json.loads(raw)
            need(snap['context']==CONTEXT)
            out['last_capacity']=dict(file=sample.name,sha256=sha(raw),**select(snap,'context','only_first','commitments','workers','cpus','returns',
                'at_ns','available','cgroup_headroom','idle_pct','swap_active','io_clear','free_bytes','free_inodes'))
        for j in set(used)-set(exits):
            path=ADMIN/('b%02d.stages.jsonl'%j)
            if not os.path.lexists(path):continue
            need(path.resolve(strict=True)==path and path.stat().st_nlink==1)
            raw=path.read_bytes()
            complete=raw.split(b'\n')[:-1]
            if complete:
                out.setdefault('marks',{})[j]=[]
                for line in complete:
                    m=json.loads(line)
                    need((m['context'],m['pid'],m['bucket'])==(CONTEXT,used[j]['pid'],j))
                    out['marks'][j].append(select(m,'at_ns','group','seed','stage','cpu_ns','peak_bytes'))
                row=json.loads(complete[-1])
                need((row['context'],row['pid'],row['bucket'])==(CONTEXT,used[j]['pid'],j))
                out.setdefault('latest',{})[j]=select(row,'at_ns','pid','stage','group','seed','cpu_ns','peak_bytes')
    z=get('p0.json')
    if z:
        st=z['stage']
        need(st['context']==CONTEXT and st['first_pin']==r['ticket']['first_pin'] and st['pid']==used[1]['pid'])
        out['p0']=select(st,'pid','group_ns','total_ns','cpu_ns','peak_bytes','seeds','views')
    dec=get('decision.json')
    if dec:
        need(z and dec['pid']==used[1]['pid'] and dec['first_pin']==r['ticket']['first_pin'])
        out['decision']=select(dec,'at_ns','sample','room','forecast','proceed')
    if close:out['closed']=select(close,'at_ns','groups','buckets','private_sha','cpu_ns')
    ok=bool(outer and outer['rc']==0 and close and not stop and dec and dec['proceed'] is True
            and len(used)==len(exits)==20 and close['groups']==107 and close['buckets']==20
            and close['exits']=={str(i):0 for i in range(20)}
            and all(x['rc']==0 and x['state']=='complete' and x['done'] and not x['error'] for x in exits.values())
            and exits[0]['packet_sha']==close['private_sha']
            and sum(x['done'][-1] for x in exits.values())==close['cpu_ns']<=r['ticket']['cpu_budget_ns'])
    out['state']='outer_verified' if ok else ('stopped_or_inconsistent' if outer or stop else 'no_outer_exit_yet')
    print(pack(out).decode('ascii'))
    if outer or stop:need(ok)

    # Authorized single same-boot resource snapshot.
    active={1,2,3}.intersection(used).difference(exits)
    if outer or close or stop:
        return
    fixed={1: (502502, 1, '6837f261196e6943b4dbd0e473cce02eb9e9f4683b2e9c1c0a2c5026bb353f30'), 2: (2767138, 2, '5c9ed72f12994d42cf4f41fb5bae82e50f7829ba0892677283add0367cb0c4af'), 3: (2767142, 4, '78a9f492382d74426c70e207b4b41a3c793b82566597186a8481d3fca5c90978')}
    bindings={1:(502437,43314870),2:(502437,45038056),3:(502437,45038882),'T1':(2704511,44988465),'a02':(457030,40006568)}
    fixed.update(T1=(2704514,None,None),a02=(457032,23,None))
    def parent():
        need(boot()==BOOT and proc(502437)==43314557)
    def one(j):
        pid,cpu,h=fixed[j]
        if h:name='used.json' if j==1 else 'b%02d.used.json'%j
        if h:need(out['sha'][name]==h and (used[j]['pid'],used[j]['cpu'])==(pid,cpu))
        path=Path('/proc')/str(pid)
        row=(path/'stat').read_bytes().rsplit(b')',1)[1].split()
        tick=int(row[19])
        need(path.stat().st_uid==1000090 and (int(row[1]),tick)==bindings[j] and row[0] not in (b'X',b'Z'))
        need(cpu is None or os.sched_getaffinity(pid)=={cpu})
        return tick,int(row[11])+int(row[12]),row[0].decode()
    parent()
    first={}
    stats={}
    for j in [*sorted(active),'T1','a02']:
        try:first[j]=one(j)
        except (OSError,ValueError):stats[j]={'confirmed':False}
    def idle():
        return list(map(int,Path('/proc/stat').read_text().splitlines()[0].split()[1:9]))
    begin=idle()
    t0=time.monotonic_ns()
    if first:time.sleep(1)
    for j,(start,prior_ticks,_) in first.items():
        try:
            pid,cpu,_=fixed[j]
            fields={}
            for line in (Path('/proc')/str(pid)/'status').read_text().splitlines():
                key,_,v=line.partition(':')
                if key in ('VmRSS','RssAnon','VmHWM','VmSwap'):
                    n,unit=v.split()
                    need(unit=='kB')
                    fields[key]=int(n)*1024
            tick,counter,state=one(j)
            need(tick==start and counter>=prior_ticks and len(fields)==4)
            stats[j]=dict(confirmed=True,ppid=bindings[j][0],pid=pid,tick=tick,cpu=cpu,state=state,cpu_ticks=counter,
                          increment=counter-prior_ticks,nice=os.getpriority(os.PRIO_PROCESS,pid),
                          threads=len(list((Path('/proc')/str(pid)/'task').iterdir())),allowed=len(os.sched_getaffinity(pid)),**fields)
        except (OSError,ValueError):stats[j]={'confirmed':False}
    parent()
    elapsed=time.monotonic_ns()-t0
    dx=[b-a for a,b in zip(begin,idle())]
    groups={os.getpgrp()}
    for j in first:
        if stats[j]['confirmed'] and one(j)[0]==first[j][0]:groups.add(os.getpgid(fixed[j][0]))
    extra=dict(n=0,anon=0,zombies=0)
    for path in Path('/proc').iterdir():
        if not path.name.isdecimal():continue
        pid=int(path.name)
        if pid in [v[0] for v in fixed.values()] or pid==os.getpid():continue
        try:
            if path.stat().st_uid!=os.getuid():continue
            if os.getpgid(pid) not in groups-{os.getpgrp()}:continue
            sizes={k.strip():v.strip() for k,sep,v in (x.partition(':') for x in (path/'status').read_text().splitlines()) if k in ('State','RssAnon')}
            extra['n']+=1
            extra['anon']+=int(sizes.get('RssAnon','0').split()[0])*1024
            extra['zombies']+=int(sizes['State'].startswith('Z'))
        except (OSError,ValueError,KeyError):continue
    mem={r.split(':')[0]:int(r.split()[1])*1024 for r in Path('/proc/meminfo').read_text().splitlines() if r.split(':')[0] in ('MemAvailable','SwapTotal','SwapFree')}
    print(pack(dict(at_ns=time.time_ns(),sample_ns=elapsed,project_groups_other=extra,mem=mem,logical=os.cpu_count(),idle_pct=100*dx[3]/sum(dx),hz=os.sysconf('SC_CLK_TCK'),
                    context=CONTEXT,overcommit=Path('/proc/sys/vm/overcommit_memory').read_text().strip(),processes={str(k):v for k,v in stats.items()})).decode('ascii'))
if __name__=='__main__':observe()
ADMIN_ONLY
