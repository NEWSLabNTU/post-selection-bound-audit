W=/home/thsxw/cl131/cl1005_multiobj/womd; P=$W/preflight_v4_a
for i in $(seq 1 50); do grep -q "preflight rc=" $P/run.log && break; sleep 10; done
tail -n +20 $P/run.log | cut -c1-600
sha256sum $P/out/PREFLIGHT.json $P/run.log $P/preflight_real.py $P/run.sh
echo "== PREFLIGHT"; cat $P/out/PREFLIGHT.json
echo "== CPU rate"; grep -a 'next_command\|main_written\|stage' $W/rehearsal_v4/gpu_child_dead_cpu_fallback/stdout.txt | cut -c1-200; tail -1 $W/rehearsal_v4/gpu_child_dead_cpu_fallback/stdout.txt | cut -c1-500
echo "== registered read, file times only"; R=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root; ls -la --time-style=+%m-%dT%H:%M:%S $R/run $R/seed/20261006 | cut -c20-
echo "== full root"; find $W/rehearsal_v4/full/root -type f -printf '%m %s %p\n'
echo "== mine running"; ps -u thsxw -o pid,lstart,args | grep cl1005_multiobj | grep -v grep | cut -c1-160
