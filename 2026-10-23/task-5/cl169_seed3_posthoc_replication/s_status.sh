N=/home/thsxw/cl131/cl169_posthoc_s3
date -Iseconds
cat $N/stage.rc
for f in $N/tests155.log $N/tests158.log $N/tests169.log; do tail -n 3 $f; done
for f in $N/store/store_s2.stderr $N/store/store_s3.stderr $N/t1/cl155.stderr $N/t1/cl158.stderr $N/t2/cl155.stderr $N/t2/cl158.stderr $N/s3/cl155_A.stderr $N/s3/cl155_B.stderr $N/s3/cl158_A.stderr $N/s3/cl158_B.stderr; do
  [ -e $f ] && { echo "== $f"; tail -n 2 $f | cut -c1-300; }
done
ps -o pid,etime,stat,args -u thsxw | grep cl169 | grep -v grep | cut -c1-160
uptime
echo === end
