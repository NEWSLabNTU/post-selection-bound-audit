N=/home/thsxw/cl131/cl449_blindfit
ls -la $N/tests_out/
for v in v1 v2 v3; do test -e $N/tests_out/$v.log && { echo "== $v rc=$(cat $N/tests_out/$v.rc 2>/dev/null) $(cat $N/tests_out/$v.started 2>/dev/null) -> $(cat $N/tests_out/$v.done 2>/dev/null)"; grep -E "^(test_|FAIL|ERROR|OK|Ran)|Error|error" $N/tests_out/$v.log | tail -40; }; done
