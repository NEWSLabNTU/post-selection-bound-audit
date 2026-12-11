nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
for p in $R/t32 $R/harness_32 $R/t32.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
echo "master.sh $(sha256sum $R/tests_32/master.sh | cut -c1-64)"
nohup setsid bash $R/tests_32/master.sh > $R/t32.log 2>&1 < /dev/null &
sleep 8
echo "== log after 8 s"
cat $R/t32.log
echo "== master process"
ps -u "$(id -un)" -o pid,stat,etimes,ni,args | grep -F "tests_32" | grep -v grep
