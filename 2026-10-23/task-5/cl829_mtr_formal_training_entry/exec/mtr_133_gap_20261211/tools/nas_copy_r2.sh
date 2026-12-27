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
