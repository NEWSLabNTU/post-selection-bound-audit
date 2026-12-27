"""Run in memory on the authorized route. Project files are never imported."""
import os,sys,hashlib,base64,stat,json,socket,zlib,datetime as dt
root='/home/thsxw/cl788/wf1206'
where='identity'
def log(event,**kw):
    print(json.dumps(dict(event=event,at=dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(),path=where,**kw),sort_keys=True),flush=True)
def need(b,why):
    if not b:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def unpack(b):return base64.b64decode(b,validate=True)
def key(st):return st.st_dev,st.st_ino
uid=os.geteuid()
df=os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW
def descend(d,n):
    fd=os.open(n,df,dir_fd=d)
    checkdir(d,n,fd)
    return fd
def checkdir(d,n,fd):
    s=os.stat(n,dir_fd=d,follow_symlinks=False)
    need(stat.S_ISDIR(s.st_mode) and key(s)==key(os.fstat(fd)),n)
    return s
def fileid(s):
    need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600,'file identity')
    return key(s)
def main():
    global where
    os.umask(0o077)
    host=socket.gethostname()
    need(host=='newslab-server-241' and uid==os.getuid() and uid!=0,'host or uid')
    data=zlib.decompress(unpack(sys.stdin.buffer.read()))
    need(sha(data)=='PIN_FOR_STREAM','stream digest')
    items=json.loads(data)
    need(len(items)==49,'count')
    log('identity',host=host,uid=uid,payload_sha=sha(data),total=len(items))
    files={};dirs={''}
    for n,h,x in items:
        where=root+'/'+n
        need(n not in files and not set(n.split('/')).intersection({'','.','..'}),'name')
        b=unpack(x)
        need(sha(b)==h,'payload')
        files[n]=(b,h)
        a=n.split('/')
        for i in range(1,len(a)):dirs.add('/'.join(a[:i]))
    where=root
    d=os.open('/',df)
    parents=[]
    for n in ('home','thsxw','cl788'):
        child=descend(d,n)
        parents.append((d,n,child))
        d=child
    s=os.fstat(d)
    need(s.st_uid==uid,'parent uid')
    try:os.stat('wf1206',dir_fd=d,follow_symlinks=False)
    except FileNotFoundError:pass
    else:raise FileExistsError(root)
    v=os.fstatvfs(d)
    unit=max(v.f_bsize,v.f_frsize)
    req=sum(((len(b)+unit-1)//unit)*unit for b,h in files.values())+unit*(len(dirs)+len(files))
    free=v.f_bavail*v.f_frsize
    log('preflight',parent_id=key(s),parent_uid=s.st_uid,root_state='ABSENT',required_bytes=req,free_bytes=free,required_nodes=len(dirs)+len(files),free_nodes=v.f_favail,absent_by_parent=len(files))
    need(free>=req and v.f_favail>=len(dirs)+len(files),'space')
    ids={};handles={}
    def continuity():
        for f,n,t in parents:checkdir(f,n,t)
        for k,(f,n,fd) in handles.items():
            t=checkdir(f,n,fd)
            need(t.st_uid==uid and stat.S_IMODE(t.st_mode)==0o700 and t.st_dev==s.st_dev,'directory identity')
    for k in sorted(dirs,key=lambda t:(len(t.split('/')),t)):
        where=root+('/'+k if k else '')
        continuity()
        par,_,nm=k.rpartition('/')
        f,n=(handles[par][2],nm) if k else (d,'wf1206')
        os.mkdir(n,0o700,dir_fd=f)
        fd=descend(f,n)
        handles[k]=(f,n,fd)
        continuity()
        os.fsync(f)
        log('private_directory',identity=key(os.fstat(fd)),mode='0700')
    def parts(n):
        p,_,nm=n.rpartition('/')
        return handles[p][2],nm
    for n in files:
        where=root+'/'+n
        fd,nm=parts(n)
        try:os.stat(nm,dir_fd=fd,follow_symlinks=False)
        except FileNotFoundError:log('missing')
        else:raise FileExistsError(where)
    def checkfile(n,phase):
        continuity()
        fd,nm=parts(n)
        b,h=files[n]
        need(fileid(os.stat(nm,dir_fd=fd,follow_symlinks=False))==ids[n],'path')
        rr=os.open(nm,os.O_NOFOLLOW|os.O_RDONLY|os.O_NONBLOCK,dir_fd=fd)
        with os.fdopen(rr,'rb') as r:
            a=os.fstat(rr)
            need(fileid(a)==ids[n] and a.st_size==len(b),'read identity')
            value=sha(r.read(len(b)+1))
            aa=os.fstat(rr)
            need(fileid(aa)==ids[n] and aa.st_ctime_ns==a.st_ctime_ns,'read stability')
        need(fileid(os.stat(nm,dir_fd=fd,follow_symlinks=False))==ids[n],'read path')
        log(phase,sha=value,size=a.st_size,identity=ids[n],mode='0600')
        need(value==h,'digest')
    for n,(b,h) in files.items():
        where=root+'/'+n
        continuity()
        fd,nm=parts(n)
        w=os.open(nm,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
        with os.fdopen(w,'wb') as out:
            ids[n]=fileid(os.fstat(w))
            need(out.write(b)==len(b),'write')
            out.flush()
            os.fsync(w)
        os.fsync(fd)
        checkfile(n,'exclusive_readback')
    for n in files:
        where=root+'/'+n
        checkfile(n,'final_readback')
    where=root
    continuity()
    log('complete',files=len(files),directories=len(dirs),activation=False)
try:main()
except BaseException as exc:
    log('STOP',error=type(exc).__name__,message=str(exc))
    sys.exit(1)
