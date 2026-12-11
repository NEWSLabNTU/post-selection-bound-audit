N=/home/thsxw/cl131/cl172_additivity/run
date -Iseconds
cat $N/stage.rc
tail -n 3 $N/tests.log
for f in $N/s2_r1.stderr $N/s2_r2.stderr $N/s3_r1.stderr $N/s3_r2.stderr; do [ -e $f ] && { echo "== $f"; tail -n 2 $f | cut -c1-300; }; done
ps -o pid,etime,stat,args -u thsxw | grep cl172_run | grep -v grep | cut -c1-140
uptime
echo === end
