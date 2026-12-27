nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: digests for the queue, leftovers of GPU0 outputs, and shapes of one stored shard
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan
sha256sum $P/diag_64b/RUN.log $P/diag_64k7/RUN.log
cat $P/diag_64k7/RUN.log
ls -d $P/ctl/* $P/spool/* $O/eval_4090_checks_20261212/* | grep -i "gpu0\|void"
ls $O; ls $O/ledgers_4090_20261212 2>&1 | head
grep -c processor /proc/cpuinfo; getconf _NPROCESSORS_ONLN
ls $P/top1_r1
