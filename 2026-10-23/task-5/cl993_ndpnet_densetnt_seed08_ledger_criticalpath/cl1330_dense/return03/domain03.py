# Appended after project03.py by the original PC. Only exit hash and pinned grid accompany it.
def restricted_once(exit_hash,raw_plan):
    import os,stat,pwd,socket,time,sys,resource
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and time.time()<DEADLINE)
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()==os.getuid()==1000090)
    need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(ROOT.resolve(strict=True)==ROOT)
    def directory(p):
        fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        st=os.fstat(fd)
        need(st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
        return fd
    root=directory(ROOT)
    def get(fd,name):
        need('/' not in name and name not in ('.','..'))
        with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd),'rb') as f:
            st=os.fstat(f.fileno())
            need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090)
            need(stat.S_IMODE(st.st_mode)==0o600)
            data=f.read()
            t=os.fstat(f.fileno())
            need(len(data)==t.st_size==st.st_size and st.st_mtime_ns==t.st_mtime_ns)
            need(os.path.samestat(t,os.stat(name,dir_fd=fd,follow_symlinks=False)))
            return data
    def marker(name):
        st=os.stat(name+'.done',dir_fd=root,follow_symlinks=False)
        need(stat.S_ISDIR(st.st_mode) and st.st_uid==1000090)
        return decode(get(root,name),wire)
    need(not any(os.path.lexists(ROOT/n) for n in ('fault','leg-fault','terminal-fault-a03')))
    e=marker('outer');ret=marker('returned');c=marker('budget-close')
    need(ret['stage']=='241' and ret['parent']==PID and ret['release'] is False)
    need(e['returned']==sha(wire(ret)))
    doc=dict(exit=e,budget=c)
    exit_ok(doc)
    need(sha(wire(doc))==exit_hash)
    plan=order(raw_plan)
    fd=directory(ROOT/'restricted')
    try:
        result=project(lambda k:get(fd,k),plan,doc)
    finally:
        os.close(fd)
        os.close(root)
    return result
