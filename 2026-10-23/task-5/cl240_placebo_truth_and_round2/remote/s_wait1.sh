N=/home/thsxw/cl131/cl240_placebo/v1
for i in $(seq 1 170); do test -f $N/stage1.done && break; sleep 20; done
date -Iseconds; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
cd $N; ls; for f in tests.rc ac.rc dry.rc stage1.started stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -15 tests.log; echo "== ac.stdout"; head -c 4000 ac.stdout; echo "== ac.stderr"; tail -20 ac.stderr
grep -E "Elapsed|Maximum resident" ac.time dry.time 2>/dev/null
echo "== dry.stderr"; tail -25 dry.stderr
ls -la ac_out dry_out 2>/dev/null
