nvidia-smi
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r2
B=/tmp3/thsxw_mtr_formal/throughput06_20261206/tree_b1_r2
date +%Y-%m-%dT%H:%M:%S%:z
(cd "$W" && sha256sum -c <<'SUMS'
16cd3ced30ebffeb4cf76137f983b73a98b7029f9dcaf2802ad41391cb6d8742  waiter_mig_b1_r2.py
2439072aed56a5278d24eda0afeb7a5577c26cc159cc4bf01672709dc9d931b5  launch_mig_b1_r2.sh
SUMS
)
(cd "$B" && sha256sum -c <<'SUMS'
eaa9060324b8cf85b34008edc30f7bade06f36fb9ae3a7a5db7c67ceedb5ce37  mig_cert_r2.py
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
setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_mig_b1_r2.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cut -c1-1500 "$W/state/waiter.log"
echo ARM_DONE
