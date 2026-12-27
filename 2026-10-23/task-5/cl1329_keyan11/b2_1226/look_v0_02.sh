# Batch 2 item 4 part B preparation (research 11, 2026-12-26), second read-only look: code text of the AutoBot formal
# tree that builds dev (arms.py lines 100-160) and the lines of its other modules that read a history 'v0' field.
# Code only; no record, truth, label, stream, ledger or journal file.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr
echo "ARMS $(sha256sum $A/arms.py | awk '{print $1}')"
sed -n 100,160p $A/arms.py | cut -c1-200
echo "== history v0 readers"
grep -n -E "\['v0'\]|\"v0\"|hist\[|HISTORY|history_path|v0=" $A/*.py | head -30 | cut -c1-220
echo "DATE $(date '+%F %T %z')"
