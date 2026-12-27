nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read-only: state of my CL1076 CPU check job on 118
J=/home/thsxw/dense_s0pre118_20261213
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
tmux ls
tmux list-panes -a -F '#{session_name} #{pane_pid}'
ps -u thsxw -o pid,ppid,pgid,sid,stat,etimes,lstart,args | grep -v 'ps -u' | cut -c1-330
cat "$J/checks.log"; echo "== steps"; cat "$J/checks/steps.txt"
echo "== files"; find "$J/checks" -printf '%y %s %TY-%Tm-%TdT%TH:%TM:%TS %p\n'
ls -d /home/thsxw/dense_n1zero118_20261213
