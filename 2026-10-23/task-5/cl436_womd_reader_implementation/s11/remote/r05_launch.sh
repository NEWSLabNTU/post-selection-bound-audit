nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
for p in $R/t11 $R/t11.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
echo "master11.sh $(sha256sum $R/tests_s11/master11.sh | cut -c1-64)"
nohup setsid bash $R/tests_s11/master11.sh > $R/t11.log 2>&1 < /dev/null &
sleep 10
echo "== log after 10 s"
cat $R/t11.log
echo "== master process"
ps -u "$(id -un)" -o pid,stat,etimes,ni,args | grep -F "tests_s11" | grep -v grep
