set -u
# CL992-S3 phase B: read-only readings on 142 for GO_PHASE_B.md (supplement 01 section 2 item 2; acceptance section 3).
# Writes nothing, signals nothing, opens nothing under /tmp3/thsxw_wf/cl807 (process list only).
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "== df -B1 /tmp3 /home"
df -B1 /tmp3 /home
echo "== free -b"
free -b
echo "== MemAvailable"
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo
echo "== loadavg"
cat /proc/loadavg
echo "== womd_v1"
if [ -e /tmp3/thsxw_wf/womd_v1 ]; then echo "womd_v1 EXISTS"; else echo "womd_v1 absent"; fi
echo "== cl807 cpu-shard processes (pid etimes lstart args)"
ps -eo pid=,etimes=,lstart=,args= | awk '/cpu-shard/ && !/awk/' 
echo "CPU_SHARD_COUNT $(ps -eo args= | awk '/cpu-shard/ && !/awk/' | wc -l)"
echo "CLOCK_END $(date '+%F %T %z')"
