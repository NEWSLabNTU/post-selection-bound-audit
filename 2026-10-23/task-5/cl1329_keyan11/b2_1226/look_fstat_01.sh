# F_statistics opening, step 1 (research 11, 2026-12-26; owner agreed 10:45 "我同意开", order via 统筹): find where the
# NDPNet and DenseTNT first-read records named F_statistics sit and which file binds their digests.  Read-only.
# Prints: names, sizes, times of the entries of the two journal folders (depth 3, names only, no content); in each
# first-read program tree, code lines that name F_statistics or the journal folder (code text only, capped); and in
# the run's own listing files (t1/FILES.json, admin/result.json, launch/SHA256SUMS, DenseTNT returned/ and facts/),
# the lines that name F_statistics (name and digest strings, capped).  Opens no record and no per-window file.
# Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
for J in $N/journal $D/journal $D/reader-journal; do
  echo "== JOURNAL $J"
  find "$J" -maxdepth 3 -printf '%y %s %TY-%Tm-%Td_%TH:%TM:%TS %p\n' 2>/dev/null | sort -k4 | head -120
  echo "COUNT $(find "$J" -maxdepth 3 2>/dev/null | wc -l)"
done
for T in $N/code $D/code; do
  echo "== CODE $T"
  grep -rn -E "F_statistics|'journal'|\"journal\"|/journal" "$T" --include=*.py 2>/dev/null | head -40 | cut -c1-230
done
echo "== LISTINGS"
for F in $N/t1/FILES.json $N/admin/result.json $N/launch/SHA256SUMS $N/code/FILES.json; do
  [ -f "$F" ] && grep -o -E '[^",{}]{0,120}F_statistics[^",{}]{0,120}' "$F" | head -12 | sed "s|^|$F: |"
done
# DenseTNT: path-like tokens and 64-hex digests only, never other text, so no DenseTNT number can reach this output.
for F in $(find $D/returned $D/facts $D/T1.private $D/KIT24.json -maxdepth 2 -type f 2>/dev/null | head -60); do
  if grep -q "F_statistics" "$F" 2>/dev/null; then
    echo "DTFILE $F"
    grep -o -E '[A-Za-z0-9_./-]*F_statistics[A-Za-z0-9_./-]*' "$F" | sort -u | head -8 | sed 's|^|  NAME |'
    grep "F_statistics" "$F" | grep -o -E '\b[0-9a-f]{64}\b' | sort -u | head -8 | sed 's|^|  SHA |'
  fi
done
echo "DATE $(date '+%F %T %z')"
