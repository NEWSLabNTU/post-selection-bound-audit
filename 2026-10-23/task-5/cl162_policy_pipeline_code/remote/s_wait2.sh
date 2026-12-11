N=/home/thsxw/cl131/policy_pipeline_v1_0
for i in $(seq 1 1400); do ps -p $(cat $N/stage2.pid) > /dev/null || break; sleep 10; done
date -Iseconds
cat $N/stage2.rc
for f in T6 T4 T5_noise T5_planted heavy clip; do echo "== cmp_$f"; cat $N/logs/cmp_$f.json; done
for r in planted_r noise_r planted_r_shuf2 noise_r_repeat planted_r_clip5 heavy_r; do echo "== $r"; grep -E "Elapsed|Maximum resident" $N/logs/$r.time; tail -2 $N/logs/$r.stderr; done
tail -3 $N/logs/T8.stderr
echo === end
