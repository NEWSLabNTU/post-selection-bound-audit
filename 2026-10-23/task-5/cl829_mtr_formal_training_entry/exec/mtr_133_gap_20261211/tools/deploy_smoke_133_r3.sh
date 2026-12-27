set -eu
# CL1017-13: put noise driver r3 into the own 133 runtime directory (no overwrite, digest checked) and run a detached
# CPU-only smoke of its DenseTNT-seen stop (stand-in model, no card, nice 10). The positive case uses an own harmless
# process whose name matches a test pattern (sleep 60, renamed with exec -a); no other process is touched.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
date -Iseconds
test ! -e tools/noise_driver_133_r3.sh
test ! -e smoke3
echo "DENSE_PROCS_NOW $(pgrep -u thsxw -f '[r]un_ledger_133|[p]redict_ledger_133' | tr '\n' ' ')"
cat > tools/noise_driver_133_r3.sh <<'PAYLOADEOF'
set -u
# CL1017-07 step 2 driver on 133, r3 (r2 4cce06da ran only in the CPU smoke). Added per supplement CL1017-13: no new
# segment once a DenseTNT ledger process (run_ledger_133 / predict_ledger_133, read from the process table only) has been
# seen on 133; the first sighting writes ROOT/DENSE08_SEEN and every later start refuses while it exists.
# r2 header follows. 0.1 m noise for seed 07 in window
# segments, one process per segment, in manifest order from ordinal START to END (default 5858).
# Before each new segment: no ROOT/HOLD_NEW_SEGMENTS (set when step 3 may start), no ROOT/STOP_NOW, card free >= 12288 MiB
# (as run_s07.sh), and, added per supplement CL1017-10, the root space gate tools/space_gate_133.py. A failed check stops
# the driver before that segment, recorded. A running segment is never interrupted by the hold; STOP_NOW stops it at the
# next window boundary. Any nonzero segment exit ends the driver (no automatic rerun). Added per CL1017-10: after each
# segment that exits 0, a detached tools/nas_copy_133.sh verifies the segment and copies it to the NAS; nothing deleted.
# Arguments: START SEG [END]. CPU mechanics smoke only: NOISE_MODE=synthetic (stand-in model, no card), NOISE_ROOT, NAS_PARENT.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
lo=${1:?start ordinal}; SEG=${2:-750}; END=${3:-5858}
MODE=${NOISE_MODE:-real}; R=${NOISE_ROOT:-noise}
NASP=${NAS_PARENT:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_0p1m_20261211}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
echo "NOISE_DRIVER_START mode $MODE from $lo to $END seg $SEG root $R nas $NASP gpu $G $(date -Iseconds)"
while [ "$lo" -lt "$END" ]; do
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next_lo $lo $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next_lo $lo $(date -Iseconds)"; break; }
  dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
  [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
  [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next_lo $lo $(date -Iseconds)"; break; }
  hi=$((lo + SEG)); [ "$hi" -gt "$END" ] && hi=$END
  name=$(printf 'seg_%04d_%04d' "$lo" "$hi")
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next_lo $lo $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_133.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next_lo $lo $(date -Iseconds)"; break; }
  echo "NOISE_SEGMENT_START $name free_mib $m $(date -Iseconds)"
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
  nohup setsid bash tools/nas_copy_133.sh "$D/$R/$name" "$NASP" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
  echo "NAS_COPY_SUBMITTED $name pid $!"
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
  lo=$hi
done
echo "NOISE_DRIVER_END next_lo $lo $(date -Iseconds)"
PAYLOADEOF
test "$(sha256sum tools/noise_driver_133_r3.sh | cut -d' ' -f1)" = 5101a8b3fa4db1710763382513153b4d90eb47a2eb331f6ae8348f3e3441d4f5 || { echo DEPLOY_DIGEST_MISMATCH; exit 3; }
echo "DEPLOY_OK noise_driver_133_r3.sh"
mkdir smoke3
cat > smoke3/smoke3.sh <<'SMOKEEOF'
D=/var/tmp/thsxw_mtr_womd07_133_20261211
NASS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_smoke_20261211/smoke3
cd "$D"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "SMOKE3_START $(date -Iseconds)"
mkdir -p smoke3/a smoke3/b
echo 55027705840 > smoke3/a/B_RESERVE_BYTES; echo 55027705840 > smoke3/b/B_RESERVE_BYTES
echo "== A must stop: own test process matching the test pattern"
bash -c 'exec -a cl1017_fake_dense_marker sleep 60' &
sleep 1
NOISE_MODE=synthetic NOISE_ROOT=smoke3/a NAS_PARENT="$NASS" DENSE_PATTERN='[c]l1017_fake_dense_marker' bash tools/noise_driver_133_r3.sh 0 3 3 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)'
ls smoke3/a; cat smoke3/a/DENSE08_SEEN
echo "== C must stop on the marker alone (pattern that matches nothing)"
NOISE_MODE=synthetic NOISE_ROOT=smoke3/a NAS_PARENT="$NASS" DENSE_PATTERN='[n]o_such_process_cl1017_xyz' bash tools/noise_driver_133_r3.sh 0 3 3 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)'
echo "== B must run one segment: default DenseTNT pattern, nothing running"
NOISE_MODE=synthetic NOISE_ROOT=smoke3/b NAS_PARENT="$NASS" bash tools/noise_driver_133_r3.sh 0 3 3 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT|NAS_COPY_SUBMITTED)'
ls smoke3/b
for i in $(seq 1 30); do [ -e smoke3/b/seg_0000_0003/NAS_COPY_VERIFIED.json ] && break; sleep 5; done
cat smoke3/b/seg_0000_0003.nascopy.log | cut -c1-400
echo "SMOKE3_DONE $(date -Iseconds)"
SMOKEEOF
nohup setsid nice -n 10 bash smoke3/smoke3.sh > smoke3/smoke3.log 2>&1 < /dev/null &
echo "SMOKE3_SUBMITTED $!"
sleep 40
grep -vE 'UserWarning|IntTensor|warnings.warn' smoke3/smoke3.log | cut -c1-500
echo CL1017_13_DEPLOY_END
