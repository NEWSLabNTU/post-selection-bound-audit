nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r4: wait (at most 75 min) for r_20261006 to finish; STOP_forecast is expected and ignored; heartbeat each minute.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
for i in $(seq 1 75); do
  [ -e "$S/r_20261006.rc" ] && break
  echo "hb $(date +%H:%M:%S) $(grep -E 'R 20261006 [0-9]+ windows' $W/logs/r_20261006.log | tail -n 1 | cut -c1-110)"
  sleep 60
done
date -Ins
tail -n 5 "$S/stages.log"; cat "$S/r_20261006.rc" 2>/dev/null; ls "$S" | grep -E "STOP|YIELD"
grep -vE "^\s|Warning|warn" "$W/logs/r_20261006.log" | tail -n 6 | cut -c1-600
tail -n 2 "$S/H5GUARD.jsonl" | cut -c1-300
ls -la $W/gates | grep -E "GATE_R|GATE_V"
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep | cut -c1-100 || echo "no cl308 process"
echo === end
