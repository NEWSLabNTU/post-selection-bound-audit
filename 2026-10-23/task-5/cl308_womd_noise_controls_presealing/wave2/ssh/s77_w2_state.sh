nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2: state of chain W2A and of the 241 launcher.  Read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status; H=$T/ctl/w2_launcher
echo "now $(date -Ins)"
echo "--- launcher"
for p in $(pgrep -u thsxw -f "w2_launcher/cl308_w2_launcher.py real"); do ps -o pid,ppid,etimes,stat -p "$p" --no-headers; done
sha256sum "$H/cl308_w2_launcher.py"
tail -n 2 "$H/armed/CHECKS.jsonl"
echo "check lines: guard=$(grep -c '"event": "guard"' "$H/armed/CHECKS.jsonl") not_checked=$(grep -c guard_not_checked "$H/armed/CHECKS.jsonl") cl417_true=$(grep -c '"cl417": true' "$H/armed/CHECKS.jsonl")"
python3 - "$H/armed/CHECKS.jsonl" <<'PY'
import datetime, json, sys
t = [datetime.datetime.strptime(r['time'], '%Y-%m-%dT%H:%M:%S.%f%z') for r in map(json.loads, open(sys.argv[1])) if r['event'] == 'guard']
print('guard first', t[0].isoformat(), 'last', t[-1].isoformat(), 'largest gap s', max([(b - a).total_seconds() for a, b in zip(t, t[1:])] or [0]))
PY
if [ -f "$H/armed/DECISION.json" ]; then cat "$H/armed/DECISION.json"; else echo "no DECISION.json"; fi
echo "--- chain"
ps -o pid,etimes,stat -p 2481554 --no-headers
for f in k_w2 pseudo_w2 r_20261008 v_20261008 pin_w2 pincheck_w2; do
  if [ -e "$S/$f.rc" ]; then echo "$f rc=$(cat "$S/$f.rc")"; else echo "$f no rc"; fi
done
echo "K done lines: $(grep -c ' done, fails ' "$W/logs/k_w2.log") with empty fails: $(grep -c ' done, fails {}' "$W/logs/k_w2.log")"
echo "K partitions planned per done line seeds: $(grep -o 'K 2026[0-9]*' "$W/logs/k_w2.log" | sort | uniq -c | tr '\n' ' ')"
echo "H5GUARD lines $(wc -l < "$S/H5GUARD.jsonl") nonzero $(grep -v -c -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl")"
echo "STOP / YIELD files: $(ls "$S" | grep -cE '^STOP|^YIELD')"
if [ -e "$T/ctl/plan_W2B.txt" ]; then echo "plan_W2B present"; else echo "plan_W2B absent"; fi
echo "--- gpu apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== end"
