set -eu
cd /tmp3/thsxw_wf/womd_v1
date -Is
sha256sum WF-T-CL1307-a01.intent
tmux -L WFT1307a01 display-message -p -t WF-T-CL1307-a01 '#{session_name} #{pane_pid} dead=#{pane_dead} status=#{pane_dead_status} signal=#{pane_dead_signal}'
tmux -L WFT1307a01 capture-pane -p -S - -t WF-T-CL1307-a01 | grep -E '^(OUTER_START|SUBMIT_PID|RAW_EXIT|OUTER_END|PUBLIC_SHA256) '
nvidia-smi -i 0 --query-compute-apps=pid,used_gpu_memory --format=csv,noheader
if test -f WF-T-CL1307-a01.administrative.json;then sha256sum WF-T-CL1307-a01.administrative.json;fi
if test -r /proc/989278/stat; then ps -p 989278 -o pid=,ppid=,stat=,etimes=,time=,rss=,comm=; fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader | awk -F', ' '$2 == 989278'
nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader
