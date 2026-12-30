nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c 'import ctypes as c,errno,json,os,stat,struct,sys,time
HOME="/home/thsxw"
UID=1000090

def check(x):
    if not x:raise ValueError("scope")

def limits(blob):
    bh,bs,used,ih,ins,files,bt,it,flags=struct.unpack_from("<8QI",blob)
    if flags&15!=15:return ("incomplete",None,None)
    def left(h,s,unit,n):
        cap=min((v for v in (h,s) if v),default=0)
        return max(0,cap*unit-n) if cap else "uncapped"
    return ("active",left(bh,bs,1024,used),left(ih,ins,1,files))

def measure(abi,io,clock):
    u=io.uname()
    check(u.nodename=="newslab-server-241" and io.geteuid()==io.getuid()==UID)
    check(sys.byteorder=="little" and abi.word==8 and u.sysname=="Linux" and u.machine=="x86_64")
    check(tuple(map(int,u.release.split(".")[:2]))>=(5,14))
    check(io.path.realpath(HOME,strict=True)==HOME and io.access(HOME,io.W_OK|io.X_OK,effective_ids=True))
    fd=io.open(HOME,io.O_RDONLY|io.O_DIRECTORY|io.O_CLOEXEC|io.O_NOFOLLOW)
    try:
        start=clock()
        st=io.fstat(fd)
        check(stat.S_ISDIR(st.st_mode) and st.st_uid==UID)
        fs=abi.fs(fd)
        def room():
            v=io.fstatvfs(fd)
            check(not v.f_flag&io.ST_RDONLY and v.f_frsize>0 and 0<=v.f_bavail<=v.f_blocks and
                  0<=v.f_favail<=v.f_files and min(v.f_blocks,v.f_files)>0)
            return v.f_bavail*v.f_frsize,v.f_favail
        a=room()
        def quota(kind):
            if fs not in ("ext-family","xfs"):return ("unknown",None,None)
            if abi.info(fd,kind) is None:return ("inactive_report",None,None)
            if kind==2:return ("active_unresolved",None,None)
            if kind==1 and st.st_gid!=io.getegid():return ("active_unresolved",None,None)
            return limits(abi.own(fd,kind,UID if kind==0 else st.st_gid))
        rows=[quota(i) for i in (0,1,2)]
        b=room()
        after=io.stat(HOME,follow_symlinks=False)
        check(io.path.samestat(st,after) and st.st_uid==after.st_uid and st.st_gid==after.st_gid
              and st.st_mode==after.st_mode and io.getuid()==io.geteuid()==UID)
        free=[min(x,y) for x,y in zip(a,b)]
        def floor(i):
            v=free[i]
            for row in rows:
                if row[0]=="inactive_report":continue
                if row[0]!="active":return None
                if row[1+i]!="uncapped":v=min(v,row[1+i])
            return v
        end=clock()
        check(0<start<=end)
        return dict(scope="P12_HOME_29O",interval=[start,end],device=st.st_dev,inode=st.st_ino,
            fs=fs,free=free,status=[x[0] for x in rows],account_candidate=[floor(0),floor(1)],
            policy=None)
    finally:io.close(fd)

class Linux:
    word=c.sizeof(c.c_long)
    def __init__(self):self.lib=c.CDLL(None,use_errno=True)
    def fs(self,fd):
        buf=c.create_string_buffer(256)
        if self.lib.fstatfs(fd,buf)!=0:raise OSError(c.get_errno(),"fstatfs")
        return {0xef53:"ext-family",0x58465342:"xfs"}.get(struct.unpack_from("<Q",buf)[0],"other")
    def call(self,fd,command,who):
        buf=c.create_string_buffer(128)
        ret=self.lib.syscall(c.c_long(443),fd,c.c_uint(command),c.c_uint(who),buf)
        if ret!=0:
            e=c.get_errno()
            if e==errno.ESRCH and command>>8==0x800005:return None
            raise OSError(e,"quota_read")
        return buf.raw
    def info(self,fd,kind):return self.call(fd,(0x800005<<8)|kind,0)
    def own(self,fd,kind,who):return self.call(fd,(0x800007<<8)|kind,who)

if __name__=="__main__":
    try:out=measure(Linux(),os,time.time_ns)
    except Exception as e:
        print(json.dumps(dict(state="unverified",error=type(e).__name__,errno=getattr(e,"errno",None))))
        raise SystemExit(1)
    print(json.dumps(out,separators=(",",":")))'
