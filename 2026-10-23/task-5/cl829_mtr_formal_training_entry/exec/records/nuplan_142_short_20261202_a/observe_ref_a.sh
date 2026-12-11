cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a || exit 1
date -Is
nvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv
tail -c 1500 stdout.log
tail -c 2000 stderr.log
ls -lh s1_minimal 2>/dev/null || true
