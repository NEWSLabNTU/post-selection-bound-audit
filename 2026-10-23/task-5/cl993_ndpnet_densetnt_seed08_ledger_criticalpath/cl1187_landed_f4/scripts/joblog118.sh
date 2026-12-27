nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: the whole log of the first all-window check job, its MISMATCH file, and the K and D results of the ten finished shards
date -Is; J=/home/thsxw/dense_checks118_20261214; cut -c1-420 $J/job.log; cat $J/MISMATCH; ls $J/done; for t in $(ls $J/done); do o=$(cut -d' ' -f2 $J/done/$t); tail -4 $o/kd.log | cut -c1-500; done
