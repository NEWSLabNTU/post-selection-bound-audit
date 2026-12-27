# Batch 2 item 4 part B (research 11, 2026-12-26), eleventh read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., section 2, question 2, condition 4 for Wayformer): what the key "cuts" in the Wayformer first-read
# pre-label log holds.  Prints the three seeds' prelog.json whole (pre-label records written before any truth access,
# 2.8 KB each), the names in the deployed Wayformer entry folders readers39 and lib (one level), and the lines of the
# deployed code that compute the speed, the strata and the cut points (grep in named files).  No truth, label, stream,
# ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
R=/home/thsxw/WF-MAIN-CL1313-a01
E=/home/thsxw/WF-O-CL1307-a01.entry
for s in 06 07 08; do
  P=$R/WF-MAIN-CL1313-$s-a01/prelog.json
  echo "== prelog $s $(stat -c %s $P 2>/dev/null) $(sha256sum $P 2>/dev/null | cut -c1-64)"
  cat $P 2>/dev/null | cut -c1-3000; echo
done
echo "== entry folders (one level)"
ls $E | tr '\n' ' '; echo
ls $E/readers39 2>/dev/null | tr '\n' ' '; echo
ls $E/lib 2>/dev/null | tr '\n' ' '; echo
echo "== speed, strata, cuts lines in readers39/*.py and lib/*.py"
grep -n -E "history_columns|v0|speed|decile|stratum|cuts|first_donor|P10|build_prior" $E/readers39/*.py $E/lib/*.py 2>/dev/null | head -60 | cut -c1-220
echo "DATE $(date '+%F %T %z')"
