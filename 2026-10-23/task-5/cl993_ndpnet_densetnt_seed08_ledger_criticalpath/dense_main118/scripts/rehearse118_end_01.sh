nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# reads the rehearsal; once the dry run is over and both lanes wait, puts its YIELD file and waits for the end
date -Is; K=/home/thsxw/cl1148_ctrain/tmp_diag/main118_rehearsal_01; for i in $(seq 80); do grep -q "DRY_OK\|JOB_END" $K/job.log && break; sleep 10; done; sleep 3; tmux ls; nvidia-smi --query-compute-apps=pid --format=csv,noheader
date -Is > $K/YIELD; for i in $(seq 15); do grep -q JOB_END $K/job.log && break; sleep 10; done; cut -c1-1300 $K/job.log; ls -la $K $K/done $K/runs $K/checks; tail -5 $K/runs/*.log | cut -c1-600; tmux ls 2>&1; date -Is
