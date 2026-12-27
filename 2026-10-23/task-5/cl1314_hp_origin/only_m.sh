exec python3 -I -B -S - <<'HP_M_CL1314_a01'
import os, stat, re, sys

def check(ok):
    if not ok:
        raise ValueError()

def inventory():
    check(sys.flags.isolated and sys.dont_write_bytecode)
    check(os.getuid()==os.geteuid()==1000090 and os.uname().nodename=='newslab-server-241')
    flags=os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC
    held=[]
    links=[]
    def identity(s):
        return s.st_dev,s.st_ino,s.st_uid,s.st_mode
    def change(s):
        return s.st_mtime_ns,s.st_ctime_ns
    def directory(parent,name,owned=False):
        fd=os.open(name,flags,dir_fd=parent)
        held.append(fd)
        s=os.fstat(fd)
        check(stat.S_ISDIR(s.st_mode) and (not owned or s.st_uid==os.geteuid()))
        links.append((parent,name,fd,identity(s),change(s) if owned else None))
        return fd
    try:
        home=directory(directory(directory(None,'/'),'home'),'thsxw')
        root=directory(home,'cl999_ho7b_decision')
        dirs=[directory(directory(root,'ledger_s%d'%seed,True),'w',True)
              for seed in (20261006,20261007,20261008)]
        counts=[]
        first=None
        maximum=0
        for fd in dirs:
            names=os.listdir(fd)
            current=set(names)
            check(len(current)==len(names)==4817)
            if first is None:
                first=current
            else:
                check(current==first)
            for name in names:
                check(re.fullmatch('[0-9a-f]{24}[.]npz',name))
                s=os.stat(name,dir_fd=fd,follow_symlinks=False)
                check(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size>0)
                maximum=max(maximum,s.st_size)
            counts.append(len(names))
        for parent,name,fd,who,when in reversed(links):
            s=os.fstat(fd)
            p=os.stat(name,dir_fd=parent,follow_symlinks=False)
            check(identity(s)==identity(p)==who)
            if when is not None:
                check(change(s)==change(p)==when)
        return counts,maximum
    finally:
        for fd in reversed(held):
            os.close(fd)

try:
    counts,maximum=inventory()
except BaseException:
    print('HOLD',flush=True)
    raise SystemExit(41)
print('MATCH',*counts,maximum,flush=True)
HP_M_CL1314_a01
