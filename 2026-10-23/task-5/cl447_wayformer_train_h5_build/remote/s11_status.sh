# CL447 supplement 11 (read-only): bounded wait for the step-2 state, then progress
nvidia-smi -L
R=/tmp3/thsxw_wf/cl447_b142; O=$R/runs/eq0001
P=$R/mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
t=0; while [ $t -lt 240 ] && [ ! -f $O/state ]; do sleep 10; t=$((t+10)); done
date -Iseconds; uptime
echo "state=$(cat $O/state 2>/dev/null)"
ls -la --time-style=+%T $P | cut -c1-160
tail -1 $O/write/supervisor.stdout | cut -c1-200
for f in write/rc write/start write/end compare_start compare_end compare.rc compare.stdout compare.stderr compare_sha_before compare_sha_after; do [ -f $O/$f ] && echo "## $f: $(head -c 1500 $O/$f)"; done
pgrep -af "run_full_wayformer|corrected_target_gate|compare_products_v1" | cut -c1-120
