"""Original sole executor, Linux 139 only. No SSH, fallback or periodic work."""
import ctypes, json, os, socket, stat, struct, subprocess, time
from pathlib import Path
from . import handoff as h
from .gate_pc import need, canonical as enc, sha, digest, RUN, START, RELEASE, CHAIN
from .builder import run as NEXT

OLD=h.HOME/RUN
BASE=h.HOME/'MT139-CL1311-07-a01.CL1324'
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
    for root in (OLD,BASE,h.J):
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
        for d in {OLD,BASE,p.parent}:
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

def resources():
    def query(arg):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',arg,
          '--format=csv,noheader,nounits'],env=ENV,text=True,timeout=15).strip()
    row=query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu')
    i,u,d,f,t=map(str.strip,row.split(','))
    need((i,u,d)==('0','GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6','580.105.08'))
    need(int(f)>=12288 and int(t)==0 and not query('--query-compute-apps=pid'))
    fast,home=disk(Path('/var/tmp'),'/dev/nvme0n1p2','0'),disk(h.HOME,'/dev/sda1','1')
    a=3150786*17113+5858*60
    need(home>=a+44000000000+(0 if fast>=a+11000000000 else a+11000000000))
    return dict(gpu=row,fast=fast,home=home)

class Parent:
    def __init__(self,delta,signers):
        self.delta,self.signers=delta,signers
        self.calls={}
        self.pins={}
    def verify(self,raw,role):
        packet=parse(raw)
        need(set(packet)=={'body','signature'})
        data=enc(packet['body'])
        fds=[]
        try:
            for blob in (self.signers,packet['signature'].encode('ascii')):
                fd=os.memfd_create('public')
                fds.append(fd)
                need(os.write(fd,blob)==len(blob))
                os.lseek(fd,0,0)
            subprocess.run(['/usr/bin/ssh-keygen','-Y','verify','-f','/proc/self/fd/%d'%fds[0],
               '-I',role,'-n','MT139-CL1324-'+role,'-s','/proc/self/fd/%d'%fds[1]],
               pass_fds=fds,input=data,env=ENV,check=True,capture_output=True,timeout=15)
        finally:
            for fd in fds:os.close(fd)
        return packet['body']
    def claim_sole_terminal(self,event):
        private(BASE);private(OLD)
        need(socket.gethostname()=='newslab-server139')
        clear()
        absent(h.J,BASE/'clearance.json',BASE/'source'/'release08.json')
        need(not list((BASE/'source').glob(h.TAG+'.*')))
        auth=read(BASE/'transfer.json')
        need(self.verify(auth,'executor')==dict(event=parse(event),delta=self.delta,
             original_start=START,original_release=RELEASE,pc='RETIRED',
             terminal='UNUSED',issue08='UNUSED',owner='SOLE_139'))
        RES.mkdir(mode=0o700)
        h.syncdir(BASE)
        try:
            reserve('transfer',auth)
            wait_file(OLD/'EXIT',0x8)
            need((OLD/'CLOSED.json').is_file())
            clear()
        except BaseException:
            reserve('HOLD',enc(dict(phase='exit',time=h.now())))
            raise
        return sha(event)
    def direct(self,tag,cmd,argv,**options):
        obj=parse(cmd)
        need(tag not in self.calls and obj['stdin_sha']==sha(options['input']))
        need(argv==(h.g.COMMAND.split() if tag==h.TAG else
              ['/bin/bash','--noprofile','--norc','-c',obj['command']]))
        need(tag in (h.TAG,'issue08'))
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
    def authenticate_capture(self,tag,command,source):
        need((tag,command,source)==(h.TAG,h.g.COMMAND,h.g.TERMINAL_SHA))
        return self.pins.pop(tag)
    def wait_verified_decisions(self,event,record):
        msg=enc(dict(event=sha(event),review=sha(record),closed=parse(record)['review']['closed'],
                     run=RUN,next_run=NEXT,nonce=os.urandom(32).hex()))
        reserve('challenge',msg)
        wait_file(BASE/'clearance.json',0x80)
        evidence=read(BASE/'clearance.json')
        reserve('received',evidence)
        z=self.verify(evidence,'coordinator')
        need(set(z)=={'challenge','science07','facts','valid_from','valid_until','resource'})
        need(z['challenge']==parse(msg) and z['science07']=='PASS' and z['resource']=='RESERVED_08')
        self.window=z['valid_from'],z['valid_until']
        self.current()
        facts=enc(z['facts'])
        self.decision=enc(dict(event=sha(event),review=sha(record),run=RUN,next_run=NEXT,
            closed=parse(msg)['closed'],science07='PASS',common='COMMON_CLEAR',facts_sha=sha(facts)))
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
        site=resources()
        self.current()
        reserve('issue08.once',enc(dict(request=z,site=site)))
        self.request=z
        self.used=True
        return sha(request)

def serve(delta,signers_sha):
    # Sole externally authenticated executor must verify this code before import.
    need(digest(delta) and digest(signers_sha))
    os.umask(0o077)
    private(BASE)
    pins=read(BASE/'allowed_signers')
    need(sha(pins)==signers_sha)
    parent=Parent(delta,pins)
    return h.on_terminal(parent,BASE/'source',BASE/'reviews',delta)

