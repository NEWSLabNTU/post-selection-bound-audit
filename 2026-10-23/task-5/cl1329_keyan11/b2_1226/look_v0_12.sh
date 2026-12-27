# Batch 2 item 4 part B (research 11, 2026-12-26), twelfth read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., question 2, condition 4 for Wayformer).  The Wayformer first-read pre-label log holds a key "cuts"
# = [19.0, 21.0] (look_v0_11, #12676).  This look finds which quantity those cut points split, in the deployed Wayformer
# first-read entry code (grep in the entry's own .py files, one level each), so the condition-4 stop is checked against
# it.  No truth, label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
E=/home/thsxw/WF-O-CL1307-a01.entry
for f in $E/*.py $E/wayformer/*.py $E/wfledger/*.py; do
  echo "PY ${f#$E/} $(sha256sum $f | cut -c1-64)"
done
echo "== lines naming cuts, tercile, occupancy, speed or v0"
grep -n -E "cuts|tercile|quantile|occupancy|speed|\bv0\b" $E/*.py $E/wayformer/*.py $E/wfledger/*.py 2>/dev/null | head -60 | cut -c1-220
echo "DATE $(date '+%F %T %z')"
