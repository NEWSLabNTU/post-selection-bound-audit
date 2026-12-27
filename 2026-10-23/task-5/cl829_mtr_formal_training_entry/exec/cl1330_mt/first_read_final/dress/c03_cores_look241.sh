nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null; echo "this shell: $(taskset -cp $$)"
date '+%F %T'
for k in 1 2 3 4; do sleep 4; echo "core and state: $(for p in 344395 344446 344611 338878 990289 343578 4141477 3774967 4141474 4141475 4141478 990287 990290; do ps -o pid=,psr=,stat= -p $p | awk '{printf "%s:%s:%s ", $1,$2,$3}'; done)"; done
for p in 344395 344446 344611 338878 990289 343578 4141477 3774967 4141474 4141475 4141478 990287 990290; do taskset -acp $p; done
