set -eu
cd /tmp3/thsxw_wf/womd_v1
date -Is
sha256sum WF-T-CL1307-a01.intent
state=$(tmux -L WFT1307a01 display-message -p -t WF-T-CL1307-a01 '#{pane_pid} dead=#{pane_dead} rc=#{pane_dead_status}')
echo "$state"
if [[ "$state" == *"dead=1"* ]]; then
    tmux -L WFT1307a01 capture-pane -p -S - -t WF-T-CL1307-a01 | grep -E '^(OUTER_START|SUBMIT_PID|RAW_EXIT|OUTER_END|PUBLIC_SHA256|PUBLIC) '
    if [[ "$state" == *" rc=0" ]]; then
        sha256sum WF-T-CL1307-a01.administrative.json
        cat WF-T-CL1307-a01.administrative.json
    fi
else
    nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader | awk -F', ' '$2 == 989278'
fi
