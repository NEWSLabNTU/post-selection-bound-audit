R=/home/thsxw/cl131/policy_real_cl231
date -Iseconds; uptime
cat $R/driver.status; cat $R/run.rc 2>/dev/null; ls $R/driver.done 2>/dev/null
for n in own add loso; do [ -e $R/logs/$n.stderr ] && { echo "-- $n"; tail -2 $R/logs/$n.stderr; }; done
cat $R/logs/same6.txt 2>/dev/null
echo === end
