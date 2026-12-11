nvidia-smi -L >/dev/null
for k in $(seq 1 56); do grep -q 'REHEARSAL_RESULT\|refuse:\|Traceback' /tmp3/thsxw_wf/cl471/rehearsal_20261122T174843/rehearsal.log && break; pgrep -f '[r]ehearse_launch_v1' >/dev/null || break; sleep 10; done
date -Iseconds; cat /tmp3/thsxw_wf/cl471/rehearsal_20261122T174843/rehearsal.log
echo running=$(pgrep -fc '[r]ehearse_launch_v1')
