nvidia-smi --query-gpu=index,uuid,memory.used --format=csv
date +%Y-%m-%dT%H:%M:%S%:z
echo "== processes whose command line names the waiter (expect none)"
pgrep -af waiter_tp_cl1008 || echo NO_WAITER_PROCESS
echo "== waiter dir"
ls -la /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008
test -e /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/state && echo STATE_PRESENT || echo STATE_ABSENT
ls -1 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/rehearsal_01
echo POST_STATUS_DONE
