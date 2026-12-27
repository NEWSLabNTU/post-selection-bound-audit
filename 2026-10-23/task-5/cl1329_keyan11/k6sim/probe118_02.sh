# Stop my own leftover find (started by site118_02 at 23:30, PID read back at 23:36), then
# repeat the small-world harness probe under the interpreter whose numpy and torch match 241.
set -o pipefail
P=4016434
if test "$(ps -o user= -p $P 2>/dev/null | tr -d ' ')" = "$(id -un)" && ps -o args= -p $P | grep -q '^find /home/thsxw /mnt -maxdepth 6'; then
  kill $P && echo "stopped own find $P"
else
  echo "find $P already gone"
fi
cd /home/thsxw/k11_k6sim
PY=/home/thsxw/cl820/venv/bin/python
$PY -I -B envcheck.py
$PY -I -B k6synth_01.py probeB runs/probeB_02.jsonl 300 160 1280 2100 46 2>&1 | cut -c1-1200 | tail -n 60
