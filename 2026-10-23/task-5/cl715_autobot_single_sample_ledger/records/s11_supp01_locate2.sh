# CL715 supplement 01, read-only step, part 2: seeds 1 and 3 score tables (scoring/out, desc/out), the scoring run scripts of all
# three seeds (which ledger dir they read), CSV header lines only, SUMMARY.json and small records. No data rows, no content search.
date -Iseconds
B=/home/thsxw/cl131
for d in $B/formal_s20261008/cl167/scoring/out $B/formal_s20261006/cl182/scoring/out $B/formal_s20261008/cl167/desc/out \
         $B/formal_s20261006/cl182/desc/out; do
  echo "==== ls $d"; ls -la $d 2>&1 | head -40
done
for f in $B/cl151_scoring/run.sh $B/formal_s20261008/cl167/scoring/run.sh $B/formal_s20261006/cl182/scoring/run.sh 2>/dev/null; do
  echo "==== $f"; sha256sum $f 2>&1; cat $f 2>&1; echo
done
echo "==== cl182 scoring run lines inside cl182/run.sh"
grep -n "scoring\|--ledger" $B/formal_s20261006/cl182/run.sh 2>&1 | cut -c1-400 | head -20
for d in $B/formal_s20261008/cl167/scoring/out $B/formal_s20261006/cl182/scoring/out; do
  for f in $d/actions.csv $d/windows.csv; do
    test -f $f && { sha256sum $f; head -1 $f | cut -c1-600; echo "rows $(wc -l < $f)"; }
  done
  test -f $d/SUMMARY.json && { sha256sum $d/SUMMARY.json; cat $d/SUMMARY.json; echo; }
done
echo "==== desc out: names, digests, header lines of T1_B1.csv"
for d in $B/formal_s20261008/cl167/desc/out $B/formal_s20261006/cl182/desc/out; do
  for f in $d/T1_B1.csv; do test -f $f && { sha256sum $f; head -1 $f; }; done
done
echo "==== ledger HEADER.json mtimes and scoring outputs mtimes"
stat -c '%y %n' $B/formal_s2026100[678]/ledger/HEADER.json $B/cl151_scoring/out/actions.csv $B/formal_s20261008/cl167/scoring/out/actions.csv \
  $B/formal_s20261006/cl182/scoring/out/actions.csv 2>&1
date -Iseconds
echo "=== end"
