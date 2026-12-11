# CL447 read-only: 60 s sample of CPU, sda, PSI, and per-process IO for CL447 workers and CL471 processes
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds; nproc; uptime; grep -E "MemAvailable|SwapTotal|SwapFree" /proc/meminfo
echo "=== CL471 processes"; pgrep -af -i "cl471" | cut -c1-260
echo "=== CL447 workers"; pgrep -af "run_full_wayformer|task_CL83_h5_serial_v4_1/expected_set.py|verify_full_h5_wf|wf_xcheck|corrected_target_gate" | cut -c1-200
P447=$(pgrep -f "run_full_wayformer|task_CL83_h5_serial_v4_1/expected_set.py|verify_full_h5_wf|wf_xcheck|corrected_target_gate" | tr '\n' ' ')
P471=$(pgrep -f -i "cl471" | tr '\n' ' ')
snap() { for p in $P447 $P471; do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes|^write_bytes/{printf "%s ",$2}' /proc/$p/io) $(awk '{print $14+$15, $3}' /proc/$p/stat)"; done; }
cpu() { head -1 /proc/stat; }
disk() { awk '$3=="sda"' /proc/diskstats; }
A_P=$(snap); A_C=$(cpu); A_D=$(disk); A_T=$(date +%s.%N)
cat /proc/pressure/cpu /proc/pressure/io
sleep 60
B_P=$(snap); B_C=$(cpu); B_D=$(disk); B_T=$(date +%s.%N)
cat /proc/pressure/cpu /proc/pressure/io
python3 - "$A_T" "$B_T" <<PYEOF
import sys
dt=float(sys.argv[2])-float(sys.argv[1])
a="""$A_C""".split()[1:]; b="""$B_C""".split()[1:]
a=list(map(int,a)); b=list(map(int,b)); d=[y-x for x,y in zip(a,b)]; tot=sum(d)
names=['user','nice','system','idle','iowait','irq','softirq','steal']
print('CPU %:', {n: round(100*v/tot,1) for n,v in zip(names,d)})
da="""$A_D""".split(); db="""$B_D""".split()
f=lambda s,i: int(s[i])
rs=(f(db,5)-f(da,5))*512/dt/1e6; ws=(f(db,9)-f(da,9))*512/dt/1e6
rio=f(db,3)-f(da,3); wio=f(db,7)-f(da,7)
rt=f(db,6)-f(da,6); wt=f(db,10)-f(da,10); busy=f(db,12)-f(da,12)
print('sda: read %.1f MB/s write %.1f MB/s, r_iops %.0f w_iops %.0f, util %.0f%%, r_await %.1f ms w_await %.1f ms, aqu %.1f' % (
  rs, ws, rio/dt, wio/dt, 100*busy/(dt*1000), rt/max(rio,1), wt/max(wio,1), (f(db,13)-f(da,13))/(dt*1000)))
pa={l.split()[0]:l.split()[1:] for l in """$A_P""".strip().splitlines() if l.strip()}
pb={l.split()[0]:l.split()[1:] for l in """$B_P""".strip().splitlines() if l.strip()}
import os
hz=os.sysconf('SC_CLK_TCK')
for p in pb:
    if p in pa:
        r=(int(pb[p][0])-int(pa[p][0]))/dt/1e6; w=(int(pb[p][1])-int(pa[p][1]))/dt/1e6
        c=(int(pb[p][2])-int(pa[p][2]))/hz/dt*100
        try: cmd=open('/proc/%s/cmdline'%p,'rb').read().replace(b'\0',b' ').decode()[:110]
        except Exception: cmd='?'
        print('pid %s state %s cpu %.0f%% read %.1f MB/s write %.1f MB/s  %s' % (p, pb[p][3], c, r, w, cmd))
PYEOF
echo "=== top consumers"; top -b -n1 -o %CPU | head -22 | cut -c1-150
echo "=== D-state processes"; ps -eo pid,user,stat,wchan:20,args | awk '$3 ~ /^D/' | cut -c1-160 | head -20
