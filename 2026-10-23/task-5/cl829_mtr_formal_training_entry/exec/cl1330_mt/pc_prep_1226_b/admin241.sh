nvidia-smi --help >/dev/null || exit 70
set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,time,pwd,subprocess
from pathlib import Path
def check(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise SystemExit(71)
print('start',time.time_ns(),time.strftime('%FT%T%z'))
check('hostname',os.uname().nodename,'newslab-server-241')
check('uid',os.geteuid(),1000090)
check('login',pwd.getpwuid(os.geteuid()).pw_name,'thsxw')
group=[9,10,12,13,14,19,20,23]
affinity=os.sched_getaffinity(0)
print('visible',sorted(affinity),'load',os.getloadavg())
check('subset',[i for i in group if i in affinity],group)
r='/home/thsxw/mtr_womd_first_read_run1'
code='/home/thsxw/mtr_womd_first_read_5/code'
spare='/mnt/evo/thsxw/mtr_womd_first_read_run1_spare'
for path in (r,code,spare):
    try:s=os.lstat(path)
    except FileNotFoundError:print(path,'absent');continue
    print(path,'exists',stat.filemode(s.st_mode),s.st_uid)
    check('owner',s.st_uid,os.geteuid())
    check('directory',stat.S_ISDIR(s.st_mode),True)
    if path==r:
        for name in ('RELEASE.json','root','parent.txt','watch','signed'):
            try:z=os.lstat(r+'/'+name)
            except FileNotFoundError:print(name,'absent');continue
            print(name,'exists',stat.filemode(z.st_mode),z.st_uid)
same=subprocess.run(['pgrep','-u',str(os.geteuid()),'-f',r+'([/ ]|$)|'+code+'/parent41[.]py|'+spare+'([/ ]|$)'],stdout=subprocess.PIPE,check=False)
print('same_uid_run_count',len(same.stdout.splitlines()),'expected 0')
check('same_uid_run_pgrep_absent',same.returncode,1)
dev={}
for p in ('/home','/mnt/evo'):
    x=os.stat(p).st_dev
    k=os.major(x),os.minor(x)
    dev[k]=p
    v=os.statvfs(p)
    print('volume',p,k,'available_bytes',v.f_bavail*v.f_frsize,'expected >=20000000000','total_bytes',v.f_blocks*v.f_frsize,'inodes_available',v.f_favail,'inodes_total',v.f_files)
def sample():
    rows=[l.split() for l in Path('/proc/diskstats').read_text().splitlines()]
    d={(int(x[0]),int(x[1])):(int(x[5])*512,int(x[9])*512) for x in rows if (int(x[0]),int(x[1])) in dev}
    sw={x[0]:int(x[1]) for x in map(str.split,Path('/proc/vmstat').read_text().splitlines()) if x[0] in ('pswpin','pswpout')}
    m={x[0]:int(x[1])*1024 for x in map(str.split,Path('/proc/meminfo').read_text().splitlines()) if x[0] in ('MemFree:','MemAvailable:','SwapFree:','SwapTotal:')}
    cpu={x[0]:list(map(int,x[1:9])) for x in map(str.split,Path('/proc/stat').read_text().splitlines()) if x[0] in ['cpu'+str(i) for i in group]}
    print(time.time_ns(),'bytes',m,'MemAvailable expected >=24000000000','swap_pages',sw,'device_bytes',d)
    return time.monotonic(),d,sw,cpu
a,b,c,e=sample()
time.sleep(5)
f,g,h,j=sample()
print('elapsed_s',f-a,'swap_delta_pages',{k:h[k]-c[k] for k in c},'desired 0')
for k,p in dev.items():
    if k not in b or k not in g:print('device totals unavailable',p);continue
    print(p,'read_Bps write_Bps',*[round((y-x)/(f-a)) for x,y in zip(b[k],g[k])])
for k in e:
    dt=sum(j[k])-sum(e[k])
    if dt>0:print(k,'idle% iowait%',*[round(100*(j[k][i]-e[k][i])/dt,1) for i in (3,4)])
print('end',time.time_ns(),time.strftime('%FT%T%z'),'load',os.getloadavg())
PY
