"""Original detached operator only. Independent dossier pin and private directory FD.
No signer, shell, service, launch on import, override, new attempt number or recovery."""
import os,sys,stat,pwd,socket,time,resource,signal,subprocess,json,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
A,I,B='B3-source','B3-intake','B4'
PY={A:'/usr/bin/python3',I:'/usr/bin/python3',B:'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
FOLLOW='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
def need(v):
    if not v:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def cmdline(args):return sha(b''.join(os.fsencode(x)+b'\0' for x in args))
def actual():return sha(Path('/proc/self/cmdline').read_bytes())
def checked(fd,r,pin):
    need(r in PY and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()==('newslab-118-server' if r==A else 'newslab-server-241'))
    need(sys.executable==PY[r] and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(len(pin)==64 and set(pin)<=set('0123456789abcdef'))
    a=os.fstat(fd)
    need(stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700 and a.st_uid==os.getuid())
    f=os.open('DenseTNT-LAB-'+r+'-dossier',os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd)
    with os.fdopen(f,'rb') as fp:
        st=os.fstat(f)
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o600)
        data=fp.read()
    need(sha(data)==pin)
    d=json.loads(data)
    e,t,p=d['evidence'],d['release'],d['plan']
    need(d['authority14']==FOLLOW and e['journal']==[a.st_dev,a.st_ino])
    need(p['stage']==r==t['role'] and e['no_retry'] is True and e['prior']=='unspent')
    need(time.time()<e['issue_by']<=t['expiry']<=time.time()+86400)
    need(t['expiry']<=d['valid_through'] and d['site_pass'] is True and d['hold'] is False)
    need(d['detached'] is True and d['original_register'] is True)
    # The trusted operator pins this exact closed source tree before invoking either process.
    need(HERE==Path(d['code_root']) and HERE.stat().st_uid==os.getuid())
    files=e['code_files']
    need(str(HERE/'parent14.py') in files and str(HERE/'binding14.py') in files)
    for f,h in files.items():
        u=Path(f)
        need(u.is_relative_to(HERE) and u.resolve(strict=True)==u and u.is_file() and sha(u.read_bytes())==h)
    need(all(not x.is_symlink() and (x.is_dir() or str(x) in files) for x in HERE.rglob('*')))
    sys.path.insert(0,str(HERE))
    from profile13 import ident,pinned,ROUTE
    from registry_ab import OWNER,REQUEST,DECISION,SCOPE,FOLLOW as PREVIOUS
    from bridge.admission import PINS
    need(ident(d)==pin and ident(t)==d['release_pin'] and ident(e)==t['local_evidence'])
    need(ident(p)==t['plan']==e['plan'] and ident(files)==p['code']==e['code'])
    need(e['binding']==[OWNER,DECISION,REQUEST,SCOPE,PREVIOUS] and p['pins']==PINS)
    need(p['route']==e['route']==ROUTE and e['originals_retained'] and e['CL1205_retained'])
    for key in ('review','authority','chain','entry','environment','evidence','code'):
        pinned(p[key]);need(e[key]==p[key])
    need(sha(Path(PY[r]).resolve(strict=True).read_bytes())==e['python_sha'])
    return d

def requirements(d,r):
    import vault
    from profile13 import ident,pinned,ROUTE,SEEDS
    t,p,e,pair=d['release'],d['plan'],d['evidence'],d['pair']
    need(ident(pair)==t['pair_pin'] and pair['plans']==e['paired_plans'])
    need(pair['route']==ROUTE and set(pair['commands'])=={A,I})
    need(pair['commands'][r]==t['command'] and pair['plans'][r]==ident(p))
    need(pair['pairs']==p['pair'] and set(p['pair'])==set(map(str,SEEDS)))
    need(type(pair['timeout']) is int and 0<t['expiry']-time.time()<=pair['timeout']<=86400)
    need(t['timeout']==pair['timeout'] and t['no_other_route'] is True)
    cap=d['drive']
    need(ident(cap)==t['drive_capacity_proof'] and cap['through']>=t['expiry'])
    need(cap['effective']==t['drive_budget'] and cap['scope']==ROUTE)
    for k in ('effective','overhead','competing'):
        need(type(cap[k]) is int and cap[k]>=0)
    need(cap['overhead']>0 and min(vault.domain(),cap['effective'])>=51420000000+cap['overhead']+cap['competing'])
    pinned(cap['quota_and_load'])
    need(cap['all_three_seconds']>0 and cap['all_three_seconds']<=t['expiry']-e['issue_by'])
    pinned(cap['timing_evidence'])

def admit(fd,r,d):
    """Original non-consuming checks before any offers. Repeat inside existing guarded entry."""
    from entry_ab import Admin
    from operator_ab import Operator
    from registry_ab import Registry
    from bridge.transfer import SIZE
    from profile13 import ident
    e,t,p=d['evidence'],d['release'],d['plan']
    auth=Operator(r,d['release_pin'],t,fd,None)
    ctx=Admin(auth,r,p,e)
    obs=ctx.observe()
    reg=Registry(ctx,r,p,obs)
    need(reg.confirm_unspent_and_no_prior_output(p,obs))
    if r==I:
        b=obs['block']
        need(t['rounded_per_seed']==((SIZE+b-1)//b)*b)
        need(min(obs['available'],obs['remaining_quota'])>=3*t['rounded_per_seed']+p['leave']+p['index_and_peak'])
        need(obs['free_inodes']>=9+p['reserved_inodes'])
        need(all(type(x) is int and x>0 for x in (p['leave'],p['reserved_inodes'],p['index_and_peak'],*p['remaining_extra'].values())))
    if r!=B:need(reg.verify_channel_and_both_roles(p,obs))
    need(time.time()<e['issue_by'])

def worker(fd,r,pin,ppid):
    d=checked(fd,r,pin)
    from binding14 import barrier,prefix
    from registry_ab import prior,write_once
    from profile13 import ident,pinned
    from operator_ab import entry
    t,p,e=d['release'],d['plan'],d['evidence']
    tag=prefix(r)
    s=prior(fd,tag+'parent')
    need(s['pin']==pin and s['pid']==os.getppid()==ppid and actual()==t['command']==s['worker'])
    if r==B:
        a=prior(fd,'DenseTNT-LAB-A-accepted')
        need(ident(a)==d['accept_pin'] and e['A_close']==a['summary'])
        need(t['reconciled']==ident(a['summary']) and (t['source'],t['intake'])==(a['source'],a['intake']))
        need(t['provider_absent'] is True and p['scope']=='unlabelled-inputs-only')
        need(ident(d['basis'])==p['basis'] and d['basis']['model']=='DenseTNT')
        import r9_input
        from bridge.reader import R9,PRIMITIVES
        need(sha(Path(r9_input.__file__).read_bytes())==R9 and sha(Path(r9_input.r.__file__).read_bytes())==PRIMITIVES)
        admit(fd,r,d)
        signal.setitimer(signal.ITIMER_REAL,max(.001,t['expiry']-time.time()))
        h=entry(r,d['release_pin'],t,fd,p,e,basis=d['basis'],adapter=r9_input)
        pinned(h)
        need(prior_close(fd,h,p))
        write_once(fd,tag+'end',dict(result=h,supervisor=os.getpid(),when=time.time_ns(),hold=False))
    else:
        import site_parent
        requirements(d,r)
        admit(fd,r,d)
        h=site_parent.supervise(r,d['release_pin'],t,fd,p,e,d['pair'],barrier(fd,r,d['pair'],t['expiry']))
        need(ident(prior(fd,tag+'end'))==h)
    need(time.time()<t['expiry'] and os.getppid()==ppid)

def prior_close(fd,h,p):
    from registry_ab import prior
    from profile13 import ident
    j=os.open('DenseTNT-CL1312-B4',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)
    try:x=prior(j,'0-B4-close')
    finally:os.close(j)
    return x['plan']==ident(p) and x['hash']==h==ident(x['body']) and set(x['body']['ledgers'])==set(p['intakes'])

def run(fd,r,pin):
    """Called exactly once in the original detached Python parent after independent authorization."""
    os.umask(0o077)
    d=checked(fd,r,pin)
    from binding14 import prefix,journal
    from registry_ab import prior,write_once
    from profile13 import ident
    t=d['release']
    tag=prefix(r)
    args=[PY[r],'-I','-B',str(HERE/'parent14.py'),r]
    need(actual()==d['parent_command'] and cmdline(args)==t['command'])
    need(d['session']==os.environ['TMUX_PANE'] and os.environ['TMUX'])
    write_once(fd,tag+'parent',dict(pid=os.getpid(),pin=pin,command=actual(),worker=t['command'],
                                     expiry=t['expiry'],when=time.time_ns()))
    x=dict(role=r,parent=os.getpid(),hold=True,command=t['command'],pid=None,rc=None)
    try:
        env=dict(PATH='/usr/bin:/bin',HOME='/home/thsxw',LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='',
                 OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
        log=os.open(tag+'private-log',os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,0o600,dir_fd=fd)
        with os.fdopen(log,'wb') as out:
            with subprocess.Popen(args,pass_fds=(fd,),env=env,cwd=HERE,stdin=subprocess.PIPE,
                                  stdout=out,stderr=subprocess.STDOUT) as child:
                x['pid']=child.pid
                child.communicate(json.dumps([fd,pin,os.getpid()]).encode())
                x['rc']=child.returncode
            out.flush()
            os.fsync(out.fileno())
        need(x['rc']==0 and time.time()<t['expiry'])
        end=prior(fd,tag+'end')
        need(end['supervisor']==x['pid'] and end['hold'] is False)
        if r==B:x['result']=end['result']
        else:need(end['child_exit']==0 and end['eof'] is True and end['pair']==ident(d['pair']))
        x.update(end_sha=ident(end),journal=journal(fd,r),hold=False)
    except BaseException as exc:
        write_once(fd,tag+'fault',dict(kind=type(exc).__name__,when=time.time_ns()))
        raise
    finally:
        x['when']=time.time_ns()
        write_once(fd,tag+'exit',x)
    return ident(x)

if __name__=='__main__':
    need(len(sys.argv) in (2,3) and sys.argv[1] in PY)
    if len(sys.argv)==3:
        # Existing authenticated launch context provides an independently checked pin.
        # Keep it out of the command hash. No directory creation, SSH or tmux startup.
        path=Path(sys.argv[2])
        need(path.is_absolute() and path.resolve(strict=True)==path)
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
        try:run(fd,sys.argv[1],os.environ.pop('DENSE_ORIGINAL_PIN'))
        finally:os.close(fd)
    else:
        need(not os.isatty(0))
        fd,pin,parent=json.loads(sys.stdin.buffer.read(256))
        worker(fd,sys.argv[1],pin,parent)
