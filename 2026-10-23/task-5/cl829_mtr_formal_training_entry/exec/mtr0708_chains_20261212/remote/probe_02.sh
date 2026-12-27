nvidia-smi -L
date -Is
W=/tmp3/thsxw_wf/womd_v1/train
cat $W/womd-s20261006-v1/runs/*/run_end_record.json; echo
ls -la $W/womd-s20261007-v1 $W/womd-s20261007-v1/runs/*/ | head -40
grep -rh --include=*.jsonl -m1 '"gpu_bus_checked"' $W/womd-s20261007-v1 | head -3
grep -rh --include=*.jsonl -m1 '"gpu_bus_checked"' $W/womd-s20261008-v1 | head -3
F=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
ls -la $F $F/runs/*/ | head -40
cat $F/runs/*/run_end_record.json; echo
ls -la /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006 /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002
cat /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002/admission.json; echo
tail -5 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r3/state/waiter.log | cut -c1-400
tail -3 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r2/state/waiter.log | cut -c1-300
echo PROBE_02_DONE
