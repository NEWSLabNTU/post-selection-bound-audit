set -eu
# CL1017-10: put the space-gate / segment-verify / NAS-copy tools and noise driver r2 into the own 133 runtime directory
# (no overwrite, digests checked) and start a detached CPU-only mechanics smoke (SyntheticMTR stand-in, no card, nice 10,
# 4 threads) of driver r2 on windows [0,6) in two segments, the NAS copy and read-back of both, and five must-fail cases.
# Writes only under the own directory and a NAS smoke directory s07_133_noise_smoke_20261211 (about 90 MB, kept).
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
date -Iseconds
for f in space_gate_133.py verify_seg_133.py nas_copy_133.sh noise_driver_133_r2.sh; do test ! -e "tools/$f"; done
test ! -e smoke2
cat > tools/space_gate_133.py <<'PAYLOADEOF'
"""CL1017-10 section 2: root-partition space gate on 133 before a new seed-07 noise segment.

Usage: runtime/bin/python -I -B tools/space_gate_133.py RUNTIME NOISE_ROOT LO HI
need = 29,016,860,839 B (DenseTNT 07 ledger directory, the DenseTNT 08 start check)
     + B reserve (integer in NOISE_ROOT/B_RESERVE_BYTES, set by the executor: the bytes the 08 certificate B part may
       still write on this partition)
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

DENSETNT_07_LEDGER_BYTES = 29016860839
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
        reserve = int((root / "B_RESERVE_BYTES").read_text().strip())
        assert reserve >= 0
    except Exception as exc:
        print("SPACE_GATE_REFUSED B reserve file missing or malformed: %r" % (exc,), flush=True)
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
    need = DENSETNT_07_LEDGER_BYTES + reserve + seg_bytes
    free = shutil.disk_usage(str(runtime)).free
    out = {"range": [lo, hi], "free": free, "need": need, "densetnt_07_ledger": DENSETNT_07_LEDGER_BYTES,
           "b_reserve": reserve, "segment_actions": seg_actions, "bytes_per_action": bpa,
           "bytes_per_action_source": "measured" if measured else "prior_12_09", "segment_expected_bytes": seg_bytes,
           "measured_segments": measured, "pass": free >= need}
    print("SPACE_GATE", json.dumps(out, sort_keys=True), flush=True)
    return 0 if free >= need else 3


if __name__ == "__main__":
    sys.exit(main())
PAYLOADEOF
cat > tools/verify_seg_133.py <<'PAYLOADEOF'
"""CL1017-10 section 2: check one finished seed-07 noise segment against its own receipts before it is copied off 133.

Usage: runtime/bin/python -I -B tools/verify_seg_133.py RUNTIME SEG_DIR
Checks: the latest END_*.json says range_complete; for each kind the LEDGER.jsonl lines cover exactly the expected
windows of the range once each (n2: every window; n1 and n1b: windows with outside candidates), each line's ordinal and
window id agree with INPUT.json, each listed shard exists with that SHA-256, and no shard is unlisted.
Then writes SHA256SUMS.txt (every file of the segment except SHA256SUMS.txt, SEG_VERIFIED.json and
NAS_COPY_VERIFIED.json, relative paths, sorted) and SEG_VERIFIED.json. Refuses when SEG_VERIFIED.json already exists.
Prints SEG_VERIFIED {json}; exit 0 pass, 3 refused or failed.
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

KINDS = ("n1", "n1b", "n2")
SKIP = {"SHA256SUMS.txt", "SEG_VERIFIED.json", "NAS_COPY_VERIFIED.json"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic(p, text):
    tmp = Path(str(p) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def fail(msg):
    print("SEG_VERIFY_FAILED", msg, flush=True)
    return 3


def main():
    runtime, seg = Path(sys.argv[1]), Path(sys.argv[2])
    if (seg / "SEG_VERIFIED.json").exists():
        return fail("SEG_VERIFIED.json already exists")
    ends = sorted(seg.glob("END_*.json"))
    if not ends:
        return fail("no END receipt")
    end = json.loads(ends[-1].read_text())
    if not end.get("range_complete"):
        return fail("latest END receipt is not range_complete: %s" % ends[-1].name)
    lo, hi = end["range"]
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    first = items[lo:hi]
    want = {"n2": [i["meta"]["window_id"] for i in first]}
    want["n1"] = want["n1b"] = [i["meta"]["window_id"] for i in first if i["meta"]["cand_ids"]]
    per_kind = {}
    for kind in KINDS:
        lines = [json.loads(x) for x in (seg / kind / "LEDGER.jsonl").read_text().splitlines()] \
            if (seg / kind / "LEDGER.jsonl").is_file() else []
        ids = [r["window_id"] for r in lines]
        if len(ids) != len(set(ids)) or set(ids) != set(want[kind]):
            return fail("%s ledger covers %d windows (%d distinct), expected %d" % (kind, len(ids), len(set(ids)), len(want[kind])))
        for r in lines:
            k = r["ordinal"]
            if not lo <= k < hi or items[k]["meta"]["window_id"] != r["window_id"]:
                return fail("%s ordinal %s does not match window %s" % (kind, k, r["window_id"]))
            if sha(seg / kind / r["file"]) != r["sha256"]:
                return fail("%s shard digest differs: %s" % (kind, r["file"]))
        listed = {r["file"] for r in lines}
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()} if (seg / kind / "w").is_dir() else set()
        if present != listed:
            return fail("%s has %d shards on disk, %d listed" % (kind, len(present), len(listed)))
        per_kind[kind] = {"windows": len(lines), "rows": sum(int(r["n_rows"]) for r in lines)}
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith(".tmp"))
    sums = "".join("%s  %s\n" % (sha(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "range": [lo, hi], "windows": hi - lo, "end_receipt": ends[-1].name, "kinds": per_kind,
           "files": len(files), "bytes": sum(p.stat().st_size for p in files),
           "sha256sums_sha256": hashlib.sha256(sums.encode("utf-8")).hexdigest(),
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
PAYLOADEOF
cat > tools/nas_copy_133.sh <<'PAYLOADEOF'
set -u
# CL1017-10 section 2: copy one finished seed-07 noise segment from 133 to the long-term store (NAS) and read it back.
# Usage: bash tools/nas_copy_133.sh SEG_DIR NAS_PARENT
# Verifies the segment first (tools/verify_seg_133.py, unless SEG_VERIFIED.json exists), copies it to
# NAS_PARENT/<name>.copying, checks every file there against SHA256SUMS.txt and the file count, renames to
# NAS_PARENT/<name>, then writes SEG_DIR/NAS_COPY_VERIFIED.json. Deletes nothing (no deletion permission): the 133 copy
# stays and the space gate counts it. Refuses when the destination or a .copying directory already exists.
# Limitation: the read-back goes through this host's file cache, so it may not reread the NAS disk itself.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
S="${1:?segment dir}"; P="${2:?nas parent}"; n=$(basename "$S")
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
cat > tools/noise_driver_133_r2.sh <<'PAYLOADEOF'
set -u
# CL1017-07 step 2 driver on 133, r2 (r1 noise_driver_133.sh ead51cdc never ran). 0.1 m noise for seed 07 in window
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
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "DEPLOY_DIGEST_MISMATCH $f"; exit 3; }
  echo "DEPLOY_OK $f $h"
done <<'LIST'
space_gate_133.py 4d8c2cc3ec14cd5cb4710448ce5d0c7baea244b9495f9ae1231783352fdad103
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
nas_copy_133.sh edd6d2e1c40712ed57a640c58a6dd676b49faa97d061135c0662324d6dac3c66
noise_driver_133_r2.sh 4cce06daedebc2fb9eac446443870245a317f611b3629ea9369ae9dda1e51b10
LIST
mkdir smoke2
cat > smoke2/smoke2.sh <<'SMOKEEOF'
D=/var/tmp/thsxw_mtr_womd07_133_20261211
NASS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_smoke_20261211
cd "$D"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "SMOKE2_START $(date -Iseconds)"
mkdir -p smoke2/drv smoke2/neg smoke2/neg2 smoke2/prior smoke2/hold smoke2/inc smoke2/tamper
echo 55027705840 > smoke2/drv/B_RESERVE_BYTES
echo 55027705840 > smoke2/prior/B_RESERVE_BYTES
echo 1000000000000000 > smoke2/neg/B_RESERVE_BYTES
touch smoke2/hold/HOLD_NEW_SEGMENTS
echo 55027705840 > smoke2/hold/B_RESERVE_BYTES
echo "== A driver r2 synthetic, [0,6) in two segments"
NOISE_MODE=synthetic NOISE_ROOT=smoke2/drv NAS_PARENT="$NASS" bash tools/noise_driver_133_r2.sh 0 3 6 > smoke2/driver_a.log 2>&1; echo "A_DRIVER_RC $?"
grep -E '^(NOISE_DRIVER|NOISE_SEGMENT|NAS_COPY_SUBMITTED|SPACE_GATE|NOISE_END)' smoke2/driver_a.log | cut -c1-700
for i in $(seq 1 60); do [ -e smoke2/drv/seg_0000_0003/NAS_COPY_VERIFIED.json ] && [ -e smoke2/drv/seg_0003_0006/NAS_COPY_VERIFIED.json ] && break; sleep 10; done
for s in seg_0000_0003 seg_0003_0006; do echo "-- $s"; cat smoke2/drv/$s.nascopy.log | cut -c1-700; cat smoke2/drv/$s/NAS_COPY_VERIFIED.json 2>&1; done
echo "== B copy again must be ALREADY"; bash tools/nas_copy_133.sh "$D/smoke2/drv/seg_0000_0003" "$NASS"; echo "B_RECOPY_RC $?"
echo "== C gate [0,750) with measured stand-in segments"; runtime/bin/python -I -B tools/space_gate_133.py "$D" smoke2/drv 0 750; echo "C_GATE_RC $?"
echo "== D gate [0,750) prior bytes per action"; runtime/bin/python -I -B tools/space_gate_133.py "$D" smoke2/prior 0 750; echo "D_GATE_RC $?"
echo "== E must fail: reserve 1e15"; runtime/bin/python -I -B tools/space_gate_133.py "$D" smoke2/neg 0 750; echo "E_GATE_RC $?"
echo "== F must fail: reserve file missing"; runtime/bin/python -I -B tools/space_gate_133.py "$D" smoke2/neg2 0 750; echo "F_GATE_RC $?"
echo "== G must stop before a segment: driver with root smoke2/neg"; NOISE_MODE=synthetic NOISE_ROOT=smoke2/neg NAS_PARENT="$NASS" bash tools/noise_driver_133_r2.sh 0 3 3 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)'; ls smoke2/neg
echo "== H must hold: driver with root smoke2/hold"; NOISE_MODE=synthetic NOISE_ROOT=smoke2/hold NAS_PARENT="$NASS" bash tools/noise_driver_133_r2.sh 0 3 3 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)'; ls smoke2/hold
echo "== I must fail: incomplete segment"
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
touch smoke2/inc_STOP
CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_s07_133.py "$D" smoke2/inc/seg_0006_0008 6 8 smoke2/inc_STOP synthetic 2>&1 | grep -E '^NOISE_(START|END|REFUSED)' | cut -c1-300
runtime/bin/python -I -B tools/verify_seg_133.py "$D" smoke2/inc/seg_0006_0008; echo "I_VERIFY_RC $?"
echo "== J must fail: one shard byte changed"
cp -r smoke2/drv/seg_0003_0006/n1 smoke2/drv/seg_0003_0006/n1b smoke2/drv/seg_0003_0006/n2 smoke2/tamper/
cp smoke2/drv/seg_0003_0006/END_*.json smoke2/tamper/
f=smoke2/tamper/n2/w/$(ls smoke2/tamper/n2/w | head -1)
b0=$(sha256sum < "$f"); printf '\xff' | dd of="$f" bs=1 seek=100 conv=notrunc 2>/dev/null
[ "$(sha256sum < "$f")" = "$b0" ] && printf '\x00' | dd of="$f" bs=1 seek=100 conv=notrunc 2>/dev/null
[ "$(sha256sum < "$f")" = "$b0" ] && echo "J_TAMPER_NOT_APPLIED"
runtime/bin/python -I -B tools/verify_seg_133.py "$D" smoke2/tamper; echo "J_VERIFY_RC $?"
echo "== NAS smoke listing"; ls -la "$NASS" 2>&1 | head; du -sb "$NASS"/* 2>&1
echo "SMOKE2_DONE $(date -Iseconds)"
SMOKEEOF
nohup setsid nice -n 10 bash smoke2/smoke2.sh > smoke2/smoke2.log 2>&1 < /dev/null &
echo "SMOKE2_SUBMITTED $!"
echo CL1017_10_DEPLOY_END
