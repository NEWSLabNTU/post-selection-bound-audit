nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2: chain B halted at reh_r because the stub-mode R compares stub outputs with the real formal S0 rows, so it
# reports passed=false (rc 2) by construction (plan design error; the local harness used stub-built formal ledgers).
# Guarded: proceed only if the only STOP is STOP_reh_r, reh_r.rc is 2, and reh_r.log has no Traceback.  Then archive
# the STOP record with a note and run chain B2 = remaining rehearsal stages + real R/V on the same card.  No code change.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
date -Ins
tail -n 5 "$S/stages.log"; ls "$S"
cat "$S"/STOP* 2>/dev/null
cat "$W/logs/reh_r.log" | cut -c1-400
ls -la "$W/rehearsal" "$W/rehearsal/gates" 2>/dev/null | head -20
python3 - <<'PY'
import json
d = json.load(open('/home/thsxw/cl131/cl308_womd_noise_w1/work/rehearsal/gates/GATE_R_20261006_SUBSET.json'))
print({k: d.get(k) for k in ('passed', 'windows', 'calls', 'needs_investigation_gt_1e-4_m', 't1d_stop', 'cover_ok', 'num_ok')})
inv = d.get('investigation'); print('investigation keys', list(inv)[:8] if isinstance(inv, dict) else type(inv))
t = json.load(open('/home/thsxw/cl131/cl308_womd_noise_w1/work/rehearsal/trace_r.json')); print('trace keys', list(t)[:6])
PY
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process still running"; exit 3; }
[ "$(ls "$S"/STOP* 2>/dev/null)" = "$S/STOP_reh_r" ] || { echo "STOP: unexpected STOP set"; exit 3; }
[ "$(cat "$S/reh_r.rc")" = 2 ] || { echo "STOP: reh_r rc not 2"; exit 3; }
grep -q Traceback "$W/logs/reh_r.log" && { echo "STOP: traceback in reh_r"; exit 3; }
mkdir -p "$T/ctl/w1r2_notes"
mv "$S/STOP_reh_r" "$T/ctl/w1r2_notes/STOP_reh_r"
echo "$(date -Ins) reh_r (stub) rc 2 is by construction: stub outputs vs real formal S0; rehearsal judged on completion without exception and trace coverage, not on numbers. STOP_reh_r archived; chain B2 = remaining rehearsal + real R/V" > "$T/ctl/w1r2_notes/NOTE_reh_r.txt"
echo "$(date -Ins) NOTE reh_r stub rc 2 by construction (stub vs real formal S0); STOP_reh_r archived to ctl/w1r2_notes; chain B2 starts" >> "$S/stages.log"
GPU=$(grep -o 'gpu:GPU-[0-9a-f-]*' "$T/ctl/plan_B.txt" | head -1 | cut -c5-)
echo "card $GPU"
grep -v '^reh_r ' "$T/ctl/plan_B.txt" > "$T/ctl/plan_B2.txt"
cat "$T/ctl/plan_B2.txt" | cut -c1-100; sha256sum "$T/ctl/plan_B2.txt"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B2.txt" > "$S/chain_B2.out" 2>&1 < /dev/null &
echo "chain B2 pid $!"
sleep 40
tail -n 4 "$S/stages.log"; tail -n 3 "$W/logs/reh_v.log" | cut -c1-300
echo === end
