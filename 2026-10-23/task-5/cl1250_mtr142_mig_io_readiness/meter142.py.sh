set -eu
date -Is
python3 -ISB - <<'PY'
import time, pathlib, os, collections, subprocess
P=pathlib.Path
root=2751054
def children(k):
    cur={k}
    for a in (P('/proc')/str(k)/'task').glob('*/children'):
        for z in a.read_text().split():
            cur.update(children(int(z)))
    return cur
pids=children(root)
assert b'cl829-mtr-nuplan-s20261007' in P('/proc',str(root),'cmdline').read_bytes()
def procs():
    tabs={}
    for k in sorted(pids):
        p=P('/proc',str(k))
        assert p.stat().st_uid==os.getuid()
        fields=dict((x.split(':')[0],int(x.split(':')[1])) for x in (p/'io').read_text().splitlines())
        tabs[k]=(fields['read_bytes'],fields['write_bytes'],fields['rchar'])
    return tabs
def disks():
    return {v[2]:list(map(int,v[3:])) for l in P('/proc/diskstats').read_text().splitlines() if (v:=l.split())[2] in ('sda','sdb','sdc','sdd')}
def sample():
    return time.monotonic(),procs(),disks()
w=collections.Counter()
fds=collections.Counter()
snap=[sample()]
for i in range(30):
    for k in pids:
        p=P('/proc',str(k))
        if (p/'comm').read_text().strip()=='pt_data_worker':
            w[(p/'stat').read_text().split(') ')[1][0]]+=1
            for f in (p/'fd').iterdir():
                try:
                    dev=f.stat().st_dev
                except OSError:continue
                if os.major(dev)==8: fds[str(os.minor(dev))]+=1
    time.sleep(1)
    if (i+1)%10==0:snap.append(sample())
for i,j in [(0,1),(1,2),(2,3),(0,3)]:
    a,x,u=snap[i]; b,y,v=snap[j]; dt=b-a
    print('seconds',round(dt,3),'MTR07 tree',len(pids),'read_MiBs write_MiBs rchar_MiBs',*[round(sum(y[k][q]-x[k][q] for k in pids)/dt/2**20,3) for q in range(3)])
    for d in sorted(u):
        diff=[m-n for m,n in zip(v[d],u[d])]
        print(d,'busy_pct read_MiBs write_MiBs r_s avg_read_ms mean_queued',round(diff[9]/dt/10,1),round(diff[2]/2048/dt,3),round(diff[6]/2048/dt,3),round(diff[0]/dt,1),round(diff[3]/max(1,diff[0]),2),round(diff[10]/dt/1000,2))
print('worker samples',dict(w),'disk fds by minor',dict(fds))
print('stable children',pids==children(root))
print('RAM KiB',*[x.strip() for x in P('/proc/meminfo').read_text().splitlines() if x.split(':')[0] in ('MemAvailable','Cached','Dirty','SwapFree')])
PY
date -Is
