nvidia-smi
date -u +%Y-%m-%dT%H:%M:%SZ
date +%Z%z
echo "== WF WOMD 06 runs (names only) and end records"
ls -1 /tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/ 2>&1 | head -20
ls -1 /tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/*/run_end_record.json 2>&1 | head -5
echo "== 08 readcheck config present?"
test -e /tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-readcheck.json && echo READCHECK_CONFIG_PRESENT || echo READCHECK_CONFIG_ABSENT
ls -ld /tmp3/thsxw_wf/womd_v1/configs /tmp3/thsxw_wf/womd_v1/launch 2>&1
echo "== GPU1 compute apps (by uuid)"
nvidia-smi -i GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe --query-compute-apps=pid,used_memory --format=csv,noheader 2>&1
echo "== throughput root"
ls -la /tmp3/thsxw_mtr_formal/throughput06_20261206/ 2>&1
test -e /tmp3/thsxw_mtr_formal/throughput06_20261206/launch_a1 && echo LAUNCH_A1_PRESENT || echo LAUNCH_A1_ABSENT
test -e /tmp3/thsxw_mtr_formal/throughput06_20261206/run_a1 && echo RUN_A1_PRESENT || echo RUN_A1_ABSENT
echo "== admission resources now"
df -B1 /tmp3
free -b
echo "== MTR 06 terminal and lineage (tmp3 part of ADM06 only)"
cat /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002/terminal.json 2>&1 | head -c 600; echo
ls -1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/*/run_end_record.json 2>&1
grep -c '"checkpoint_complete"' /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl 2>&1
echo "== python and setsid"
/usr/bin/python3 -V
command -v setsid flock nohup
echo PRE_STATUS_DONE
