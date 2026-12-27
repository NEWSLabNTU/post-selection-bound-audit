nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
cat $P/log/checks_gpu0s/chain.log
for J in gpu0_formal_off_w1_s06 gpu0_cert_off_s06; do
  if [ -d $P/ctl/$J ]; then
    echo "owner: 118 GPU0 not authorised" > $P/ctl/$J/STOP; echo "STOP written for $J"
  else
    mkdir -p $P/ctl/$J; echo "no run allowed: 118 GPU0 not authorised by the owner" > $P/ctl/$J/JOB_SHA256; echo "blocked $J"
  fi
done
for i in $(seq 1 40); do
  nvidia-smi -i GPU-24d17003-cd42-7adc-fa80-2da689e6f151 --query-compute-apps=pid,used_memory --format=csv,noheader > /tmp/mtr_gpu0_apps.txt
  test -f $P/log/checks_gpu0s/CHAIN_DONE && break
  sleep 3
done
date -Is
cat $P/log/checks_gpu0s/chain.log
test -f $P/log/checks_gpu0s/CHAIN_DONE && echo CHAIN_ENDED
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
ps -u "$(id -un)" -o pid,etime,args | grep "checks_gpu0s\|jobs/checks_gpu0s" | grep -v grep | cut -c1-200
echo STOP_READ_DONE
