set -euo pipefail
umask 077
D=/home/thsxw/cl1286_mtr06_gpu0
cd "$D"
test "$(pwd -P)" = "$D"
test "$(hostname)" = newslab-server-241
test "$(uptime -s)" = '2026-12-16 18:42:27'
test "$(id -u)" = 1000090
test -f process.lock
test ! -L process.lock
test ! -e before_shared_cl1310
if tmux has-session -t '=cl1310_nas_c06' 2>/dev/null; then exit 46; fi
if tmux has-session -t "=cl1310_c06" 2>/dev/null; then exit 45; fi
if tmux has-session -t '=cl1286_mtr06_gpu0' 2>/dev/null; then exit 41; fi
if tmux has-session -t '=cl1310_shared_c06' 2>/dev/null; then exit 42; fi
job=$(cat <<'NEXT'
set -euo pipefail
umask 077
test "$(pwd -P)" = /home/thsxw/cl1286_mtr06_gpu0
set -euo pipefail
date -Is
test "$(hostname)" = newslab-server-241
N=/home/thsxw/labdrive_home
findmnt -rn -M "$N" -o SOURCE,FSTYPE,TARGET | grep -Fx 'thsxw@140.112.28.100:/home fuse.sshfs /home/thsxw/labdrive_home'
A="$N/mtr_formal/womd_241_20261205/20261006"
K=epoch=040-bc48603ed12b14ec1.ckpt
L=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints
for name in epoch=001-bafbf17cf9b164e91.ckpt "$K"; do
 test -s "$A/$name.replica"
 test -s "$A/$name.replica.tensor_digests.json"
done
test "$(stat -c %s "$A/$K.replica")" = "$(stat -c %s "$L/$K")"
cmp "$A/$K.replica.tensor_digests.json" "$L/$K.tensor_digests.json"
echo 'NAS endpoints visible and terminal receipt identical'
set -eu
date -Is
test "$(hostname)" = newslab-server-241
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUDA_DEVICE_ORDER=PCI_BUS_ID
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
/home/thsxw/cl870_mtr_5090_short/venv/bin/python -IB - <<'PY'
import ctypes as c
lib=c.CDLL("libcuda.so.1")
def check(op,*args):
    rc=getattr(lib,op)(*args)
    print(op,rc)
    if rc: raise SystemExit(3)
n=c.c_int()
check("cuInit",0)
check("cuDeviceGetCount",c.byref(n))
print("count",n.value)
if n.value!=1: raise SystemExit(4)
d=c.c_int()
check("cuDeviceGet",c.byref(d),0)
b=c.create_string_buffer(32)
check("cuDeviceGetPCIBusId",b,len(b),d)
print("bus",b.value.decode())
if b.value.decode()!="0000:02:00.0": raise SystemExit(5)
PY
date -Is

exec 8>>process.lock
flock -n 8
for f in EXIT.txt run.log verified_inputs.log run86.sh produce86.py downstream.py sample_HC.json pre84.sh; do test -f "$f" && test ! -L "$f" || exit 43; done
sha256sum -c - <<'PINS'
7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24  run86.sh
7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1  produce86.py
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  downstream.py
8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9  sample_HC.json
925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142  pre84.sh
9f06edd9c48b9c055396664a4e3937036fc1f1fcd37d964f9191c7de8dd8151c  run.log
2ed9f6bacb325c013c436b21ceacd3487c45509ee4fc1826852e604bbf7b6926  EXIT.txt
251ab7a38fe23deb0c53867bb8b4dc45d218381abaf9fca9986305a6a636700f  verified_inputs.log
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
test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12952
test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 80000000000
grep -Fx "STOP certificate rc=1 2026-12-16T17:53:18+08:00" run.log
mkdir -m 700 before_shared_cl1310
cat > before_shared_cl1310/run86_share.sh <<'SHELL_SHARED'
set -euo pipefail
umask 077
D=/home/thsxw/cl1286_mtr06_gpu0
F=/home/thsxw/cl1284_mtr06_gpu0
cd "$D"
exec 9>>"$D/process.lock"
flock -n 9
test ! -e "$D/EXIT.txt"
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
echo "WAIT_F $(date -Is)"
while ! test -s "$F/EXIT.txt"; do
 if ! tmux has-session -t '=cl1284_mtr06_gpu0' 2>/dev/null; then
   sleep 2
   test -s "$F/EXIT.txt"
 fi
 sleep 15
done
grep -E '^EXIT 0 ' "$F/EXIT.txt"
grep -Fx 'READBACK_PASS formal 5858 3150786' "$F/run.log"
grep -E '^F_VERIFIED ' "$F/run.log"
cd "$F"
sha256sum -c - <<'F86'
8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da  produce84.py
64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323  run84.sh
F86
cd "$D"
check_source(){
 sha256sum -c - <<'CL86PINS'
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  downstream.py
7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1  produce86.py
8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9  sample_HC.json
925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142  pre84.sh
CL86PINS
}
check_source
test "$(hostname)" = newslab-server-241
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
I=/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
run_segment(){
 local step="$1" rc
 while true; do
  check_source
  if [ "$step" = certificate ]; then
    bash "$D/pre84.sh" >> "$D/verified_inputs.log" 2>&1
    tail -9 "$D/verified_inputs.log"
    test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = "$CUDA_VISIBLE_DEVICES"
    test "$(nvidia-smi -i 0 --query-gpu=driver_version --format=csv,noheader)" = 610.57.04
    test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 80000000000
    while true; do
     pids=$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)
     avail=$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)
     if [ "$avail" -ge 12952 ]; then break; fi
     echo "WAIT_GPU0 $(date -Is) $avail"
     sleep 45
    done
    nvidia-smi -i 0 --query-gpu=uuid,driver_version,name,memory.free,utilization.gpu --format=csv
    echo "ENTER_C $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
    rc=0
    (cd /home/thsxw/mtr_formal_241/throughput06_20261206 && exec "$PY" -B -u "$D/produce86.py" "$step" "$I" "$D") || rc=$?
  else
    rc=0
    (cd /home/thsxw/mtr_formal_241/throughput06_20261206 && CUDA_VISIBLE_DEVICES= exec nice -n 19 ionice -c 3 "$PY" -B -u "$D/produce86.py" "$step" "$I" "$D") || rc=$?
  fi
  case "$rc" in
    0) return 0 ;;
    129|130|137|143) echo "INTERRUPTED $step rc=$rc $(date -Is) CONTINUE_COMMITTED"; sleep 60 ;;
    *) echo "STOP $step rc=$rc $(date -Is)"; return "$rc" ;;
  esac
 done
}
run_segment certificate
echo "C_END $(date -Is)"
run_segment verify_certificate
sha256sum "$D/certificate/"{RUN_IDENTITY.json,HEADER.json,LEDGER.jsonl,READBACK.json} "$D/comparison.json" "$D/formal_pins.json"
echo "C_VERIFIED $(date -Is)"
SHELL_SHARED
echo '69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163  before_shared_cl1310/run86_share.sh' | sha256sum -c -
bash -n before_shared_cl1310/run86_share.sh
cp -p run.log verified_inputs.log before_shared_cl1310/
cmp run.log before_shared_cl1310/run.log
cmp verified_inputs.log before_shared_cl1310/verified_inputs.log
mv -n EXIT.txt before_shared_cl1310/EXIT.txt
test ! -e EXIT.txt
echo '2ed9f6bacb325c013c436b21ceacd3487c45509ee4fc1826852e604bbf7b6926  before_shared_cl1310/EXIT.txt' | sha256sum -c -
echo "RESUME_CL1310_SHARED $(date -Is) existing=2979" >>run.log
exec 8>&-
exec /bin/bash ./before_shared_cl1310/run86_share.sh >>run.log 2>&1
NEXT
)
bash -n -c "$job"
date -Is
tmux new-session -d -s cl1310_shared_c06 -c "$D" /bin/bash -c "$job"
sleep 3
tmux list-panes -t cl1310_shared_c06 -F '#{pane_pid} #{pane_current_command}'
sha256sum before_shared_cl1310/{run86_share.sh,EXIT.txt,run.log,verified_inputs.log}
tail -5 run.log
date -Is
