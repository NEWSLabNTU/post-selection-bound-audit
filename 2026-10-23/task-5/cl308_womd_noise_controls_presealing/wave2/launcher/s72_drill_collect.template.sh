nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 wave-2 supplement 01: collect the drill output from a separate SSH session (waits at most 15 min for its end).
T=/home/thsxw/cl131/cl308_womd_noise_w1; H=$T/ctl/w2_launcher
for i in $(seq 1 90); do
  [ -f "$H/drill/DRILL_RESULT.json" ] && break
  echo "hb $(date +%T)"
  sleep 10
done
sleep 2
date -Ins
echo "=== RAW OUTPUT BEGIN"
cat "$H/drill/DRILL_OUTPUT.txt"
echo "=== RAW OUTPUT END"
echo "=== RESULT BEGIN"
cat "$H/drill/DRILL_RESULT.json"
echo "=== RESULT END"
sha256sum "$H/cl308_w2_launcher.py" "$H/drill_driver.py" "$H/drill/DRILL_OUTPUT.txt" "$H/drill/DRILL_RESULT.json"
echo "expected launcher @LSHA@ driver @DSHA@"
echo "=== end"
