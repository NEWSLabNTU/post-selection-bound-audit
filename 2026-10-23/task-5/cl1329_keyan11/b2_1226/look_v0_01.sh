# Batch 2 item 4 part B preparation (research 11, 2026-12-26): where each WOMD cell's speed field v0 is stored.
# Read-only.  Prints: SHA-256 and size of the T1 history file k31_a.jsonl and the key names of its first line (no
# value); the header line (column names only) of the AutoBot F0 feature files; in the AutoBot formal code tree, the lines
# that set or pass v0 / ego_speed / score_ext (code text, at most 40 lines, 220 characters).  No truth, label, stream,
# ledger or journal file.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
I=/mnt/evo/thsxw/cl1137_reader_real_inputs
for f in "$I/k31_a.jsonl" "$I/inputs/windows.jsonl" "$I/inputs/indexes/cache/WINDOWS.jsonl"; do
  if [ -f "$f" ]; then echo "FILE $(stat -c '%s %y' "$f") $(sha256sum "$f" | awk '{print $1}') $f"; else echo "ABSENT $f"; fi
done
echo "== KEYS k31_a.jsonl first line"
head -n 1 "$I/k31_a.jsonl" | grep -o -E '"[A-Za-z_][A-Za-z0-9_]*": ?' | tr -d '": ' | tr '\n' ' '; echo
for s in 20261006 20261007 20261008; do
  F=/home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s$s.csv
  if [ -f "$F" ]; then echo "HEADER $s $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"; head -n 1 "$F" | cut -c1-1500; else echo "ABSENT $F"; fi
done
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35
echo "== CODE lines in $A/womdr"
grep -n -E 'v0|ego_speed|score_ext\(|first_donor\(' $A/womdr/*.py 2>/dev/null | head -40 | cut -c1-220
echo "DATE $(date '+%F %T %z')"
