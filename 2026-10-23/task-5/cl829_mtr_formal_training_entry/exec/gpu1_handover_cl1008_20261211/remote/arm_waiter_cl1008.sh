nvidia-smi
set -eu
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
date +%Y-%m-%dT%H:%M:%S%:z
cd "$W"
sha256sum -c <<'SUMS'
239f8757f36a4cf09a7fcb4879a35f0de342c1a4b5ca396b6d8a4663820ff0a7  waiter_tp_cl1008.py
26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff  launch_tp_a1.sh
SUMS
test ! -e "$W/state/called"
test ! -e "$R/launch_a1"
test ! -e "$R/run_a1"
mkdir -p "$W/state"
cd /home/thsxw
setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_tp_cl1008.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cut -c1-1500 "$W/state/waiter.log"
echo ARM_DONE
