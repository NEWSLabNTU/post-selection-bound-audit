"""Original sole executor, Linux 139 only. No SSH, fallback or periodic work."""
import ctypes, json, os, socket, stat, struct, subprocess, time
from pathlib import Path
from . import handoff as h
from .gate_pc import need, canonical as enc, sha, digest, RUN, START, RELEASE, CHAIN
from .builder import run as NEXT

OLD=h.HOME/RUN
from .terminal07 import BASE,guard,verify,TRANSFER
RES=BASE/'reserved'
ENV={'PATH':'/usr/bin:/bin','LC_ALL':'C'}
def private(p):
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(a.st_mode) and
         a.st_uid==os.getuid() and a.st_mode&0o077==0)

def read(p):
    need(p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        a=os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_uid==os.getuid()
             and a.st_size<=1048576 and not a.st_mode&0o022)
        raw=f.read(1048577)
        need(len(raw)==a.st_size and os.path.samestat(a,p.lstat()))
        return raw

def parse(raw):
    z=json.loads(raw)
    need(enc(z)==raw and type(z) is dict)
    return z

def absent(*paths):
    for p in paths:
        try:p.lstat()
        except FileNotFoundError:continue
        raise ValueError('conflicting reservation or stop')

def clear():
    guard()
    for root in (BASE,h.J,RES):
        absent(root/'HOLD',root/'COMMON_STOP')
    for root in (h.HOME,Path('/var/tmp'),Path('/mnt/wd/thsxw')):
        absent(root/NEXT)

def reserve(name,data):
    with (RES/name).open('xb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    h.syncdir(RES)

def wait_file(p,mask):
    # Block on kernel publication events. Original EXIT payload belongs to A alone.
    private(p.parent)
    libc=ctypes.CDLL(None,use_errno=True)
    fd=libc.inotify_init1(os.O_CLOEXEC)
    need(fd>=0)
    try:
        for d in {OLD,BASE,RES,p.parent}:
            need(libc.inotify_add_watch(fd,os.fsencode(d),0x8|0x80|0x100|0x400|0x800)>=0)
        clear()
        try:a=p.lstat()
        except FileNotFoundError:pass
        else:
            if a.st_size>0:return
        while True:
            events=os.read(fd,65536)
            need(events)
            i=0
            while i<len(events):
                wd,m,_,n=struct.unpack_from('iIII',events,i)
                name=events[i+16:i+16+n].split(b'\0')[0]
                i+=16+n
                need(wd>=0 and not m&(0x400|0x800|0x4000|0x8000))
                need(name not in (b'HOLD',b'COMMON_STOP'))
                if name==os.fsencode(p.name) and m&mask:
                    clear()
                    need(p.lstat().st_size>0)
                    return
    finally:os.close(fd)

import errno,shutil
def cmd(*args):return subprocess.check_output(args,text=True,env=ENV,timeout=15).strip()
def disk(p,device,rot):
    dev,fs,opts=cmd('findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(p)).split()
    need(dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(','))
    need(cmd('lsblk','-no','ROTA',dev)==rot and os.access(p,os.W_OK|os.X_OK))
    lib=ctypes.CDLL(None,use_errno=True)
    for kind,who in enumerate((os.getuid(),os.getgid())):
        rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
        need(rc==-1 and ctypes.get_errno()==errno.ESRCH)
    need(os.statvfs(p).f_favail>=25000)
    return shutil.disk_usage(p).free


WD=Path('/mnt/wd/thsxw')
def validate_wd():
    need(WD.resolve(strict=True)==WD and WD.is_dir() and WD.stat().st_uid==os.getuid())
    need(not WD.stat().st_mode&0o022 and WD.parent.stat().st_uid==0 and WD.parent.stat().st_mode&0o1000)
    return disk(WD,'/dev/sdb1','1')

def wd_room(wd,home,a):
    return wd>=2*a+23_000_000_000 and home>=32_000_000_000

def room30(p,now,free,busy,ram,credit,minimum,work):
    for k in ('from_ns','expires_ns','duration_ns','host_bytes'):
        if type(p[k]) is not int or p[k]<=0:return False
    if not (p['from_ns']<=now and now+p['duration_ns']<p['expires_ns']):return False
    if p['mode'] not in ('shared','exclusive','group_idle') or p['exclusive'] is not (p['mode']=='exclusive'):return False
    if busy and p['mode']!='shared':return False
    if p['cpu_io_ok'] is not True or p['priority_clear'] is not True:return False
    if p['mode']=='group_idle':
        if p['peak_mib'] is not None or p['margin_mib'] is not None or free<max(12288,minimum):return False
    elif not all(type(p[k]) is int and p[k]>0 for k in ('peak_mib','margin_mib')) or free<max(minimum,p['peak_mib']+p['margin_mib']):return False
    if not 0<=credit<=70*2**30:return False
    return ram>=p['host_bytes']+work-credit

def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def assess30(p,query,uuid,initial):
    import time
    samples=[]
    for i in range(2):
        if i:time.sleep(1)
        row=query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu')
        index,u,driver,free,util=map(str.strip,row.split(','))
        need((index,u,driver)==('0',uuid,'580.105.08'))
        busy=bool(query('--query-compute-apps=pid')) or int(util)>0
        now=time.time_ns()
        ram=available30()
        local=dict(p)
        if not initial:local['duration_ns']=1
        need(p['mode'] in ('shared','exclusive','group_idle'))
        if not room30(local,now,int(free),busy,ram,0,12288,0):return None
        samples.append([row,now,busy,ram])
    return dict(mode=p['mode'],samples=samples)

def resources(p):
    def query(arg):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',arg,
          '--format=csv,noheader,nounits'],env=ENV,text=True,timeout=15).strip()
    row=assess30(p,query,'GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6',True)
    if row is None:return None
    fast,home=disk(Path('/var/tmp'),'/dev/nvme0n1p2','0'),disk(h.HOME,'/dev/sda1','1')
    a=3150786*17113+5858*60
    wd=validate_wd()
    if not wd_room(wd,home,a):return None
    return dict(gpu=row,fast=fast,home=home,wd=wd,storage='WD_BOTH')

class Parent:
    def __init__(self,delta,transfer_sha):
        self.delta,self.transfer_sha=delta,transfer_sha
        self.calls={}
        self.pins={}
    def claim_sole_terminal(self,event):
        private(BASE);private(OLD)
        need(socket.gethostname()=='newslab-server139' and h.D==BASE/'auto139')
        clear()
        absent(h.J,RES,BASE/'clearance.json',BASE/'source'/'release08.json')
        from .custody import review
        review(BASE/'reviews')
        auth=read(BASE/'transfer.json')
        need(sha(auth)==self.transfer_sha)
        a=parse(auth)
        self.supplement=a['supplement']
        need(a==dict(run=RUN,next_run=NEXT,owner='SOLE_139',pc='RETIRED',transfer=TRANSFER,
             delta=self.delta,package08=h.b.PACKAGE08,supplement=self.supplement,issue08='UNUSED',
             review08=a['review08'],scope='PRODUCTION_ONLY_PENDING_CAUSE'))
        need(digest(a['review08']) and sha(read(BASE/'review08'))==a['review08'])
        self.record=verify(self.supplement)
        RES.mkdir(mode=0o700)
        h.syncdir(BASE)
        reserve('transfer',auth)
        return sha(event)
    def direct(self,tag,cmd,argv,**options):
        obj=parse(cmd)
        need(tag not in self.calls and obj['stdin_sha']==sha(options['input']))
        need(tag=='issue08' and argv==['/bin/bash','--noprofile','--norc','-c',obj['command']])
        clear()
        if tag=='issue08':
            need(self.used and self.request['command']==sha(obj['command'].encode())
                 and self.request['stdin_sha']==obj['stdin_sha'])
            self.current()
        reserve(tag+'.before',cmd)
        child=subprocess.run(argv,**options)
        self.calls[tag]=(sha(cmd),obj['start'],child.returncode,sha(child.stdout),sha(child.stderr))
        return child
    def witness(self,tag,st):
        x=parse(st)
        ch,start,rc,out,err=self.calls.pop(tag)
        need((x['start'],x['rc'],x['stdout'],x['stderr'])==(start,rc,out,err))
        self.pins[tag]=(ch,sha(st))
        reserve(tag+'.after',st)
    def wait_verified_decisions(self,event,record):
        msg=enc(dict(delta=self.delta,package08=h.b.PACKAGE08,exception=self.record['review'],event=sha(event),review=sha(record),closed=parse(record)['review']['closed'],
                     run=RUN,next_run=NEXT,nonce=os.urandom(32).hex()))
        reserve('challenge',msg)
        wait_file(BASE/'clearance.json',0x80)
        evidence=read(BASE/'clearance.json')
        reserve('received',evidence)
        from .custody import clearance
        z=clearance(evidence,read(RES/'approval.pins'),msg)
        need(set(z)=={'challenge','science07','facts','valid_from','valid_until','resource'})
        need(z['challenge']==parse(msg) and z['science07']=='NOT_ACCEPTED' and z['resource']=='RESERVED_08')
        self.slot=parse(evidence)['resource']['schedule']
        self.window=z['valid_from'],z['valid_until']
        self.current()
        facts=enc(z['facts'])
        self.decision=enc(dict(event=sha(event),review=sha(record),run=RUN,next_run=NEXT,
            closed=parse(msg)['closed'],science07='NOT_ACCEPTED',common='UNRESOLVED',facts_sha=sha(facts)))
        self.facts=facts
        return self.decision,facts,evidence
    def current(self):
        lo,hi=self.window
        need(type(lo) is type(hi) is int and lo<=time.time()<hi)
        clear()
    def consume_current_grant(self,request):
        z=parse(request)
        need(z['decision']==sha(self.decision) and z['facts']==sha(self.facts))
        self.current()
        need(verify(self.supplement)==self.record)
        site=resources(self.slot)
        if site is None:return None  # caller must park before grant
        site['resource_sha']=parse(read(RES/'approval.pins'))['resource']
        self.current()
        reserve('issue08.once',enc(dict(request=z,site=site)))
        self.request=z
        self.used=True
        return sha(request)

def serve(delta,transfer_sha):
    # Sole externally authenticated executor must verify this code before import.
    need(digest(delta) and digest(transfer_sha))
    os.umask(0o077)
    private(BASE)
    parent=Parent(delta,transfer_sha)
    return h.on_terminal(parent,BASE/'source',BASE/'reviews',delta)