from pathlib import Path
import os,sys,stat,pwd,json,hashlib,time,resource,socket,signal,subprocess,re
D=Path(__file__).parent
PY='/usr/bin/python3'
ORDER=('export','receive')
OWNER='5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b'
REQUEST='fada3b3a1552231d153454181ff7cfb802c73a838c78736ba0b5a56d0ffee7ac'
DECISION='c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a'
FOLLOWUP='81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493'
PRIOR='d3e469e426a7ae328b9a6f1be47a8e40206a62f26893a4836e9cf9558a79d4e5'
SAMPLE='ab117e6eec9923b5e8cfef06b705346b4e4afa1f28a56a2044ab0fe6904176b4'
ROUTE='pc-pipes-tls13'
def need(q):
    if not q:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def now():return time.time_ns()
def guard(p,folder=False):
    t=p.lstat()
    need(p.resolve(strict=True)==p and t.st_uid==os.geteuid())
    need(stat.S_IMODE(t.st_mode)==(0o700 if folder else 0o600))
    need(stat.S_ISDIR(t.st_mode) if folder else stat.S_ISREG(t.st_mode) and t.st_nlink==1)
def read(n):
    p=D/n
    guard(p)
    return p.read_bytes()
def obj(n):return json.loads(read(n))
def save(n,x):
    b=wire(x)
    fd=os.open(D/n,os.O_EXCL|os.O_CREAT|os.O_WRONLY|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(fd)
    guard(D/n)
    d=os.open(D,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(d)
    finally:os.close(d)
    return sha(b)
def publish_marker(name,expected):
    # Same directory, exclusive temporary, atomic RENAME_NOREPLACE. No cleanup on failure.
    import ctypes
    need(name in ('offer','shell','pair'))
    final=name+'.ready'
    tmp=final+'.pending'
    d=os.open(D,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        root=os.fstat(d)
        need(root.st_uid==os.geteuid() and stat.S_IMODE(root.st_mode)==0o700 and D.resolve(strict=True)==D)
        def verify(n):
            t=os.stat(n,dir_fd=d,follow_symlinks=False)
            need(stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600)
            need(t.st_uid==os.geteuid() and t.st_nlink==1 and t.st_size==len(expected))
            need((t.st_dev,t.st_ino)==(original.st_dev,original.st_ino))
        fd=os.open(tmp,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o600,dir_fd=d)
        with os.fdopen(fd,'wb') as f:
            need(f.write(expected)==len(expected))
            f.flush()
            os.fsync(fd)
            original=os.fstat(fd)
        verify(tmp)
        rename=ctypes.CDLL(None,use_errno=True).renameat2
        rename.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint)
        rename.restype=ctypes.c_int
        need(rename(d,os.fsencode(tmp),d,os.fsencode(final),1)==0)
        os.fsync(d)
        verify(final)
    finally:os.close(d)
def await_obj(n):
    need(n=='pair')
    while not os.path.lexists(D/(n+'.ready')):time.sleep(0.2)
    marker=obj(n+'.ready')
    data=read(n)
    need(sha(data)==marker)
    return json.loads(data)
def publish(n,x):
    need(n in ('offer','shell'))
    publish_marker(n,wire(save(n,x)))
def pre():
    global role,root,config,area,grant,manifest,approval,site,custody,entry,link
    mode,role,manifest,approval=sys.argv[1:]
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    guard(D,True)
    need(role in ORDER and sys.executable==PY and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and 'SSLKEYLOGFILE' not in os.environ)
    need(sha(read('DEPLOY.json'))==manifest and sha(read('grant'))==approval)
    guard(D/'cl1312_wf_restricted_handoff',True)
    for n,h in obj('DEPLOY.json').items():need(sha(read(n))==h)
    grant=obj('grant')
    need(grant['deployment']==manifest and grant['owner']==OWNER and grant['request']==REQUEST and grant['decision']==DECISION)
    need(grant['unit']=='WF-A-CL1312-a01' and grant['attempt']==1 and grant['purpose']=='custody_only')
    need(grant['issued']<=now()+30*10**9 and now()<grant['issued']+900*10**9)
    review=read('independent')
    need(sha(review)==grant['review'])
    need(grant['route']==ROUTE and grant['sample']==SAMPLE and grant['prior']==PRIOR and grant['followup']==FOLLOWUP)
    need(review.strip()==wire(dict(result='PASS',unit='WF-A-CL1312-a01',scope='WF-A-only',chain=grant['package'],
        deployment=manifest,owner=OWNER,request=REQUEST,decision=DECISION,followup=FOLLOWUP,
        route=ROUTE,sample=SAMPLE,prior=PRIOR,blocking_findings=[])))
    config=obj('hosts.json')
    site=config[role]
    root=Path(site['root'])
    need(root.resolve(strict=True)==root and D==root/site['code'])
    need(socket.gethostname()==site['host'] and Path.cwd()==D)
    area=root/site['unit']
    sys.path.insert(0,str(D))
    import capacity
    import cipher as link
    from cl1312_wf_restricted_handoff import custody, entry
    admit()
    if mode in ('outer','watch','transport'):
        for fd in (3,4):
            typ=os.fstat(fd).st_mode
            need(stat.S_ISFIFO(typ) or stat.S_ISSOCK(typ))
        need(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
        need(all(os.readlink('/proc/self/fd/'+str(i))=='/dev/null' for i in range(3)))
    return mode

def admit():
    import capacity
    need(not os.path.lexists(area))
    actual=capacity.observe(str(root))
    need(actual['free']>=2**30 and actual['inodes']>=128)
    need({k:v for k,v in actual.items() if k not in ('free','inodes')}==site['observed'])
    need(actual['fs']=='ext4' and actual['quota']==[[-1,3],[-1,3]] and actual['opts']=='rw,relatime')
    need(actual['safe'] and actual['own'] and actual['writable'])
    return actual

def run_wait(label,argv):
    start=now()
    with subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
                          close_fds=True,pass_fds=(3,4)) as p:
        os.close(3)
        os.close(4)
        rc=p.wait()
        result=dict(label=label,waiter=os.getpid(),parent=os.getppid(),pid=p.pid,argv=argv,start=start,end=now(),rc=rc,grant=approval)
        if label=='shell':publish(label,result)
        else:save(label,result)
        need(rc==0)

def command(mode):
    return [PY,'-ISB',str(D/'run.py'),mode,role,manifest,approval]

class Issuer:
    def __init__(self,rx,tx,channel):
        self.rx,self.tx,self.channel=rx,tx,channel
        self.checked=False
    def verify_channel(self,r,rx,tx,pin):
        need(not self.checked and (role,self.rx,self.tx,custody.PIN)==(r,rx,tx,pin))
        need(obj('connected')['channel']==self.channel and obj('connected')['transport']==os.getppid())
        self.checked=True
        return True
    def authenticate_originals(self,b,keys):
        need(self.checked and keys==custody.COMMON and not hasattr(self,'scope'))
        self.scope=b
        s=json.loads(b)
        z=custody.bindings()
        need(s==dict(run=custody.RUN,model='Wayformer',dataset='WOMD',role=role,seed=None,unit=role,
                    purpose='custody_only',host=site['host'],src=str(custody.SRC),dst=str(custody.DST),
                    binding=custody.PIN,complete=z['complete'],disposition=z['disposition'],module=z['module'],
                    addendum=z['addendum'],pid=os.getpid(),attempt=1))
        need(sha(read('grant'))==approval and sha(read('independent'))==grant['review'])
        need(sha(read('DEPLOY.json'))==manifest and approval==obj('connected')['grant'])
        self.ev=dict(owner_transfer=OWNER,review=grant['review'],deployment=manifest,
            isolation=save('isolation',dict(observed=admit(),uid=os.getuid(),pid=os.getpid(),at=now(),grant=approval)),
            parent=sha(read('run.py')),transport=self.channel)
        return self.ev.copy()
    def reserve_or_join_exact_unit(self,b,e):
        need(b==self.scope and e==self.ev)
        return save('reserved',dict(at=now(),grant=approval,scope=sha(b),evidence=e,channel=self.channel))
    def retain_admin(self,b):
        guard(area,True)
        for n in ('claim','done'):guard(area/(role+'.'+n))
        c=(area/(role+'.claim')).read_bytes()
        need(wire(json.loads(c)['scope'])==self.scope)
        need((area/(role+'.done')).read_bytes()==b)
        need(json.loads(b)==dict(unit=role,claim=sha(c),bindings=custody.PIN,files=custody.bindings()['files']))
        save('receipt',dict(claim=c.decode(),done=b.decode(),at=now()))
        return True

def relay(endpoint,rd,wr):
    def pump_in(count=None):
        while count!=0:
            b=endpoint.incoming.read(65536 if count is None else count)
            if not b:
                need(count is None)
                os.close(wr)
                return
            custody.send(wr,b)
            if count is not None:count-=len(b)
    def pump_out():
        while True:
            b=os.read(rd,65536)
            if not b:break
            endpoint.outgoing.write(b)
        os.close(rd)
        endpoint.outgoing.close()
    if role=='receive':
        endpoint.outgoing.write(custody.exact(rd,33))
        pump_in()
        pump_out()
    else:
        pump_in(33)
        pump_out()
        pump_in()
    endpoint.finish()

def transport():
    signal.alarm(480)
    os.set_inheritable(3,False)
    os.set_inheritable(4,False)
    offer=link.Offer(source=role=='export',identities=[config[r]['host'] for r in ORDER],
            pair=approval,seed=0,limits=[6*(16*1024*1024+8)+33,66],seconds=475)
    start_record=obj('start')
    need(start_record['grant']==approval and start_record['argv']==command('outer'))
    publish('offer',dict(public=offer.public,pid=os.getpid(),supervisor=start_record['pid'],watch=os.getppid(),grant=approval,at=now()))
    pair=await_obj('pair')
    need(pair[role]==offer.public and set(pair)==set(ORDER))
    ch=sha(wire([pair[r] for r in ORDER]))
    endpoint=offer.connect_once(pair[ORDER[1-ORDER.index(role)]],3,4)
    need(endpoint.channel==ch and endpoint.authenticated_pair(approval,0,role=='export'))
    save('connected',dict(transport=os.getpid(),at=now(),grant=approval,channel=ch))
    rx,wr=os.pipe()
    rd,tx=os.pipe()
    start=now()
    pid=os.fork()
    if pid==0:
        try:
            signal.alarm(450)
            os.close(wr)
            os.close(rd)
            endpoint.sock.close()
            entry.move(Issuer(rx,tx,ch),role=role,rx=rx,tx=tx)
        except BaseException:os._exit(41)
        os._exit(0)
    os.close(rx)
    os.close(tx)
    try:
        relay(endpoint,rd,wr)
    except BaseException:
        endpoint.sock.close()
        for fd in (rd,wr):
            try:os.close(fd)
            except OSError:pass
        raise
    finally:
        child,status=os.waitpid(pid,0)
        rc=os.waitstatus_to_exitcode(status)
        save('process',dict(waiter=os.getpid(),pid=child,raw=status,rc=rc,start=start,end=now(),grant=approval))
        need(child==pid and rc==0)

def main():
    mode=pre()
    if mode=='inspect':
        print(wire(dict(manifest=manifest,approval=approval,site=admit(),command=command('outer'))).decode())
    elif mode=='outer':
        signal.alarm(540)
        need(all(os.readlink('/proc/self/fd/'+str(i))=='/dev/null' for i in range(3)))
        save('start',dict(pid=os.getpid(),grant=approval,at=now(),argv=command('outer')))
        run_wait('shell',['/bin/bash','--noprofile','--norc','-c','"$@"; result=$?; exit "$result"','WF-A',*command('watch')])
    elif mode=='watch':
        signal.alarm(510)
        run_wait('transport',command('transport'))
    elif mode=='transport':transport()
    else:raise ValueError()
if __name__=='__main__':
    try:main()
    except BaseException:os._exit(42)
