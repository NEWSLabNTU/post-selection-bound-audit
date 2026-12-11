nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
# CL308 w1r5: a CL417 process is on GPU 1 (G6); RESUME5 item 3 forbids taking a CL417 retraining card.  Block new stages
# with a STOP record, then show what is running (read-only).
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
echo "$(date -Ins) CL417 process on GPU 1 (GPU-3eb3c46a...); positives of 20261006 must not start there (RESUME5 item 3); hold new stages" > $S/STOP_cl417card
date -Ins; tail -n 6 $S/stages.log
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do echo "$p $(ps -o user=,etimes= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-220)"; done
ps -o pid,ni,stat,etimes,args -u thsxw --no-headers | grep -E "cl308_gpu|cl417" | grep -v -E "bwrap|grep" | cut -c1-200
ls $S | grep -E "STOP|pos_|YIELD"
echo === end
