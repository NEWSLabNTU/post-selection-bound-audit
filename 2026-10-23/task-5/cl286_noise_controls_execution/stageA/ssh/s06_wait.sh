date -Iseconds
# CL286 stage A s06: wait (own job only) for the gate wrapper to finish, then print the results. No truth.
W=/home/thsxw/cl131/cl286_noise_controls_execution; D=/mnt/evo/thsxw/cl286_noise_controls_execution
n=0; while ! grep -q '^end=' $W/gates/stage.rc && [ $n -lt 100 ]; do sleep 60; n=$((n+1)); done
date -Iseconds; uptime; cat $W/gates/stage.rc
tail -n 4 $W/logs/ptu.log $W/logs/k.log $W/logs/pseudo.log | cut -c1-300
grep -h -E "Elapsed|Maximum resident" $W/logs/*.time
ls -la $W/gates; du -sh $D/k_test; find $D/k_test -name '*.npz' | wc -l; df -B1 /mnt/evo/thsxw | tail -1
echo === end
