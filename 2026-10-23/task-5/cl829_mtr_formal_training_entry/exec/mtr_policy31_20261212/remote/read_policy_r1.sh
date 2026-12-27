nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
r=/home/thsxw/cl829_mtr_policy
for f in $r/mtr_nuplan_policy31_rehearsal_*/run.log; do echo "== $f"; grep -c . $f; grep "MTR_\|_RC \|POLICY31_END\|WF31_F\|WF31_EXIT\|WF31_SHARED\|WF31_REPORT_BINS\|WF31_ACTUAL\|COMPLETE\|Error\|Traceback" $f | cut -c1-260 | tail -70; echo "-- tail"; tail -n 6 $f | cut -c1-400; done
