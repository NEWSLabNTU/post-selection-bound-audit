nvidia-smi
set -eu
echo "03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490  /usr/bin/python3
c5f8a98c674631609902846fae6df219b3b16d97db58cf1c1334f8eb14962bde  /usr/bin/bash" | sha256sum -c -
/usr/bin/python3 -ISB -u -c 'import hashlib,sys
data=sys.stdin.buffer.read()
h=hashlib.sha256(data).hexdigest()
print("received",h)
if h!="60675e16fe76395c25006277e46f4660b219dcbe92a0e79e0f130a4348c4bfd3": raise RuntimeError("source mismatch")
exec(compile(data,"probe_bound.py","exec"))' <<'PYEND'
import os, time, json, stat, hashlib, mmap, random, concurrent.futures
from pathlib import Path
from datetime import datetime, timezone
clock=time.monotonic
MiB=1<<20
root=Path('/tmp3/thsxw_mtr_formal')
target=root/'cl1250_io_probe'
pid=2751054
proc=Path('/proc',str(pid))
name='cl829-mtr-nuplan-s20261007'
def emit(tag,**kw):
    print(json.dumps(dict(tag=tag,time=datetime.now(timezone.utc).isoformat(),**kw)),flush=True)
def need(ok,why):
    if not ok:
        raise RuntimeError(why)
def identity():
    need(os.uname().nodename=='arm-a100' and root.resolve()==root and
         root.stat().st_dev==os.makedev(8,32) and root.stat().st_uid==os.getuid(),'host or root')
    mounts=[s for s in Path('/proc/mounts').read_text().splitlines() if s.split()[1]=='/tmp3']
    need(len(mounts)==1 and mounts[0].startswith('/dev/sdc /tmp3 '),'mount')
    v=os.statvfs(root)
    need(v.f_bavail*v.f_frsize>10240*MiB,'space')
    need(proc.stat().st_uid==os.getuid() and name.encode() in (proc/'cmdline').read_bytes(),'trainer')
    return [mounts[0],(proc/'stat').read_text().rsplit(')',1)[1].split()[19],
            Path('/proc/sys/kernel/random/boot_id').read_text().strip()]
binding=identity()
need(binding==['/dev/sdc /tmp3 ext4 rw,relatime 0 0','384832075','f09d9693-5134-4609-b397-4f19fbd60060'] and os.getuid()==1000090,'changed identity')
need(b'395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4' in (proc/'cmdline').read_bytes(),'configuration identity')
need(not os.path.lexists(target),'target exists')
timing,=(root/'runs'/(name+'-a0001')/'runs').glob('*/timing_rank0.jsonl')
need(timing.resolve()==timing,'timing path')
ino=timing.stat().st_ino
need(ino==83100354 and timing.parent.name=='15404687ffde446a8234d0bc8a30dbfa','run changed')
def timing_row():
    with timing.open('rb') as f:
        st=os.fstat(f.fileno())
        need(st.st_ino==ino,'timing rotated')
        f.seek(max(0,st.st_size-4096))
        lines=f.read().split(b'\n')
        r=json.loads(lines[-2])
    return [r['epoch'],r['batch_idx'],r['end_s']]
def disk():
    return list(map(int,Path('/sys/block/sdc/stat').read_text().split()))
def sample():
    return dict(t=clock(),row=timing_row(),disk=disk())
def finish(tag,a,reads=0,writes=0):
    b=sample()
    dt=b['t']-a['t']
    need(b['row'][0]==a['row'][0],'epoch transition')
    done=b['row'][1]-a['row'][1]
    d=[y-x for x,y in zip(a['disk'],b['disk'])]
    emit(tag,start=a,end=b,seconds=dt,batches=done,batches_s=done/dt,busy_pct=d[9]/(10*dt),
         disk_reads_s=d[0]/dt,disk_read_MiBs=d[2]/2048/dt,disk_write_MiBs=d[6]/2048/dt,
         added_reads=reads,probe_read_MiBs=reads*24576/MiB/dt,probe_write_MiBs=writes/dt)
    return b
emit('identity',binding=binding,path=str(timing),ino=ino,uid=os.getuid(),target_absent=True,
     seconds=[45,60,45],creation_MiB=128,block=24576,max_iops=800,max_inflight=8,pressure_limit=300)
a=sample()
time.sleep(45)
b=finish('before',a)
need(b['row'][1]-a['row'][1]>=5 and b['row'][1]<10700 and clock()-b['row'][2]<8,'progress')
need(identity()==binding and not os.path.lexists(target),'conflict')
start=clock()
deadline=start+240
last=b['row']
def monitor():
    global last
    row=timing_row()
    need(identity()==binding and row[0]==last[0] and row[1]>=last[1] and
         clock()-row[2]<10 and clock()<deadline,'stall, transition or conflict')
    last=row
os.umask(0o077)
target.mkdir(mode=0o700)
directory=os.open(target,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
need(os.fstat(directory).st_dev==root.stat().st_dev,'wrong device')
fd=os.open('synthetic.bin',os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_DIRECT,0o600,dir_fd=directory)
try:
    st=os.fstat(fd)
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_dev==root.stat().st_dev,'file')
    a=sample()
    with mmap.mmap(-1,MiB) as block:
        block[:]=os.urandom(MiB)
        for i in range(128):
            monitor()
            time.sleep(max(0,start+(i+1)/16-clock()))
            need(os.write(fd,block)==MiB,'short write')
    os.fdatasync(fd)
    monitor()
    need(os.fstat(fd).st_size==128*MiB,'size')
    a=finish('creation',a,writes=128)
    need(clock()+65<deadline,'insufficient budget')
    rng=random.Random(1250)
    def read_one(offset):
        with mmap.mmap(-1,24576) as buf:
            need(os.preadv(fd,[buf],offset)==24576,'short read')
    pending=set()
    count=0
    until=a['t']+60
    next_check=clock()
    due=clock()+1/800
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        while clock()<until:
            if clock()>=next_check:
                monitor()
                next_check=clock()+0.4
            if len(pending)==8:
                done,pending=concurrent.futures.wait(pending,timeout=0.15,
                    return_when=concurrent.futures.FIRST_COMPLETED)
                for task in done:
                    task.result()
                if not done:
                    continue
            time.sleep(max(0,due-clock()))
            if clock()>=until or clock()>=deadline:
                break
            pending.add(pool.submit(read_one,4096*rng.randrange(128*256-5)))
            count+=1
            due=clock()+1/800
        for task in pending:
            task.result()
    b=finish('loaded',a,reads=count)
    emit('preserved',file=str(target/'synthetic.bin'),inode=st.st_ino,pressure_seconds=clock()-start)
finally:
    os.close(fd)
    os.close(directory)
time.sleep(45)
finish('after',b)
need(identity()==binding,'identity changed')
emit('complete')
PYEND
