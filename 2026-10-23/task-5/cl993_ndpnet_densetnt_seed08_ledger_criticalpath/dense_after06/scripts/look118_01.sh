nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: the places compare_main_133.py will read for seed 06; names and sizes, nothing of the .bin itself
M=/home/thsxw/dense_main118_20261214; Z=/home/thsxw/dense_n1zero118_20261213; R=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
date -Is; ls $M; ls $M/done | head -12; head -c 300 $M/done/$(ls $M/done | grep _s | head -1); echo; ls $M/shards 2>/dev/null | head -3; ls $Z/shards | head -14; ls $Z/entry | head; ls -la $R | cut -c1-160; for s in 06; do ls -la $(cut -d' ' -f2 $M/done/202610${s}_s00)/ | cut -c1-120; done
grep -n "shards/" $M/code/main_job.sh | head -5 | cut -c1-240; tail -2 $M/job.log | cut -c1-200; free -g | sed -n 2p; date -Is
