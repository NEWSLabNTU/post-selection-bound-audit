# Batch 2 item 4 part B preparation (research 11, 2026-12-26), third read-only look: code text of AutoBot arms.py
# lines 50-100 (where the history feature rows come from), the config.json strings that name f0 / hist / feature
# files (paths only), and name, size, digest and header line (column names) of those files when they exist.
# No truth, label, stream, ledger or journal file.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
sed -n 50,100p $A/deploy/dev35/womdr/arms.py | cut -c1-200
echo "== config strings"
grep -o -E '"[^"]*(f0|hist|HIST|FEATURES|feature)[^"]*"' $A/bindings/config.json | sort -u | head -30
echo "== f0 folder"
ls -la /home/thsxw/cl436_womd_reader/f0 2>/dev/null | head -30
for F in /home/thsxw/cl436_womd_reader/f0/*HIST* /home/thsxw/cl436_womd_reader/f0/*hist*; do
  [ -f "$F" ] && { echo "HEADER $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}') $F"; head -n 1 "$F" | cut -c1-1200; }
done
echo "DATE $(date '+%F %T %z')"
