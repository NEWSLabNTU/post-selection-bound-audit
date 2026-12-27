"""Append to wire24.py. Use inside the existing original scheduling authority
only. The registrar supplies the independent anchor. No constructor for grants."""
def mem(name,b):
    import ctypes,fcntl
    need(type(b) is bytes and 0<len(b)<=LIMIT)
    need(name in ('WF_AUTH_PIN','WF_ADMIN_DATA'))
    create=memfd_creator()
    fd=create(name.encode('ascii'),MFD_ALLOW_SEALING|MFD_CLOEXEC)
    if fd<0:raise OSError(ctypes.get_errno(),'memfd_create')
    try:
        need(fd>2 and not os.get_inheritable(fd) and fcntl.fcntl(fd,F_GET_SEALS)==0)
        need(os.fstat(fd).st_size==0 and os.write(fd,b)==len(b))
        need(fcntl.fcntl(fd,F_ADD_SEALS,SEAL)==0)
        need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL and os.fstat(fd).st_size==len(b))
        return fd
    except BaseException:
        os.close(fd)
        raise

def deliver_once(layout,authenticated_anchor,decision,originals):
    """Synchronous call from the authenticated coordinator pane leader.
    Keep the scheduler's original lease until a verified successful return.
    Failure anywhere, including lost return, retains the number and the lease."""
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==UID)
    need(pane(False)==os.getpid() and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    m=check_code(layout)
    need(type(authenticated_anchor) is bytes and type(decision) is bytes and type(originals) is dict)
    anchor=parse(authenticated_anchor)
    bundle=dict(decision=base64.b64encode(decision).decode('ascii'),
            originals={k:base64.b64encode(v).decode('ascii') for k,v in originals.items()})
    decode(bundle,anchor)
    ready=parse(exact(STATE/'READY',anchor['ready']))
    need(ready['registration']==anchor['registration'])
    check_reg(anchor['registration'],ready['physical'],m['wf_main.py'])
    need(physical(ready['physical']['pid'],True,layout)==ready['physical'])
    need(not any(os.path.lexists(STATE/k) for k in ('WF_HOLD','COORD_HOLD','COORD_INTENT','WF_RETURN','COORD_RETURN')))
    need(sha(Path(PY).read_bytes())==EXE)
    env=dict(PATH='/usr/bin:/bin',HOME=str(HOME),LC_ALL='C.UTF-8',CUDA_VISIBLE_DEVICES='',
             TMUX=os.environ['TMUX'],TMUX_PANE=os.environ['TMUX_PANE'])
    cmd=[PY,'-I','-B',str(CODE/'coord_once.py'),layout]
    fds=[]
    try:
        for k,b in (('WF_AUTH_PIN',authenticated_anchor),('WF_ADMIN_DATA',wire(bundle))):
            fd=mem(k,b)
            fds.append(fd)
            env[k]=str(fd)
        need(os.umask(0o077)==0o077)
        publish('COORD_INTENT',dict(anchor=sha(authenticated_anchor),registration=anchor['registration'],
                at=time.time_ns(),role=COORD,pid=os.getpid(),layout=layout))
        proc=subprocess.Popen(cmd,pass_fds=tuple(fds),env=env,cwd=HOME,
              stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    finally:
        for fd in fds:os.close(fd)
    rc=proc.wait()
    wait=publish('COORD_WAIT',dict(pid=proc.pid,rc=rc,at=time.time_ns(),anchor=sha(authenticated_anchor)))
    need(rc==0 and not any(os.path.lexists(STATE/k) for k in ('WF_HOLD','COORD_HOLD')))
    for name in ('COORD_RETURN','WF_RETURN'):
        p=STATE/name
        if name=='COORD_RETURN':
            key=sha(p.read_bytes())
            result=parse(exact(p,key))
        else:
            rec=parse(exact(p,result['receipt']))
            need(rec['result']==result['result'] and rec['channel']['producer']['pid']==proc.pid)
            need(rec['channel']['registration']==anchor['registration'] and rec['channel']['ready']==anchor['ready'])
    h=parse(exact(ORIG/'O.handover.json',result['result']['handover']))
    need(h['authority']==anchor['decision'] and h['received']==result['result']['received'])
    return dict(result['result'],sender_wait=wait,coord_return=key)
