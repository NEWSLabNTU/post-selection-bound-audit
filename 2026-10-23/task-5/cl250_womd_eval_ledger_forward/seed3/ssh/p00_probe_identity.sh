nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL250 supplement 04: read-only probe of the seed-20261008 job and entry process identity. Writes nothing.
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
echo "LAUNCH $(head -c 3000 "$R/launch.json" | tr '\n' ' ')"
J=$(python3 -B -c 'import json,sys; print(json.load(open(sys.argv[1]))["job_pid"])' "$R/launch.json")
echo "JOB_PID $J"
echo "JOB_CMDLINE $(tr '\0' ' ' < /proc/$J/cmdline 2>/dev/null | head -c 600)"
echo "ENTRY_CMDLINE $(tr '\0' ' ' < /proc/588710/cmdline 2>/dev/null | head -c 600)"
echo "ENTRY_PPID $(ps -o ppid= -p 588710)"
ps -o pid=,ppid=,etimes=,args= --ppid "$J" | head -c 1200
echo "=== end"
