"""Original operator, before P. No CLI, ticket, guest, input lookup or polling.
Use with the same trusted imports, record and assessment as phase.prepare.
The PC arithmetic functions cannot issue an admission.
"""
import os,sys,subprocess,time
from pathlib import Path
from hashlib import sha256

def need(value):
    if not value: raise ValueError('HP07 HOLD before P')

def planning(available, wf_increment, held_increment, other_increment):
    # Strict planning residual. Each increment is a net addition after
    # reclaiming or accounting for amounts already included, never a total.
    for v in (available,wf_increment,held_increment,other_increment):
        need(type(v) is int and v>=0)
    return available-74987715475-1-wf_increment-held_increment-other_increment

def fd_room(soft, descriptors):
    need(type(soft) is int and soft>0)
    need(all(type(v) is int and v>=0 for v in descriptors))
    return soft-len({v for v in descriptors if v<soft})

def live_room():
    import resource,fcntl,errno
    soft,_=resource.getrlimit(resource.RLIMIT_NOFILE)
    active=[]
    for name in os.listdir('/proc/self/fd'):
        n=int(name)
        try: fcntl.fcntl(n,fcntl.F_GETFD)
        except OSError as e:
            if e.errno!=errno.EBADF: raise
        else: active.append(n)
    return fd_room(soft,active)

def ram_ceiling():
    mem=next(int(s.split()[1])*1024 for s in Path('/proc/meminfo').read_text().splitlines()
             if s.startswith('MemAvailable:'))
    # Supplement the authenticated effective limits. Never manufacture a
    # quota value when a controller is absent. Use current unified ancestors.
    root=Path('/sys/fs/cgroup')
    for s in Path('/proc/self/cgroup').read_text().splitlines():
        if not s.startswith('0::/'): continue
        parts=s[4:].split('/')
        need('..' not in parts)
        d=root.joinpath(*parts)
        while d!=root:
            for k in ('memory.max','memory.high'):
                if (d/k).is_file():
                    v=(d/k).read_text().strip()
                    if v!='max':
                        mem=min(mem,int(v)-int((d/'memory.current').read_text()))
            d=d.parent
    return mem

def idle_bytes(inputs):
    exe='/usr/bin/nvidia-smi'
    need(sha256(Path(exe).read_bytes()).hexdigest()==inputs.BINARY['nvidia-smi'])
    def query(field):
        return subprocess.check_output([exe,'-i','0','--query-'+field,'--format=csv,noheader,nounits'],
             stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=40,
             env={'PATH':'/usr/bin:/bin','LANG':'C'}).decode('ascii').strip()
    uuid,free=query('gpu=uuid,memory.free').split(', ')
    need(uuid==inputs.GPU and query('compute-apps=pid')=='')
    return int(free)*1048576

def pre_p(phase,inputs,o,resources,activation,adapter,pc,plan,record,assessment):
    """Call from the actual original outer only, instead of a separate probe.
    Same baseline as CL1316: outer before invoke, parent after attach before
    domain and H journal, workers over stdio. Rebase externally if needed.
    Actual inherited limits, extra transient demands and exclusion remain
    authenticated inputs. The return is phase.prepare's comparison only.
    """
    need(record.authenticated is True and assessment.authenticated is True)
    need(record.run==assessment.assigned==o.RUN and record.plan_sha==inputs.PLAN==sha256(plan).hexdigest())
    need(record.host=='newslab-server-241' and record.uid==1000090 and sys.executable==o.PY)
    identity={k:getattr(record,k) for k in ('host','boot','uid','valid_from_ns','valid_until_ns')}
    o.current(identity)
    phase.check_scope(assessment)
    need(record.exclusion['basis']==assessment.exclusion_basis==record.evidence['readonly_exclusion'])
    inputs.exclusion([item[0] for item in pc.obligations(plan)],record.exclusion)
    # Before child callbacks: saved control and output, domain and H journal,
    # two endpoints per prior worker and four for this fork, all above stdio.
    # The authenticated peaks also cover transient and runtime descriptors.
    for k,n in (('outer',10),('parent',17),('6',8),('7',10),('8',12)):
        need(assessment.fd_peak[k]>=n)
    need(record.controls['mtr06_accepted'] is True and record.controls['gpu0_released'] is True)
    free=idle_bytes(inputs)
    disk=os.statvfs('/home')
    need(disk.f_favail>0)
    ram=ram_ceiling()
    need(live_room()>=assessment.fd_peak['outer'])
    result=phase.prepare(inputs,o,resources,activation,adapter,pc,plan,record,time.time_ns(),assessment)
    snap,_,spare=result
    quota=snap['quota']
    need(quota['gpu_headroom']<=free and quota['disk_headroom']<=disk.f_bavail*disk.f_frsize)
    for stage in spare:
        # A small drop in physical RAM need only reduce available spare.
        spare[stage]-=max(0,assessment.net[stage]-ram)
        need(spare[stage]>=0)
        need(quota['memory_headroom']<=ram-assessment.concurrent[stage])
    o.current(identity)
    need(assessment.end_ns-time.time_ns()>=assessment.full_run_ns)
    return result
