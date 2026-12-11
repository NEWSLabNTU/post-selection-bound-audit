nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2: chain B2 halted at reh_v: stub-mode V compares the amplitude-0 N2 shard with the real formal shard, so it
# differs by construction (same plan design error as reh_r).  Guarded: only STOP_reh_v present, reh_v.log ends with the
# V shard-differs Stop under stub True, the retained diagnostic shard is under work/rehearsal.  Then archive and run
# chain B3 = the three stub positive rehearsals + real R/V.  No code change.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
date -Ins
tail -n 4 "$S/stages.log"; ls "$S" | grep -E "STOP|reh_"; cat "$S"/STOP* 2>/dev/null; cat "$S/reh_v.rc"
grep -E "start v|stub|Stop|Error" "$W/logs/reh_v.log" | cut -c1-300 | tail -5
find "$W/rehearsal" -type f -printf '%s %p\n' | sort -k2
cat "$W/rehearsal/gates/V_20261006.jsonl" | cut -c1-500
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process still running"; exit 3; }
[ "$(ls "$S"/STOP* 2>/dev/null)" = "$S/STOP_reh_v" ] || { echo "STOP: unexpected STOP set"; exit 3; }
grep -q "stub True" "$W/logs/reh_v.log" || { echo "STOP: reh_v not stub"; exit 3; }
tail -n 1 "$W/logs/reh_v.log" | grep -q "shard differs" || { echo "STOP: reh_v ended differently"; exit 3; }
mv "$S/STOP_reh_v" "$T/ctl/w1r2_notes/STOP_reh_v"
echo "$(date -Ins) reh_v (stub) Stop is by construction: amplitude-0 stub shard vs real formal shard. Retained diagnostic shard under work/rehearsal/vtmp. STOP_reh_v archived; chain B3 = reh_pos x3 + real R/V" > "$T/ctl/w1r2_notes/NOTE_reh_v.txt"
echo "$(date -Ins) NOTE reh_v stub Stop by construction (stub vs real formal shard); STOP_reh_v archived to ctl/w1r2_notes; chain B3 starts" >> "$S/stages.log"
grep -v -E '^(reh_r|reh_v) ' "$T/ctl/plan_B.txt" > "$T/ctl/plan_B3.txt"
cut -c1-60 "$T/ctl/plan_B3.txt"; sha256sum "$T/ctl/plan_B3.txt"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B3.txt" > "$S/chain_B3.out" 2>&1 < /dev/null &
echo "chain B3 pid $!"
sleep 45
tail -n 4 "$S/stages.log"; tail -n 3 "$W/logs/reh_pos_N1_0.log" | cut -c1-300
echo === end
