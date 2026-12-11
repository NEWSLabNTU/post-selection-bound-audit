O=/home/thsxw/cl131/cl449_blindfit/evidence_v5r2
for i in $(seq 1 80); do test -e $O/strace.rc && break; sleep 10; done
echo "static rc=$(cat $O/static.rc) strace rc=$(cat $O/strace.rc 2>/dev/null)"
tail -4 $O/static.log; grep -E "UNDECLARED|violations|pass|rc" $O/strace.log | tail -30
