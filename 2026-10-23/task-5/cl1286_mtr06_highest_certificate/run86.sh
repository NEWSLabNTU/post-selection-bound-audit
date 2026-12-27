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
     if [ -z "$pids" ] && [ "$avail" -ge 24000 ]; then break; fi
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
