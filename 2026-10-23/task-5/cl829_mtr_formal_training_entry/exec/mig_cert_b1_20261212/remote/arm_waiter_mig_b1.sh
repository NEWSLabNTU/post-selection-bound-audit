nvidia-smi
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1
B=/tmp3/thsxw_mtr_formal/throughput06_20261206/tree_b1
date +%Y-%m-%dT%H:%M:%S%:z
(cd "$W" && sha256sum -c <<'SUMS'
16ac64ba7ff000067a24b9e4da6378ced0aa3135530bd0c18a35d73ba091d325  waiter_mig_b1.py
a0be2d37016bcf0c295505a373353862d7a15ce41efea9cfe4d02a37f0b54a9d  launch_mig_b1.sh
SUMS
)
(cd "$B" && sha256sum -c <<'SUMS'
8dbd416624d8cf4a389072015cdf9cff63695a85e141f8b1847282c9856ccdf5  mig_cert.py
4c1dde2dc4456198010b43495dc8dcff8bee74ff6d91f68d1fa95e92503c92cf  compare_mig.py
2a1a1ed855543d9eee964b46b5eaca536570017c2c3238a0d95ebadfe4fe74b7  PLAN_MIG_B1.json
84b67431faed351d47b10edc8ec013d7b496e3a6ada02ec33326aef0eb645863  PLAN_BUILD2.json
SUMS
)
test ! -e "$W/state/called"
test ! -e "$R/launch_b1"
test ! -e "$R/run_b1"
mkdir -p "$W/state"
cd /home/thsxw
setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_mig_b1.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cut -c1-1500 "$W/state/waiter.log"
echo ARM_DONE
