date -Iseconds
N=/home/thsxw/cl131/cl173_converter; V=/home/thsxw/cl131/policy_pipeline_v1_1
cat $N/run.rc; echo --; cat $V/repro.rc 2>/dev/null
grep -E "Elapsed|Maximum resident" $N/logs/convert_*.time
cat $N/logs/convert_20261007_slice.stdout; tail -2 $N/logs/convert_20261007_slice.stderr
ps -eo pid,etime,pcpu,args | grep -E "cl173|cl162.run_pipeline" | grep -v grep | cut -c1-140
for r in planted_r noise_r planted_r_shuf2; do tail -1 $V/logs/$r.stderr 2>/dev/null; done
echo === end
