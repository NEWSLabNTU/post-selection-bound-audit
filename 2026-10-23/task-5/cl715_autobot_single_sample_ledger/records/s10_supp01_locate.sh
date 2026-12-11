# CL715 supplement 01, read-only step (section 0): where the stored per-action and per-window score tables of the three seeds and the
# policy-stage per-window action tables are, their digests, their column names (header line only, no data rows), and the records that
# bind them to a ledger header. Non-recursive listings of the named dirs only; no content search; prints no gain or loss value.
date -Iseconds
B=/home/thsxw/cl131
for d in $B/cl151_scoring $B/cl151_scoring/out $B/formal_s20261008/cl167 $B/formal_s20261006/cl182 $B/policy_real_cl231/runs/own \
         $B/policy_real_cl231/runs/own/actions; do
  echo "==== ls $d"
  ls -la $d 2>&1 | head -60
done
for d in $B/formal_s20261008/cl167 $B/formal_s20261006/cl182; do
  for sub in $(ls $d 2>/dev/null); do
    test -d $d/$sub && { echo "==== ls $d/$sub"; ls -la $d/$sub 2>&1 | head -30; }
  done
done
echo "==== csv headers and digests"
for f in $B/cl151_scoring/out/actions.csv $B/cl151_scoring/out/windows.csv; do
  test -f $f && { sha256sum $f; head -1 $f | cut -c1-600; echo "rows $(wc -l < $f)"; }
done
echo "==== small json/txt records in the scoring dirs (binding to a ledger header)"
for f in $B/cl151_scoring/out/*.json $B/cl151_scoring/*.json; do
  test -f $f && { s=$(stat -c %s $f); echo "-- $f size $s"; sha256sum $f; [ "$s" -le 4000 ] && cat $f; echo; }
done
echo "==== policy-stage action tables: header lines and digests"
for f in $B/policy_real_cl231/runs/own/actions/*.csv; do
  sha256sum $f; head -1 $f | cut -c1-400; echo "rows $(wc -l < $f)"
done
sha256sum $B/policy_real_cl231/runs/own/report_P7.json $B/policy_real_cl231/runs/own/CONFIG.json 2>&1
date -Iseconds
echo "=== end"
