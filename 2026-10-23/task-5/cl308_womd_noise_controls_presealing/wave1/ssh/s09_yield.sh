nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 s09: request a yield of the running K worker at its next window boundary (task-owned YIELD file read by
# cl308_common.check_yield), wait (bounded) for it to exit, record the state.  Touches only this task's files.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
date -Ins
echo "$(date -Ins) projected active time over the 18 h per-seed limit (gate K at 3/20 partitions after 1.7 h; partition times 20.6, 17.5, 59.5 min under ionice idle on sdb); training latest two complete epochs 55, 56 average 50.7 min > 41.92 min line" > "$S/YIELD"
cat "$S/YIELD"
for i in $(seq 1 30); do [ -e "$S/k.rc" ] && break; sleep 20; done
date -Ins
cat "$S/stages.log"; cat "$S/k.rc" 2>/dev/null; ls "$S"
tail -n 15 "$T/work/logs/k.log" | cut -c1-300
cat "$S/chain_A.out" | tail -5
du -sb "$T/work/ktest"; find "$T/work/ktest" -maxdepth 3 -type d | head -20
for d in $(find "$T/work/ktest" -name INDEX.jsonl); do echo "$d $(wc -l < "$d")"; done
python3 "$T/code/admission.py" entry probe_after_yield cpu 0
grep -E ' sdb ' /proc/diskstats; sleep 5; grep -E ' sdb ' /proc/diskstats
ps -o pid,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep | cut -c1-120
echo === end
