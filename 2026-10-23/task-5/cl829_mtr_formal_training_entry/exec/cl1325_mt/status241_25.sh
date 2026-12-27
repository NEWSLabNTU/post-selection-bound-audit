set -eu -o pipefail
nvidia-smi -i 0 --query-gpu=uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader
date -Is
cd /home/thsxw/cl1286_mtr06_gpu0
test "$(pwd -P)" = /home/thsxw/cl1286_mtr06_gpu0
test ! -L run.log && test ! -L commits || exit 2
grep -E '^(FIRST_NEW |C_PROGRESS |C_END|C_VERIFIED|STOP |INTERRUPTED)' run.log | tail -4
/usr/bin/python3 -I -B -S - <<'PY'
import os,re,time
marks=[]
total=0
for i in range(2979,5858):
    f='commits/%04d.json'%i
    if os.path.islink(f):raise ValueError('link')
    if not os.path.isfile(f):break
    with open(f,'rb') as fp:
        a,=re.findall(rb'"n_actions"\s*:\s*(\d+)',fp.read())
    total+=int(a)
    marks.append((i+1,os.stat(f).st_mtime_ns,total))
print('now',time.time_ns(),'target',5858,3150786,'continuous',2979+len(marks))
for j in (0,1053,len(marks)-201,len(marks)-51,len(marks)-1):
    if 0<=j<len(marks):print('mark',*marks[j])
PY

free -b
df -B1 --output=source,avail,target /home /mnt/evo

df --output=source,itotal,iused,iavail,target /home /mnt/evo
if command -v quota >/dev/null; then timeout 8 quota -s || printf 'quota_rc=%s\n' "$?"; else echo quota_unavailable; fi
echo FD_soft "$(ulimit -Sn)" FD_hard "$(ulimit -Hn)"
echo cpu_available "$(nproc)"
cut -d' ' -f1-3 /proc/loadavg
grep -E '^(MemAvailable|SwapFree):' /proc/meminfo
