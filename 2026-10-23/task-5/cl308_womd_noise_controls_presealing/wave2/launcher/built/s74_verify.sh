nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 wave-2 supplement 01: from a separate SSH session, show the armed launcher, its log and the real state.  Read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; H=$T/ctl/w2_launcher; S=$T/work/status
date -Ins
sleep 65
date -Ins
echo "--- process"
for p in $(pgrep -u thsxw -f "w2_launcher/cl308_w2_launcher.py real"); do
  ps -o pid,ppid,sid,ni,stat,etimes,args -p "$p" --no-headers
  echo "SigIgn $(grep SigIgn /proc/$p/status)"
done
echo "--- launcher output"
cat "$H/launcher_real.out"
echo "--- first and last checks"
head -n 2 "$H/armed/CHECKS.jsonl"
tail -n 4 "$H/armed/CHECKS.jsonl"
echo "--- decision"
if [ -f "$H/armed/DECISION.json" ]; then cat "$H/armed/DECISION.json"; else echo "no DECISION.json"; fi
echo "--- real state"
for f in "$S/pincheck_w2.rc" "$T/ctl/plan_W2B.txt" "$T/work/data/20261008"; do
  if [ -e "$f" ]; then echo "present $f"; else echo "absent $f"; fi
done
echo "pos_20261008 status files: $(ls "$S" | grep -c '^pos_20261008')"
echo "STOP / YIELD files: $(ls "$S" | grep -cE '^STOP|^YIELD')"
echo "--- wave-2 stages"
grep -E "_w2|20261008" "$S/stages.log" | tail -n 5
tail -n 1 "$T/work/logs/k_w2.log"
echo "K batches done: $(grep -c ' done, fails ' "$T/work/logs/k_w2.log")"
sha256sum "$H/cl308_w2_launcher.py"
echo "expected 15cb1742fc2d4a9821d28689a61bf2dd40f2e140de712319634cada6786133ae"
echo "=== end"
