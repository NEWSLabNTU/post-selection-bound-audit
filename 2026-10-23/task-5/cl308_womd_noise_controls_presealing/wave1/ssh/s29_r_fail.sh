nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2: read-only, gate R real-mode failure details.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
date -Ins
tail -n 5 "$S/stages.log"; ls "$S" | grep -E "STOP|^r_|^v_"; cat "$S"/STOP*; cat "$S/r_20261006.rc"
cat "$W/logs/r_20261006.log" | cut -c1-400
ls "$W/gates"
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep || echo "no cl308 process"
echo === end
