# CL715 supplement 01, read-only step, part 2b. Reason: s11_supp01_locate2.sh (c8fe5884) stopped at its line 9 with a bash syntax
# error (a redirection after a for-list) after its directory listings had run (#129). This file holds only the remaining reads,
# with that line fixed; nothing else changed. No data rows, no content search, prints no gain or loss value.
date -Iseconds
B=/home/thsxw/cl131
for f in $B/cl151_scoring/run.sh $B/formal_s20261008/cl167/scoring/run.sh $B/formal_s20261006/cl182/scoring/run.sh; do
  echo "==== $f"; sha256sum $f 2>&1; cat $f 2>&1; echo
done
echo "==== cl182 scoring lines inside cl182/run.sh"
grep -n -e "scoring" -e "--ledger" $B/formal_s20261006/cl182/run.sh 2>&1 | cut -c1-400 | head -20
echo "==== cl167 scoring lines inside cl167/run.sh"
grep -n -e "scoring" -e "--ledger" $B/formal_s20261008/cl167/run.sh 2>&1 | cut -c1-400 | head -20
for d in $B/formal_s20261008/cl167/scoring/out $B/formal_s20261006/cl182/scoring/out; do
  for f in $d/actions.csv $d/windows.csv; do
    if [ -f $f ]; then sha256sum $f; head -1 $f | cut -c1-600; echo "rows $(wc -l < $f)"; fi
  done
  if [ -f $d/SUMMARY.json ]; then sha256sum $d/SUMMARY.json; cat $d/SUMMARY.json; echo; fi
done
echo "==== desc out: digests, header line of T1_B1.csv, BANDS.json keys"
for d in $B/formal_s20261008/cl167/desc/out $B/formal_s20261006/cl182/desc/out; do
  sha256sum $d/T1_B1.csv $d/BANDS.json
  head -1 $d/T1_B1.csv
  grep -o '"[A-Za-z0-9_^{}.,=-]*": {' $d/BANDS.json | head -30 | tr '\n' ' '; echo
done
echo "==== ledger HEADER.json and scoring output mtimes"
stat -c '%y %n' $B/formal_s20261006/ledger/HEADER.json $B/formal_s20261007/ledger/HEADER.json $B/formal_s20261008/ledger/HEADER.json \
  $B/cl151_scoring/out/actions.csv $B/formal_s20261008/cl167/scoring/out/actions.csv $B/formal_s20261006/cl182/scoring/out/actions.csv
date -Iseconds
echo "=== end"
