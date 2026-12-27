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
def k6():
    # Only the authenticated original. No mmap credit, no credit for file RSS.
    p=Path('/proc/531296')
    def identity():
        st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(p.stat().st_uid==1000090 and st[0] not in (b'Z',b'X'))
        need(int(st[1])==531294 and int(st[19])==14688333)
    if not p.exists():
        need(not Path('/proc/531294').exists())
        return dict(active=False,increment=0)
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
    price=k6()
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
    need(min(int(x['info'][4]) for x in (a,b))>=12288)
    need(abs(int(a['info'][4])-int(b['info'][4]))<=4096)
    return dict(at=time.time_ns(),gpu=[a,b],free=available,k6=price,fd_room=room,
        disk=v.f_bavail*v.f_frsize,inodes=v.f_favail,
        budget=dict(memory=24*G,other_ram=other,reserve=4*G,disk=10*G,other_disk=16*G,
                    inodes=18000,other_inodes=18000,fd=256,seconds=14400))

import hashlib,types,json,base64,sys
ROOT=Path('/home/thsxw/WF_COORD26C')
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
        '#{session_name} #{pane_pid} #{pane_dead}')==contract.RUN+'-coord26c '+str(pid)+' 0')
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
        '#{session_name} #{pid} #{pane_pid} #{pane_dead}')=='WF-O-CL1307-a01-coord 503573 2979329 1'.replace('-coord ','-coord26c '))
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
        obs=preflight()
        other=obs['k6']['increment']
        required=other+budget['memory']+budget['reserve']
        fits=(obs['free']>required and min(int(x['info'][4]) for x in obs['gpu'])>=sum(d['vram'].values()))
        if fits and success:
            print('WF26C_ADMIT',time.time_ns(),obs['free'],other,required,flush=True)
            break
        if not fits and not announced:
            print('WF26C_ROOM',time.time_ns(),obs['free'],other,required,flush=True)
            announced=True
        success=fits
        time.sleep(5 if fits else 60)
    live()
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
        print('WF26C_ADMIN_FAULT',type(err).__name__,json.dumps(where),flush=True)
        sys.exit(47)
