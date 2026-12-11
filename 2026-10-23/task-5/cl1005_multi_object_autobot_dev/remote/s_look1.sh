V=/home/thsxw/cl131/cl1005_multiobj/v1
cd $V
echo "== CHECK_FAILED"; cat dry_out/CHECK_FAILED.json; echo
echo "== check1 per system"; grep -E '^\[cl1005 check1\] 2026100[678] \{' check1.stderr | cut -c1-400
grep -E "Elapsed|Maximum resident" check1.time dry.time
ls -la check1_out dry_out; sha256sum check1_out/CHECK1.json
