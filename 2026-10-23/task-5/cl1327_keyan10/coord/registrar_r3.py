"""241 WF-O only. Original 10 registrar calls before any claim. No product opens."""
from pathlib import Path
import os, resource, socket, stat, subprocess, time
G=2**30
HOME=Path('/home/thsxw')
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
def need(x):
    if not x:raise RuntimeError('WF-O admission held')
def run(*args):
    return subprocess.check_output(args,timeout=15,stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,env=dict(PATH='/usr/bin:/bin',LC_ALL='C')).decode().strip()
def card():
    def get(key):
        return run('/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits')
    a=[s.strip() for s in get('gpu=index,uuid,name,driver_version,memory.free,utilization.gpu').split(',')]
    need(a[:4]==['0',GPU,'NVIDIA GeForce RTX 5090','610.57.04'])
    rows=get('compute-apps=pid,used_gpu_memory').splitlines()
    active=[list(map(int,x.split(','))) for x in rows]
    return dict(info=a,active=active,at=time.time_ns())
def sample_k6():
    # Only the authenticated original. No mmap credit, no credit for file RSS.
    p=Path('/proc/531296')
    def identity():
        st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        if st[0] in (b'Z',b'X'):raise Closing()
        need(p.stat().st_uid==1000090)
        need(int(st[1])==531294 and int(st[19])==14688333)
    if not p.exists():
        if Path('/proc/531294').exists():raise Closing()
        return settled_k6()
    identity()
    marks={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in (p/'status').read_text().splitlines())
           if k in ('VmRSS','RssAnon','RssShmem','VmSwap')}
    need(0<=marks['RssAnon']<=marks['VmRSS']<=32*G and marks['RssShmem']==marks['VmSwap']==0)
    banks={}
    for f in (p/'fd').iterdir():
        try:
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
        except FileNotFoundError:continue
        v=f.stat()
        need(os.readlink(f)=='/memfd:k6-rows (deleted)' and stat.S_ISREG(v.st_mode))
        need(v.st_uid==1000090 and v.st_size==9686609744)
        banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
    identity()
    if len(banks)<3:raise Closing()
    need(len(banks)==3)
    credit=sum(banks.values())+marks['RssAnon']
    return dict(active=True,anon=marks['RssAnon'],bank=sum(banks.values()),increment=70*G-credit)
def preflight():
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    a=card()
    dev,fs,opts=run('/usr/bin/findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(HOME)).split()
    need((dev,fs)==('/dev/sdb1','ext4') and 'rw' in opts.split(',') and 'quota' not in opts)
    v=os.statvfs(HOME)
    need(v.f_bavail*v.f_frsize>=26*G and v.f_favail>=36000 and not v.f_flag & os.ST_RDONLY)
    soft=resource.getrlimit(resource.RLIMIT_NOFILE)[0]
    room=soft-len(os.listdir('/proc/self/fd'))
    need(room>=256 and os.access(HOME,os.W_OK|os.X_OK))
    price=once_k6()
    mem={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    need(mem['SwapTotal']==0)
    available=mem['MemAvailable']
    base=Path('/sys/fs/cgroup')
    sub,=[s[4:] for s in Path('/proc/self/cgroup').read_text().splitlines() if s.startswith('0::/')]
    cur=base/sub
    need(cur.resolve(strict=True)==cur and (cur==base or base in cur.parents))
    while True:
        for n in ('memory.high','memory.max'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':available=min(available,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:break
        cur=cur.parent
    # E9's WF commitment is the same 24 GiB, charged once. Reserve 4 more
    # for variation in MTR and other work. Keep original resource taps intact.
    other=price['increment']
    b=card()
    if abs(int(a['info'][4])-int(b['info'][4]))>4096:raise Closing()
    return dict(at=time.time_ns(),gpu=[a,b],free=available,k6=price,fd_room=room,
        disk=v.f_bavail*v.f_frsize,inodes=v.f_favail,
        budget=dict(memory=24*G,other_ram=other,reserve=4*G,disk=10*G,other_disk=16*G,
                    inodes=18000,other_inodes=18000,fd=256,seconds=14400))

import hashlib,types,json,base64,sys
ROOT=Path('/home/thsxw/WF_COORD27R')
CONTRACT='d1695885e979b8b357967c54382e61224e0a809c3e08cd8ea421a16bbde83381'
def need(ok):
    if not ok:raise RuntimeError('retain WF-O order')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def read(p,h):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(s.st_uid==1000090 and s.st_nlink==1 and 0<s.st_size<=96*1024**2)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.path.samestat(s,os.fstat(f.fileno())))
        b=f.read()
        need(os.fstat(f.fileno()).st_ctime_ns==s.st_ctime_ns==p.lstat().st_ctime_ns)
    need(sha(b)==h and len(b)==s.st_size)
    return b
OLDROOT=HOME/'WF_COORD26C'
LINK=HOME/'WF_O_LINK24'/'state'
OLD='WF-O-CL1307-a01-coord26c'
class Closing(Exception):pass

def settled_k6():
    # No early credit when banks are closing, nor in the reap interval.
    base=HOME/'womd_recv_v1/DenseTNT_CL1324_E9_a02'
    def exact(k):
        p=base/k
        if not os.path.lexists(base/(k+'.done')):raise Closing()
        s=p.lstat()
        need(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p and 0<s.st_size<=65536)
        return json.loads(read(p,sha(p.read_bytes())))
    s=json.loads(read(base/'spawn','da021fa24a96a22a82f6c0df0a460d0e6ea916b2234c187a4935f82c48c0337e'))
    x=exact('outer')
    need(x['pid']==531296 and x['outer']==531294 and x['event']=='3179f85de55911eca0c918e4aecf09a6d24ab2024ce86118bd485ad31d1949b6')
    need(all(x[k]==s[k] for k in ('pid','outer','event','argv')) and type(x['rc']) is int)
    need(not os.path.lexists('/proc/531296') and not os.path.lexists('/proc/531294'))
    return dict(active=False,increment=0)

def once_k6():
    try:return sample_k6()
    except (FileNotFoundError,ProcessLookupError,Closing,KeyError):
        # Called also under the issuer lock. Avoid any credit until a new
        # complete observation. The admission loop handles Closing before lock.
        raise Closing()

def k6():
    # Bridge only. No re-entry and no modification of its lock. The caller
    # remeasures site memory and checks room/time after this call.
    deadline=time.monotonic_ns()+90*10**9
    while True:
        need(time.time_ns()+(14400+10)*10**9<BRIDGE_END and time.monotonic_ns()<deadline)
        try:price=once_k6()
        except Closing:
            time.sleep(2)
            continue
        need(time.time_ns()+14400*10**9<BRIDGE_END)
        return price

def predecessor():
    tm=('/usr/bin/tmux','-N','-L','WFO1307a01')
    pane=lambda:run(*tm,'display-message','-p','-t','%3','#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{window_panes}|#{session_windows}|#{pane_dead}|#{pane_dead_status}').split('|')
    def evidence():
        read(OLDROOT/'registrar.py','caa46129adfcc132cafdc1d53f2afe8911bbdd04537f10bbecf50756e30552a1')
        read(OLDROOT/'LAYOUT.json','4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d')
        read(OLDROOT/'event26.json','24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c')
    evidence()
    announced=False
    while True:
        need(time.time_ns()<1797614307965364500)
        if os.path.lexists(LINK/'REGISTRAR25'):
            print('PREDECESSOR_HAS_CLAIM',flush=True)
            return False
        a=pane()
        need(a[:6]==[OLD,'503573','%3','3289404','1','1'])
        if a[6]=='1':
            # A dead pane can precede publication of pane_dead_status.
            while a[7]=='':
                need(time.time_ns()<1797614307965364500)
                time.sleep(15)
                a=pane()
                need(a[:7]==[OLD,'503573','%3','3289404','1','1','1'])
            if os.path.lexists(LINK/'REGISTRAR25'):return False
            need(a[6:]==['1','47'] and not os.path.lexists('/proc/3289404'))
            break
        need(a[6]=='0')
        if not announced:
            pp=Path('/proc/3289404')
            try:
                tick=int((pp/'stat').read_bytes().rsplit(b')',1)[1].split()[19])
                need(tick==16066735 and sha((pp/'cmdline').read_bytes())=='b1b5d78c23e0bc8f71675cc189e835f09fda2384ec0377a88285c357f2ea24b3')
            except FileNotFoundError:
                time.sleep(1);continue
            print('PASSIVE_PREDECESSOR',time.time_ns(),os.getpid(),flush=True)
            announced=True
        time.sleep(20)
    evidence()
    rows=run(*tm,'capture-pane','-p','-J','-S','-','-t','%3').splitlines()
    fault,=[x for x in rows if x.startswith('WF26C_ADMIN_FAULT ')]
    _,kind,stack=fault.split(' ',2)
    parts=json.loads(stack)
    need(parts[0]==['registrar.py','<module>',197])
    frames=[(name,i) for file,name,i in parts if file=='registrar.py']
    timeout=frames[1:]==[('main',176),('need',87)] and time.time_ns()>=1797614307965364500-14520*10**9
    low=frames[1:] in ([('main',177),('preflight',76),('need',87)],[('main',177),('preflight',77),('need',87)])
    drain=frames[1:4]==[('main',177),('preflight',57),('k6',28)] or frames[1:4]==[('main',177),('preflight',57),('k6',44)]
    reap=frames[1:3]==[('main',177),('preflight',57)] and frames[-2:]==[('identity',25),('need',87)]
    race=frames[1:3]==[('main',177),('preflight',57)] and frames[3][0]=='k6' and kind in ('ProcessLookupError','FileNotFoundError','KeyError')
    need((kind=='RuntimeError' and (timeout or low or drain or reap)) or race)
    if race or drain or reap:
        # Demand actual closure before treating an exit race as resolved.
        while True:
            need(time.time_ns()<1797645420000000000)
            if not os.path.lexists('/proc/531296') and not os.path.lexists('/proc/531294'):
                try:settled_k6();break
                except Closing:pass
            time.sleep(10)
    need(pane()==a)
    print('PREDECESSOR_VERIFIED',time.time_ns(),sha(fault.encode()),flush=True)
    return True

def main():
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and os.getenv('TMUX_PANE'))
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    st=ROOT.lstat()
    need(ROOT.resolve(strict=True)==ROOT and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
    need(sys.argv==[str(ROOT/'registrar.py')])
    order=os.environ.pop('WFO241_AUTHENTICATED_ORDER')
    raw=read(ROOT/'event26.json',order)
    ev=json.loads(raw)
    need(wire(ev)==raw and set(ev)=={'layout','anchor','decision','originals','allocation'})
    layout=ev['layout']
    lp=read(ROOT/'LAYOUT.json',layout)
    pins=json.loads(lp)
    need(wire(pins)==lp and pins['contract26.py']==CONTRACT)
    read(ROOT/'registrar.py',pins['registrar.py'])
    def module(name):
        p=ROOT/(name+'.py')
        obj=types.ModuleType(name)
        obj.__file__=str(p)
        sys.modules[name]=obj
        exec(compile(read(p,pins[p.name]),str(p),'exec',dont_inherit=True),vars(obj))
        return obj
    need(sha(base64.b64decode(ev['originals']['shared'],validate=True))=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    need(json.loads(base64.b64decode(ev['originals']['custody'],validate=True))['extension']=='e7a3a04b8517b701d4027cd45fd2eb76caec3c7364cde0385a6f1d3cb3b953d8')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==ev['allocation']['boot'])
    need(os.environ['TMUX'].split(',')[:2]==['/tmp/tmux-1000090/WFO1307a01','503573'])
    # No issuer loaded until verified death. A single irreversible handoff.
    if not predecessor():return
    contract=module('contract26')
    b=module('bridge26')
    d=ev['decision']
    decision=wire(d)
    anchor=wire(ev['anchor'])
    original={k:base64.b64decode(v,validate=True) for k,v in ev['originals'].items()}
    need(contract.project({k:d[k] for k in contract.FIELDS},original,pins['FILES.json'],layout)==decision)
    need(contract.anchor_for(decision)==anchor and d['gpu']==GPU)
    need(sha(original['shared'])==contract.OWNER and sha(original['pc_off'])==contract.OFF)
    a=ev['allocation']
    boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    need(a==contract.assignment_fields(decision,anchor,boot,d['from_ns'],d['until_ns']))
    pid=os.getpid()
    def live():
        need(pid==os.getpid() and time.time_ns()<d['until_ns'])
        need(read(ROOT/'event26.json',order)==raw)
    def authenticate(kind,x,y,z):
        live()
        return kind=='WF-O' and (x,y,z)==(anchor,decision,original)
    def assign(leader,x,y):
        live()
        need((x,y)==(anchor,decision) and leader['boot']==boot and leader['pid']==pid)
        pp=Path('/proc/self')
        need(int((pp/'stat').read_bytes().rsplit(b')',1)[1].split()[19])==leader['tick'])
        need(sha((pp/'cmdline').read_bytes())==leader['argv'])
        need(time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
        assignment=wire(dict(a,pid=pid))
        return sha(assignment),assignment
    need(d['from_ns']<=time.time_ns() and time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
    need(os.environ['TMUX'].split(',')[:2]==['/tmp/tmux-1000090/WFO1307a01','503573'])
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t',os.environ['TMUX_PANE'],
        '#{session_name} #{pane_pid} #{pane_dead}')==contract.RUN+'-coord27 '+str(pid)+' 0')
    # First coordinator retained; never resume a formal issue.
    old=HOME/'WF_COORD26'
    read(old/'event26.json','92453f08dee4628d7925d8dd6d8ce1fec1b339fc072de179b8ca692ec060823c')
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%1',
        '#{session_name} #{pid} #{pane_pid} #{pane_dead} #{pane_dead_status}')=='WF-O-CL1307-a01-coord 503573 2548266 1 47')
    for ext in ('.coord','.code','.slot24'):
        need(not os.path.lexists(HOME/'cl131/cl1005_multiobj/heldout'/('HP07-a01'+ext)))
    need(not os.path.lexists(HOME/'cl131/cl1005_multiobj/heldout/pair1303/HP07-a01'))
    read(HOME/('WF_COORD26'+'B')/'event26.json','1c53cb79aba20298caf20d8595e144e7d0e8f6d98cdb6dd8cc2b5ee093144e65')
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%2',
        '#{session_name} #{pid} #{pane_pid} #{pane_dead}')=='WF-O-CL1307-a01-coord26 503573 2979329 1')
    m=b.load('_wf_pre27',b.LINK/'code'/'send24.py',b.SEND)
    b.waiting(m)
    state=b.STATE
    need(all(not os.path.lexists(state/k) for k in ('O.event','O.HOLD','O.handover.json')))
    need(all(not os.path.lexists(LINK/k) for k in ('REGISTRAR25 SCHEDULE25 BRIDGE25 BRIDGE25_HOLD RETURN25 COORD_INTENT COORD_HOLD WF_HOLD COMMITMENT DELIVERY WF_RETURN COORD_RETURN COORD_WAIT COORD_SIGNED COORD_ALLOCATION COORD_ENDORSED COORD_SETTLED').split()))
    budget=d['budget']
    need(budget['memory']==24*G and budget['reserve']==4*G and budget['other_ram']==0)
    # Dynamic K6 charge at admission and again in the bridge. Never repeat a claim.
    start=time.monotonic_ns()
    maxwait=d['until_ns']-time.time_ns()-(budget['seconds']+120)*10**9
    success=False
    announced=False
    while True:
        live()
        need(time.monotonic_ns()-start<maxwait and time.time_ns()+(budget['seconds']+90)*10**9<d['until_ns'])
        try:obs=preflight()
        except Closing:
            success=False
            time.sleep(10)
            continue
        other=obs['k6']['increment']
        required=other+budget['memory']+budget['reserve']
        fits=(obs['free']>required and min(int(x['info'][4]) for x in obs['gpu'])>=sum(d['vram'].values()))
        if fits and success and success==('ok',obs['k6']['active']):
            print('WF27_ADMIT',time.time_ns(),obs['free'],other,required,flush=True)
            break
        if not fits and not announced:
            print('WF27_ROOM',time.time_ns(),obs['free'],other,required,flush=True)
            announced=True
        success=("ok",obs["k6"]["active"]) if fits else False
        time.sleep(5 if fits else 60)
    live()
    global BRIDGE_END
    BRIDGE_END=d["until_ns"]
    body,reply,pin=b.on_slot(layout=layout,anchor=anchor,decision=decision,
        originals=original,authenticate=authenticate,assign=assign,order=order)
    live()
    need(reply['body']==sha(wire(body)) and body['downstream_release'] is False)
    need(body['status']=='O_RECEIVED_ONLY' and len(set(body['exits']))==6)
    print('O_RECEIVED_ONLY',order,reply['body'],pin,flush=True)
if __name__=='__main__':
    try:main()
    except BaseException as err:
        tb=err.__traceback__
        where=[]
        while tb:
            code=tb.tb_frame.f_code
            where.append((Path(code.co_filename).name,code.co_name,tb.tb_lineno))
            tb=tb.tb_next
        print('WF27_ADMIN_FAULT',type(err).__name__,json.dumps(where),flush=True)
        sys.exit(47)
