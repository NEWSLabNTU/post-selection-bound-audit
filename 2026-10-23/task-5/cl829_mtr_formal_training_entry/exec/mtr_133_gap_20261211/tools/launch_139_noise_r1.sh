set -eu
# CL1017-14 launcher on 139, r1. Checks the tool digests and the re-verified full inputs, writes noise/RESERVE.json (the
# 08 formal ledger and the 08 certificate part A, each counted as the seed-07 formal ledger directory on 139,
# 55,027,705,840 B, plus the 08 epoch-40 replica and its tensor receipt as on 07, 784,590,015 B), then starts one detached
# waiter. The waiter, every 60 s for at most 6 h: ends without noise if noise/HOLD_NEW_SEGMENTS or noise/STOP_NOW exists,
# if a seed-08 ledger process of this account is alive, or if the seed-07 certificate read-back line is not a pass; goes on
# when production.log of the seed-07 runtime has "READBACK_PASS certificate 5858 3150786" and no production_s07.py or
# run_s07.sh process of this account is left. Then card free >= 12288 MiB (waits at most 120 min), the zero-amplitude N2
# check on the 32 windows with the 133 script (card processes recorded before and after), and only when every window is
# bitwise equal, both controls failed and the mode is real: driver r5 on the allotment tools/ALLOT_139_r1.txt, no NAS
# copy (the NAS is read-only on 139; segments stay here, verified, and are counted by the space gate). No labels, no
# scoring; the seed-07 runtime and its ledgers are only read.
umask 077
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
R=/var/tmp/thsxw_mtr_womd07_139_20261210
cd "$N"
date -Iseconds
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "LAUNCH_REFUSED tool digest differs: $f"; exit 3; }
done <<'LIST'
zero_n2_s07_133.py 8457db5acce6e4bf2bc462c9af9ced00e10db458081036771d39665fe8779115
ZERO_N2_WINDOWS_32.json 4917fe4ed44522453da3e470e1edac5497a75203680a2d523b53b7c17af23baf
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
noise_driver_r5.sh c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
space_gate_r2.py b4acb186c048196c15e6c9afd1d7de393b29006bef1f594959f5b03fa16b107b
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
ALLOT_139_r1.txt 46397a7679137342fe46da6cbf0da41cc2f2cd4981270c896452e5a5eb8a9318
LIST
grep -q '"verdict": "pass"' FULL_INPUTS_VERIFIED_133.json || { echo "LAUNCH_REFUSED inputs not re-verified"; exit 3; }
test ! -e waiter.sh && test ! -e zero_n2_01 && test ! -e noise/driver.log
[ -e noise/RESERVE.json ] || echo '{"components": {"mtr08_formal_ledger": 55027705840, "mtr08_certificate_a": 55027705840, "mtr08_ckpt_replica_and_receipt": 784590015}}' > noise/RESERVE.json
echo "RESERVE $(cat noise/RESERVE.json)"
cat > waiter.sh <<'WEOF'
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
WEOF
nohup setsid bash waiter.sh > waiter.log 2>&1 < /dev/null &
echo "WAITER_SUBMITTED $!"
sleep 5
cat waiter.log | cut -c1-300
df -B1 --output=avail "$N" | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
echo CL1017_14_LAUNCH_END
