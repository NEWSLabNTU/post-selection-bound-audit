nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL800 step 4 poll (dispatch r2 section 3 step 4; section 2 item 3): read-only.  Prints only what the dispatch lets
# us read before stage 3 ends: /proc/uptime, the process list, every group's STATUS.json (summarised), the two identity
# groups' stderr.log (step names and times), whether each stage in driver/state.json has an `end` key (nothing else of
# it), the driver exit-code file, disk and GPU readings.  Never opens selection_record.json, progress.log, the driver's
# stdout/stderr, readout/, any out/ or stdout.log.  Writes nothing, signals nothing.
set -u
D=/home/thsxw/cl131/planted_signal_cl739/real_v13
R=$D/run
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "UPTIME $(cat /proc/uptime)"
echo "DATE $(date -Iseconds)"
ps -u "$(id -un)" -o pid=,ppid=,etime=,args= | grep -E 'cl162\.driver_plante[d]|cl162\.run_plante[d]|s07_watchdo[g]|launch_drive[r]' | cut -c1-400 | sed 's/^/PROC /'
echo "PROC_count $(ps -u "$(id -un)" -o args= | grep -cE 'cl162\.driver_plante[d]|cl162\.run_plante[d]|s07_watchdo[g]')"
if test -e $D/driver_rc.txt; then echo "DRIVER_RC present $(head -c 40 $D/driver_rc.txt | tr -d '\n')"; else echo "DRIVER_RC absent"; fi
$PY -I -B - "$R" <<'PYEOF'
import glob, json, os, sys
R = sys.argv[1]
sp = os.path.join(R, 'driver', 'state.json')
if os.path.isfile(sp):
    try:
        st = json.load(open(sp, encoding='utf-8')).get('stages', {})
        for k in sorted(st):
            print('STAGE %s end_present %s' % (k, 'end' in st[k]))
    except ValueError:
        print('STAGE state.json unreadable (being written)')
else:
    print('STAGE state.json absent')
for p in sorted(glob.glob(os.path.join(R, 'groups', '*', 'STATUS.json'))):
    g = os.path.basename(os.path.dirname(p))
    try:
        s = json.load(open(p, encoding='utf-8'))
    except ValueError:
        print('GROUP %s STATUS unreadable (being written)' % g)
        continue
    tries = s.get('tries', [])
    print('GROUP %s outcome %s tries %d final_try %s' % (g, s.get('outcome'), len(tries), s.get('final_try')))
    for t in tries:
        print('TRY %s %s pid %s gpu %s start %s end %s rc %s outcome %s' % (g, t.get('try'), t.get('pid'), t.get('gpu'),
              t.get('start'), t.get('end'), t.get('rc'), t.get('outcome')))
PYEOF
for f in $R/groups/F1_d00_G_direct_main_k00/try*/stderr.log $R/groups/F1_d00_P_del_del_k00/try*/stderr.log; do
  if test -f "$f"; then
    echo "STDERR_FILE $f lines $(wc -l < "$f")"
    tail -n 80 "$f" | cut -c1-300 | sed 's/^/STDERR | /'
  fi
done
echo "DF_avail_bytes $(df -B1 --output=avail $D | tail -1 | tr -d ' ')"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | sed 's/^/GPUAPP /'
echo "UPTIME_END $(cat /proc/uptime)"
echo "=== end"
