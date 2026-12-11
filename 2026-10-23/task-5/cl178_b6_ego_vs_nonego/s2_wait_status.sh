W=/home/thsxw/cl131/cl178_b6; n=0
while { ps -p $(cat $W/s2/run.pid) > /dev/null || ps -p $(cat $W/s3/run.pid) > /dev/null; } && [ $n -lt 230 ]; do sleep 15; n=$((n+1)); done
date -Iseconds
for s in 2 3; do
  echo "===== seed $s"; cat $W/s$s/apps_at_start.txt; echo "(apps_at_start end)"; cat $W/s$s/stage.rc
  cat $W/s$s/PREFLIGHT.json | grep -v '"cudnn\|"torch\|config_fingerprint'
  for r in 1 2; do grep -E "Elapsed|Maximum resident|Exit status" $W/s$s/run$r.time; tail -2 $W/s$s/run$r.stderr; done
  sha256sum $W/s$s/run1/* $W/s$s/run2/*; wc -l < $W/s$s/run1/records.csv
done
echo === end
