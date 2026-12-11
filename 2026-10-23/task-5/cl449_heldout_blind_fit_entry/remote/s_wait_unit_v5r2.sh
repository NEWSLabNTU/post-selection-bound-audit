O=/home/thsxw/cl131/cl449_blindfit/evidence_v5r2
for i in $(seq 1 60); do test -e $O/unittest.rc && break; sleep 10; done
echo "unittest rc=$(cat $O/unittest.rc 2>/dev/null)"; grep -E "^(test_|FAIL|ERROR|OK|Ran)|Error" $O/unittest.log | tail -30
