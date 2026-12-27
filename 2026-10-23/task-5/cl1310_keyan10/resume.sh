set -euo pipefail
umask 077
D=/home/thsxw/cl1286_mtr06_gpu0
cd "$D"
test "$(pwd -P)" = "$D"
test "$(hostname)" = newslab-server-241
test "$(uptime -s)" = '2026-12-16 16:34:00'
test "$(id -u)" = 1000090
test -f process.lock
test ! -L process.lock
test ! -e before_cl1310
if tmux has-session -t '=cl1286_mtr06_gpu0' 2>/dev/null; then exit 41; fi
if tmux has-session -t '=cl1310_c06' 2>/dev/null; then exit 42; fi
job=$(cat <<'NEXT'
set -euo pipefail
umask 077
test "$(pwd -P)" = /home/thsxw/cl1286_mtr06_gpu0
exec 8>>process.lock
flock -n 8
for f in EXIT.txt run.log verified_inputs.log run86.sh produce86.py downstream.py sample_HC.json pre84.sh; do test -f "$f" && test ! -L "$f" || exit 43; done
sha256sum -c - <<'PINS'
7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24  run86.sh
7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1  produce86.py
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  downstream.py
8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9  sample_HC.json
925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142  pre84.sh
474b997d7a2a8fae3346267a5e9e30736caacc20183d1814d0dd8c7b823c8714  run.log
def67e2cf2d2182fb2a8d9e24887ea6ae4d1abdd095fad526539a0b75d62d3d7  EXIT.txt
2fc6f95559043c937ff0e9e5c6c3108f8921f3056d44a2a3af07fd3309f5f02e  verified_inputs.log
PINS
test ! -e certificate/LEDGER.jsonl
test ! -e certificate/READBACK.json
test ! -e comparison.json
test "$(ls -1 commits | wc -l)" -eq 2979
test "$(ls -1 diagnostics | wc -l)" -eq 2979
test "$(ls -1 certificate/w | wc -l)" -eq 2979
test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
test "$(nvidia-smi -i 0 --query-gpu=driver_version --format=csv,noheader)" = 610.57.04
gpu=$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)
test -z "$gpu"
test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 80000000000
mkdir -m 700 before_cl1310
cp -p run.log verified_inputs.log before_cl1310/
cmp run.log before_cl1310/run.log
cmp verified_inputs.log before_cl1310/verified_inputs.log
mv -n EXIT.txt before_cl1310/EXIT.txt
test ! -e EXIT.txt
echo 'def67e2cf2d2182fb2a8d9e24887ea6ae4d1abdd095fad526539a0b75d62d3d7  before_cl1310/EXIT.txt' | sha256sum -c -
echo "RESUME_CL1310 $(date -Is) existing=2979" >>run.log
exec 8>&-
exec /bin/bash ./run86.sh >>run.log 2>&1
NEXT
)
bash -n -c "$job"
date -Is
tmux new-session -d -s cl1310_c06 -c "$D" /bin/bash -c "$job"
sleep 3
tmux list-panes -t '=cl1310_c06' -F '#{pane_pid} #{pane_current_command}'
sha256sum before_cl1310/{EXIT.txt,run.log,verified_inputs.log}
tail -5 run.log
date -Is
