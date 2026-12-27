set -eu
# CL1017-14 on 133: put driver r5 (shared plan, per-host allotments), space gate r2 (named reserves) and NAS copy r2 in the
# own seed-07 runtime's tools, check digests, then start one detached CPU smoke (nice 10, ionice idle): driver r5 in
# synthetic mode on two 2-window segments of the smoke plan, DenseTNT check on, NAS copy r2 to the existing smoke folder
# (subfolder smoke5). No card, no labels, nothing deleted; no other account's or the seed-06 files touched.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
NS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_smoke_20261211/smoke5
cd "$D"
date -Iseconds
test ! -e tools/noise_driver_r5.sh && test ! -e smoke5 && test ! -e "$NS"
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
cat > tools/space_gate_r2.py <<'PAYLOADEOF'
"""CL1017-10/14: space gate before a new seed-07 noise segment, r2 for 133 and 139 (r1 space_gate_133.py 4d8c2cc3 had
the DenseTNT term built in and the B reserve in NOISE_ROOT/B_RESERVE_BYTES; it ran only in the CPU smoke).

Usage: runtime/bin/python -I -B tools/space_gate_r2.py RUNTIME NOISE_ROOT LO HI
need = sum of the named reserves in NOISE_ROOT/RESERVE.json ({"components": {name: bytes}}, set by the executor per host:
       on 133 the DenseTNT 07 ledger directory and the 08 certificate B part; on 139 the 08 formal ledger, the 08
       certificate A part and the 08 checkpoint)
     + expected bytes of segment [LO, HI) = its actions x bytes per action.
Bytes per action: the largest measured over this run's verified segments (bytes on disk / actions), or, before any
segment is verified, 47,415 B (the 12-09 measured N1 + N1b + N2 bytes per row; N1 and N1b rows <= actions).
Nothing is deleted, so every local copy is already outside the free bytes.
Prints SPACE_GATE {json}; exit 0 when free >= need, 3 when not or when the reserve file is missing or malformed.
"""
import json
import os
import shutil
import sys
from pathlib import Path

PRIOR_BYTES_PER_ACTION = 15683 + 15920 + 15812


def tree_bytes(p):
    return sum(f.stat().st_size for f in Path(p).rglob("*") if f.is_file())


def main():
    runtime, root, lo, hi = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    if not root.is_absolute():
        root = runtime / root
    acts = [w["n_actions"] for w in json.loads((runtime / "full_inputs" / "SELECTION.json").read_text())["windows"]]
    if not 0 <= lo < hi <= len(acts):
        print("SPACE_GATE_REFUSED range outside the manifest", flush=True)
        return 3
    try:
        components = json.loads((root / "RESERVE.json").read_text())["components"]
        assert components and all(isinstance(v, int) and v >= 0 for v in components.values())
        reserve = sum(components.values())
    except Exception as exc:
        print("SPACE_GATE_REFUSED reserve file missing or malformed: %r" % (exc,), flush=True)
        return 3
    measured = []
    for seg in sorted(root.glob("seg_*")):
        v = seg / "SEG_VERIFIED.json"
        if v.is_file():
            r = json.loads(v.read_text())["range"]
            a = sum(acts[r[0]:r[1]])
            measured.append({"segment": seg.name, "bytes": tree_bytes(seg), "actions": a})
    bpa = max((m["bytes"] / m["actions"] for m in measured), default=float(PRIOR_BYTES_PER_ACTION))
    seg_actions = sum(acts[lo:hi])
    seg_bytes = int(seg_actions * bpa + 0.999999)
    need = reserve + seg_bytes
    free = shutil.disk_usage(str(runtime)).free
    out = {"range": [lo, hi], "free": free, "need": need, "reserve_components": components,
           "reserve": reserve, "segment_actions": seg_actions, "bytes_per_action": bpa,
           "bytes_per_action_source": "measured" if measured else "prior_12_09", "segment_expected_bytes": seg_bytes,
           "measured_segments": measured, "pass": free >= need}
    print("SPACE_GATE", json.dumps(out, sort_keys=True), flush=True)
    return 0 if free >= need else 3


if __name__ == "__main__":
    sys.exit(main())
PAYLOADEOF
cat > tools/nas_copy_r2.sh <<'PAYLOADEOF'
set -u
# CL1017-10/14: copy one finished seed-07 noise segment to the long-term store (NAS) and read it back. r2 for 133 and 139
# (r1 nas_copy_133.sh edd6d2e1 had the 133 runtime directory built in; it ran only in the CPU smokes).
# Usage: bash tools/nas_copy_r2.sh RUNTIME_DIR SEG_DIR NAS_PARENT
# Verifies the segment first (tools/verify_seg_133.py, unless SEG_VERIFIED.json exists), copies it to
# NAS_PARENT/<name>.copying, checks every file there against SHA256SUMS.txt and the file count, renames to
# NAS_PARENT/<name>, then writes SEG_DIR/NAS_COPY_VERIFIED.json. Deletes nothing (no deletion permission): the local copy
# stays and the space gate counts it. Refuses when the destination or a .copying directory already exists.
# Limitation: the read-back goes through this host's file cache, so it may not reread the NAS disk itself.
D="${1:?runtime dir}"; S="${2:?segment dir}"; P="${3:?nas parent}"; n=$(basename "$S")
cd "$D" || exit 3
umask 077
echo "NAS_COPY_START $n $(date -Iseconds)"
[ -e "$S/NAS_COPY_VERIFIED.json" ] && { echo "NAS_COPY_ALREADY $n"; exit 0; }
if [ ! -e "$S/SEG_VERIFIED.json" ]; then
  runtime/bin/python -I -B tools/verify_seg_133.py "$D" "$S" || { echo "NAS_COPY_REFUSED $n segment did not verify"; exit 3; }
fi
mkdir -p "$P" || { echo "NAS_COPY_FAILED mkdir"; exit 5; }
[ -e "$P/$n" ] && { echo "NAS_COPY_REFUSED $n destination exists"; exit 3; }
[ -e "$P/$n.copying" ] && { echo "NAS_COPY_REFUSED $n an earlier .copying exists"; exit 3; }
cp -r "$S" "$P/$n.copying" || { echo "NAS_COPY_FAILED cp $(date -Iseconds)"; exit 5; }
echo "NAS_COPY_COPIED $n $(date -Iseconds)"
( cd "$P/$n.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt ) || { echo "NAS_COPY_FAILED readback $(date -Iseconds)"; exit 5; }
nl=$(wc -l < "$S/SHA256SUMS.txt")
nf=$(cd "$P/$n.copying" && find . -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json ! -name NAS_COPY_VERIFIED.json | wc -l)
[ "$nl" -eq "$nf" ] || { echo "NAS_COPY_FAILED count listed $nl copied $nf"; exit 5; }
mv "$P/$n.copying" "$P/$n" || { echo "NAS_COPY_FAILED rename"; exit 5; }
by=$(du -sb "$P/$n" | cut -f1)
ss=$(sha256sum "$S/SHA256SUMS.txt" | cut -d' ' -f1)
printf '{"segment": "%s", "nas_path": "%s", "files": %d, "nas_bytes": %d, "sha256sums_sha256": "%s", "verified": "%s"}\n' \
  "$n" "$P/$n" "$nl" "$by" "$ss" "$(date -Iseconds)" > "$S/NAS_COPY_VERIFIED.json.tmp" && mv "$S/NAS_COPY_VERIFIED.json.tmp" "$S/NAS_COPY_VERIFIED.json"
echo "NAS_COPY_DONE $n files $nl nas_bytes $by sums $ss $(date -Iseconds)"
PAYLOADEOF
cat > tools/PLAN_S07_0P1M.txt <<'PAYLOADEOF'
seg_0000_0750 0 750
seg_0750_1500 750 1500
seg_1500_2250 1500 2250
seg_2250_3000 2250 3000
seg_3000_3750 3000 3750
seg_3750_4500 3750 4500
seg_4500_5250 4500 5250
seg_5250_5858 5250 5858
PAYLOADEOF
cat > tools/PLAN_SMOKE.txt <<'PAYLOADEOF'
seg_0000_0002 0 2
seg_0002_0004 2 4
seg_0004_0006 4 6
seg_0006_0008 6 8
PAYLOADEOF
cat > tools/ALLOT_133_r1.txt <<'PAYLOADEOF'
seg_5250_5858
seg_4500_5250
seg_3750_4500
seg_3000_3750
PAYLOADEOF
cat > tools/ALLOT_SMOKE_B.txt <<'PAYLOADEOF'
seg_0006_0008
seg_0004_0006
PAYLOADEOF
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "DEPLOY_DIGEST_MISMATCH $f"; exit 3; }
  echo "DEPLOY_OK $f $h"
done <<'LIST'
noise_driver_r5.sh c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
space_gate_r2.py b4acb186c048196c15e6c9afd1d7de393b29006bef1f594959f5b03fa16b107b
nas_copy_r2.sh f609a5d43fb550484a7df7232b4ed083fe555de28efca9dd2c047931191e3185
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
PLAN_SMOKE.txt 39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06
ALLOT_133_r1.txt 7aafac940861e44504f7c526ab8b3115930b7018ffff4063d961ee1af8a3fe8f
ALLOT_SMOKE_B.txt 04a8d39904df9138d2550fadabe25340b013de03fe9e7c1bf6a9686ded95d570
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
LIST
mkdir -p smoke5/h133 "$NS"
echo '{"components": {"smoke": 1}}' > smoke5/h133/RESERVE.json
cat > smoke5_job.sh <<'JOBEOF'
D=/var/tmp/thsxw_mtr_womd07_133_20261211
NS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_smoke_20261211/smoke5
cd "$D"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "JOB_START $(date -Iseconds)"
NOISE_D="$D" NOISE_HOST=133 NOISE_ALLOT=tools/ALLOT_SMOKE_B.txt PLAN_SHA=39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06 \
  PLAN_FILE=tools/PLAN_SMOKE.txt NAS_PARENT="$NS" DENSE_CHECK=1 NOISE_ROOT=smoke5/h133 NOISE_MODE=synthetic bash tools/noise_driver_r5.sh > smoke5/driver.log 2>&1
echo "DRIVER_RC $?"
for i in $(seq 1 60); do c=$(ls smoke5/h133/*/NAS_COPY_VERIFIED.json 2>/dev/null | wc -l); [ "$c" -ge 2 ] && break; sleep 5; done
grep -E '^(NOISE_DRIVER|NOISE_SEGMENT|NAS_COPY_SUBMITTED|SPACE_GATE)' smoke5/driver.log | cut -c1-300
grep -h -E 'NAS_COPY_(DONE|ALREADY|REFUSED|FAILED)' smoke5/h133/*.nascopy.log | cut -c1-250
ls "$NS"; for s in "$NS"/seg_*; do echo "$(basename "$s") files $(find "$s" -type f | wc -l)"; done
cat smoke5/h133/seg_*/SEGMENT_HOST_*.json
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid nice -n 10 ionice -c 3 bash smoke5_job.sh > smoke5_job.log 2>&1 < /dev/null &
echo "SMOKE5_SUBMITTED $!"
echo "SEED06_PROCS $(pgrep -u thsxw -f 'certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py' | tr '\n' ' ')"
df -B1 --output=avail "$D" | tail -n 1 | sed 's/^/ROOT_AVAIL /'
echo CL1017_14_DEPLOY133_END
