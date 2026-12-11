B=/home/thsxw/cl131/policy_pipeline_v1_0/cl162b
for i in $(seq 1 330); do ps -p $(cat $B/run.pid) > /dev/null || break; sleep 10; done
date -Iseconds
cat $B/run.rc
for r in run1_noclip run2_noclip run3_clip5; do echo "== $r"; cat $B/logs/$r.start $B/logs/$r.end; cat $B/logs/$r.gpu_at_start; grep -E "Elapsed|Maximum resident" $B/logs/$r.time; cat $B/logs/$r.stdout; tail -3 $B/logs/$r.stderr; done
cat $B/logs/cmp.json; cat $B/logs/cmp.stderr
echo === end
