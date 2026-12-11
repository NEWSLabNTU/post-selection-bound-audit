nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
for p in $R/t33 $R/t33s $R/harness_33 $R/t33.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
test -d $R/tests_s12 || { echo "STOP: not deployed"; exit 3; }
(cd $R/tests_s12 && sha256sum -c --quiet TESTS.sha256) || { echo "STOP: script digests"; exit 4; }
echo "master33.sh $(sha256sum $R/tests_s12/master33.sh | cut -c1-64)"
echo "TESTS.sha256 $(sha256sum $R/tests_s12/TESTS.sha256 | cut -c1-64)"
nohup setsid bash $R/tests_s12/master33.sh > $R/t33.log 2>&1 < /dev/null &
sleep 12
echo "== log after 12 s"
cat $R/t33.log
echo "== processes"
ps -u "$(id -un)" -o pid,stat,etimes,ni,args | grep -E "tests_s12|tests_s11" | grep -v grep | cut -c1-220
