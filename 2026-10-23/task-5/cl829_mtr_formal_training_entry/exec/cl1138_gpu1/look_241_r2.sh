# read-only, 241: folders of seed 06 after the stop, the two check receipts, card samples, logs of the stop, who is on GPU1
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1; ls $R; ls $R/run_s06 $R/run_s06/logs $R/run_s06/state $R/out $R/out/*; ls -R $R/run_s06/claims 2>/dev/null | head; cat $R/run_s06/claims/* 2>/dev/null
tail -n 5 $R/run_s06/logs/06_cert32_01.log | cut -c1-400
sha256sum $R/out/s06_order/zero32_241_01/ZERO32_RESULT.json $R/out/s06_order/HOST_CHECK_formal_241.json $R/run_s06/gpu_samples.jsonl $R/out/s06_order/ledger/ORDER_VERIFIED.json $R/out/s06_order/ledger/READBACK.json $R/run_s06/queue.log
wc -l $R/run_s06/gpu_samples.jsonl; tail -n 1 $R/run_s06/gpu_samples.jsonl | cut -c1-600
tmux ls | cut -c1-100; df -B1 --output=avail,target /home | tail -n 1
G=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581; nvidia-smi -i $G --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i $G --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "CARD $p $m $(stat -c %U /proc/$p) $(ps -o lstart=,comm= -p $p | cut -c1-60)"; done
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo LOOK_END
