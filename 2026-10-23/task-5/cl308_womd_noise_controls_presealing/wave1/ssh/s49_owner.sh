nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
# CL308 w1r6: read-only owner of PID 4079844 (small allocation on both cards), and the positive chain state.
date -Ins
ps -o pid,user,etimes,args -p 4079844 --no-headers | cut -c1-200 || echo "4079844 not present"
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
tail -n 3 $S/stages.log; ls $S | grep -E "STOP|YIELD"; tail -n 2 $T/work/logs/pos_20261006_N1_0.log | cut -c1-250
cat $S/pos_20261006_N1_0.start; date +%s.%N
echo === end
