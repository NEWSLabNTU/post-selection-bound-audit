set -eu
# CL1017-14 on 139, r2 (r1 081169173 stopped at its NAS step: 139 mounts the NAS read-only; everything before that step
# was done and stays). Adds driver r5 (per-host allotments instead of NAS claims) and the allotment files, then starts one
# detached CPU job (nice 10, ionice idle): verify the full inputs again into N/FULL_INPUTS_VERIFIED_133.json, then the
# mechanics smoke of driver r5 with two drivers (host 139 and a stand-in x133, disjoint allotments of a 4-segment smoke
# plan, no NAS). No card, no labels; the seed-07 runtime R and its certificate are not touched.
umask 077
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
cd "$N"
date -Iseconds
test -d tools && test -d ref_formal/w && test ! -e tools/noise_driver_r5.sh && test ! -e setup_job.sh
cat > tools/noise_driver_r5.sh <<'PAYLOADEOF'
set -u
# CL1017-14 seed-07 0.1 m noise driver r5, one script for 133 and 139 (r4 f00ba7df never ran: it took segments through
# claim directories on the NAS, which 139 mounts read-only). One plan, tools/PLAN_S07_0P1M.txt (lines "name lo hi",
# digest PLAN_SHA), is shared by both hosts; the executor keeps one allotment table on the PC and gives each host a
# disjoint list of segment names (NOISE_ALLOT, run in the listed order), so no segment is run on both. Before each
# segment: no ROOT/HOLD_NEW_SEGMENTS, no ROOT/STOP_NOW, with DENSE_CHECK=1 no DenseTNT ledger process seen (supplement
# CL1017-13; ROOT/DENSE08_SEEN), card free >= 12288 MiB (as run_s07.sh), and the space gate tools/space_gate_r2.py
# (ROOT/RESERVE.json plus this segment's expected bytes); a failed check ends the driver before the segment. STOP_NOW also
# stops a running segment at its next window boundary (reply CL1017-15). After a segment process exits 0:
# ROOT/<name>/SEGMENT_HOST_<time>.json, then detached: with NAS_PARENT set, tools/nas_copy_r2.sh (verify, copy, read
# back); without it, tools/verify_seg_133.py only (the segment stays local until relayed). Nothing is deleted. A nonzero
# exit ends the driver. Environment: NOISE_D, NOISE_HOST, NOISE_ALLOT, PLAN_SHA, NAS_PARENT (may be empty), DENSE_CHECK,
# NOISE_ROOT (default noise), NOISE_MODE (real; synthetic = CPU stand-in for the mechanics smoke, no card gate), PLAN_FILE
# (default tools/PLAN_S07_0P1M.txt).
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; AL=${NOISE_ALLOT:?}; PS=${PLAN_SHA:?}; NASP=${NAS_PARENT:-}
DC=${DENSE_CHECK:-0}; R=${NOISE_ROOT:-noise}; MODE=${NOISE_MODE:-real}; PF=${PLAN_FILE:-tools/PLAN_S07_0P1M.txt}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
[ "$(sha256sum < "$PF" | cut -d' ' -f1)" = "$PS" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
echo "NOISE_DRIVER_START host $HOST mode $MODE allot $AL ($(tr '\n' ' ' < "$AL")) root $R nas ${NASP:-none} plan $PS gpu $G $(date -Iseconds)"
while read -r -u 3 name; do
  [ -n "$name" ] || continue
  set -- $(grep "^$name " "$PF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $name not in the plan"; break; }
  lo=$2; hi=$3
  [ -e "$R/$name/SEG_VERIFIED.json" ] && { echo "NOISE_SEGMENT_ALREADY_VERIFIED $name"; continue; }
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; break; }
  if [ "$DC" = 1 ]; then
    dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
    [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
    [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next $name $(date -Iseconds)"; break; }
  fi
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_r2.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next $name $(date -Iseconds)"; break; }
  t0=$(date -Iseconds)
  echo "NOISE_SEGMENT_START $name range $lo $hi host $HOST free_mib $m $t0"
  apps APPS_BEFORE
  if [ "$MODE" = real ]; then
    CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW"
  else
    CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW" synthetic
  fi
  rc=$?
  apps APPS_AFTER
  echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
  [ "$rc" -eq 0 ] || break
  printf '{"host": "%s", "hostname": "%s", "gpu": "%s", "mode": "%s", "segment": "%s", "range": [%d, %d], "started": "%s", "ended": "%s", "rc": %d}\n' \
    "$HOST" "$(hostname)" "$G" "$MODE" "$name" "$lo" "$hi" "$t0" "$(date -Iseconds)" "$rc" > "$R/$name/SEGMENT_HOST_$(date +%Y%m%dT%H%M%S).json"
  if [ -n "$NASP" ]; then
    nohup setsid bash tools/nas_copy_r2.sh "$D" "$D/$R/$name" "$NASP" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
    echo "NAS_COPY_SUBMITTED $name pid $!"
  else
    nohup setsid runtime/bin/python -I -B tools/verify_seg_133.py "$D" "$D/$R/$name" > "$R/$name.verify.log" 2>&1 < /dev/null &
    echo "VERIFY_SUBMITTED $name pid $!"
  fi
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
done 3< "$AL"
echo "NOISE_DRIVER_END $(date -Iseconds)"
PAYLOADEOF
cat > tools/ALLOT_139_r1.txt <<'PAYLOADEOF'
seg_0000_0750
seg_0750_1500
seg_1500_2250
seg_2250_3000
PAYLOADEOF
cat > tools/ALLOT_SMOKE_A.txt <<'PAYLOADEOF'
seg_0000_0002
seg_0002_0004
PAYLOADEOF
cat > tools/ALLOT_SMOKE_B.txt <<'PAYLOADEOF'
seg_0006_0008
seg_0004_0006
PAYLOADEOF
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "SETUP_DIGEST_MISMATCH $f"; exit 3; }
  echo "SETUP_OK $f $h"
done <<'LIST'
noise_driver_r5.sh c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
ALLOT_139_r1.txt 46397a7679137342fe46da6cbf0da41cc2f2cd4981270c896452e5a5eb8a9318
ALLOT_SMOKE_A.txt e2101f0c230fc9d5e63549cc72a6cbc9aae82d356c968d30ad3dfa3dac2e75f4
ALLOT_SMOKE_B.txt 04a8d39904df9138d2550fadabe25340b013de03fe9e7c1bf6a9686ded95d570
PLAN_SMOKE.txt 39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
LIST
printf 'seg_0000_0002\nseg_9999_9999\n' > tools/ALLOT_SMOKE_BAD.txt
cat > setup_job.sh <<'JOBEOF'
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
cd "$N"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "JOB_START $(date -Iseconds)"
runtime/bin/python -B tools/verify_inputs_133.py full_inputs FULL_INPUTS_VERIFIED_133.json; echo "VERIFY_INPUTS_RC $?"
mkdir -p smoke/h139 smoke/hx133 smoke/bad
for d in h139 hx133 bad; do echo '{"components": {"smoke": 1}}' > smoke/$d/RESERVE.json; done
PS=39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06
E="NOISE_D=$N PLAN_SHA=$PS PLAN_FILE=tools/PLAN_SMOKE.txt NOISE_MODE=synthetic NAS_PARENT="
env $E NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_SMOKE_A.txt NOISE_ROOT=smoke/h139 bash tools/noise_driver_r5.sh > smoke/driver_h139.log 2>&1 &
p1=$!
env $E NOISE_HOST=x133 NOISE_ALLOT=tools/ALLOT_SMOKE_B.txt NOISE_ROOT=smoke/hx133 bash tools/noise_driver_r5.sh > smoke/driver_hx133.log 2>&1 &
p2=$!
wait $p1; echo "DRIVER_H139_RC $?"; wait $p2; echo "DRIVER_HX133_RC $?"
for i in $(seq 1 60); do c=$(ls smoke/h139/*/SEG_VERIFIED.json smoke/hx133/*/SEG_VERIFIED.json 2>/dev/null | wc -l); [ "$c" -ge 4 ] && break; sleep 5; done
for l in smoke/driver_h139.log smoke/driver_hx133.log; do echo "-- $l"; grep -E '^(NOISE_DRIVER|NOISE_SEGMENT|VERIFY_SUBMITTED|SPACE_GATE_REFUSED)' "$l" | cut -c1-220; done
echo "-- verified"; cat smoke/h139/*.verify.log smoke/hx133/*.verify.log | cut -c1-260
echo "-- host receipts"; cat smoke/h139/seg_*/SEGMENT_HOST_*.json smoke/hx133/seg_*/SEGMENT_HOST_*.json
echo "-- second pass of host 139 must run nothing"
env $E NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_SMOKE_A.txt NOISE_ROOT=smoke/h139 bash tools/noise_driver_r5.sh 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)' | cut -c1-200
echo "-- must refuse: allotment names a segment outside the plan"
env $E NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_SMOKE_BAD.txt NOISE_ROOT=smoke/bad bash tools/noise_driver_r5.sh 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)' | cut -c1-200
echo "-- must refuse: wrong plan digest"
env NOISE_D=$N PLAN_SHA=0000 PLAN_FILE=tools/PLAN_SMOKE.txt NOISE_MODE=synthetic NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_SMOKE_A.txt NOISE_ROOT=smoke/bad bash tools/noise_driver_r5.sh; echo "WRONG_PLAN_RC $?"
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid nice -n 10 ionice -c 3 bash setup_job.sh > setup_job.log 2>&1 < /dev/null &
echo "SETUP_JOB_SUBMITTED $!"
df -B1 --output=avail "$N" | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
grep -E '^(LEDGER_PROGRESS certificate|READBACK|LEDGER_STAGE)' /var/tmp/thsxw_mtr_womd07_139_20261210/production.log | tail -2
echo CL1017_14_SETUP2_END
