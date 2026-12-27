N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
R=/var/tmp/thsxw_mtr_womd07_139_20261210
cd "$N"
export PYTHONPATH="$N/shared/code/derived:$N/shared/repos/MetaDrive:$N/shared/repos/ScenarioNet:$N/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
blocked() {
  [ -e noise/HOLD_NEW_SEGMENTS ] && { echo "WAITER_END hold file $(date -Iseconds)"; return 0; }
  [ -e noise/STOP_NOW ] && { echo "WAITER_END stop file $(date -Iseconds)"; return 0; }
  pgrep -u thsxw -f '[w]omd08' > /dev/null && { echo "WAITER_END a seed-08 process is alive $(date -Iseconds)"; return 0; }
  return 1; }
echo "WAITER_START $(date -Iseconds) gpu $G"
ok=0
for i in $(seq 0 360); do
  blocked && exit 0
  rb=$(grep -E '^READBACK_[A-Z]+ certificate' "$R/production.log" | tail -n 1)
  if [ -n "$rb" ]; then
    case "$rb" in "READBACK_PASS certificate 5858 3150786") ;; *) echo "WAITER_END certificate read-back not a pass: $rb $(date -Iseconds)"; exit 0;; esac
    if ! pgrep -u thsxw -f '[p]roduction_s07\.py|[r]un_s07\.sh' > /dev/null; then ok=1; break; fi
  fi
  [ $((i % 15)) -eq 0 ] && echo "WAITER_WAIT readback ${rb:-none} $(date -Iseconds)"
  sleep 60
done
[ "$ok" -eq 1 ] || { echo "WAITER_GAVE_UP certificate not finished within 6 h $(date -Iseconds)"; exit 0; }
echo "WAITER_CERT_DONE $rb $(date -Iseconds)"
for i in $(seq 0 120); do
  blocked && exit 0
  m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
  [ "$m" -ge 12288 ] && break
  echo "ZERO_WAIT free_mib $m $(date -Iseconds)"
  [ "$i" -eq 120 ] && { echo "ZERO_GAVE_UP card stayed below 12288 MiB for 120 min $(date -Iseconds)"; exit 0; }
  sleep 60
done
echo "ZERO_RUN_START $(date -Iseconds) gpu $G free_mib $m"
apps APPS_BEFORE
CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/zero_n2_s07_133.py real "$N" tools/ZERO_N2_WINDOWS_32.json zero_n2_01 > zero_n2_01.log 2>&1
echo "ZERO_EXIT $? $(date -Iseconds)"
apps APPS_AFTER
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | cut -c1-600
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "WAITER_END zero check did not pass: no noise $(date -Iseconds)"; exit 0; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "WAITER_END zero controls did not fail: no noise $(date -Iseconds)"; exit 0; }
echo "$c" | grep -q '"mode": "real"' || { echo "WAITER_END zero check was not the real run: no noise $(date -Iseconds)"; exit 0; }
blocked && exit 0
echo "NOISE_DRIVER_LAUNCH $(date -Iseconds)"
NOISE_D="$N" NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_139_r1.txt PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf \
  NAS_PARENT= DENSE_CHECK=0 NOISE_ROOT=noise NOISE_MODE=real bash tools/noise_driver_r5.sh > noise/driver.log 2>&1
echo "NOISE_DRIVER_RETURNED $? $(date -Iseconds)"
