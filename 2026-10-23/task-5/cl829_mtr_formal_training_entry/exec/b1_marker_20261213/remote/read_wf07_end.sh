nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# read-only: time and size of the Wayformer WOMD 07 end record, and the b1 launch folder
date -Is
ls -la --time-style=full-iso /tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1/runs/061f5922a8744cf28cb9d51c4d61d164/run_end_record.json
head -c 1500 /tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1/runs/061f5922a8744cf28cb9d51c4d61d164/run_end_record.json; echo
ls -la --time-style=full-iso /tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1
tail -n 4 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r3/state/waiter.log | cut -c1-600
date -Is
echo READ_WF07_END_DONE
