R=/home/thsxw/cl436_womd_reader; S=$R/s07
for i in $(seq 1 420); do
  [ -f $S/run_20261006.rc ] && break
  [ -f $S/run_20261007.rc ] && [ "$(cat $S/run_20261007.rc)" != "0" ] && sleep 120 && break
  sleep 60
done
date -Ins; ls $S | tr '\n' ' '; echo
echo "stale_rc=$(cat $S/stale_rc 2>/dev/null) stale_done=$(cat $S/stale_done 2>/dev/null)"
echo "== stale dev29 07 run (old paths)"; tail -c 700 $R/preaccess07_29.out 2>/dev/null; echo
for s in 20261007 20261006; do
  echo "== $s rc=$(cat $S/run_$s.rc 2>/dev/null) started=$(cat $S/run_$s.started 2>/dev/null) done=$(cat $S/run_$s.done 2>/dev/null)"
  grep -E "Elapsed|Maximum resident" $S/run_$s.time 2>/dev/null; tail -c 800 $S/run_$s.out 2>/dev/null; echo; tail -c 800 $S/run_$s.err 2>/dev/null; echo
  for f in REAL_PREACCESS_EVIDENCE.json S07_PRECHECK.json S07_POSTCHECK.json; do
    p=$S/pre_$s/$f; test -f $p && { echo "== FILE $s/$f $(sha256sum $p | cut -c1-64)"; echo "== B64_BEGIN"; gzip -c $p | base64 -w0; echo; echo "== B64_END"; }
  done
done
test -f $R/preaccess07_29/REAL_PREACCESS_EVIDENCE.json && { p=$R/preaccess07_29/REAL_PREACCESS_EVIDENCE.json; echo "== FILE stale/REAL_PREACCESS_EVIDENCE.json $(sha256sum $p | cut -c1-64)"; echo "== B64_BEGIN"; gzip -c $p | base64 -w0; echo; echo "== B64_END"; }
