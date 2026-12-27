nvidia-smi -i 0 --query-gpu=index,memory.free,memory.used --format=csv,noheader,nounits
set -eu
date -Is
cd /home/thsxw/ndpnet_noise_CL1017_33_a01
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
tmux list-panes -t '=ndp_noise_cl1070_243' -F '#{session_name} #{pane_pid} #{pane_dead} #{pane_current_command}' 2>/dev/null || :
ps -u thsxw -o pid=,lstart=,args= | grep '[p]ython.*WAIT_NDP_NOISE_CL1068_CANDIDATE.py --config' || :
if test -f runtime/STARTED; then echo STARTED; cat runtime/STARTED; else echo STARTED_ABSENT; fi
echo "CONSOLE=/home/thsxw/ndpnet_noise_CL1017_33_a01/wait_cl1070_start_on_free_memory.log"
if test -f wait_cl1070_start_on_free_memory.log; then
 wc -l wait_cl1070_start_on_free_memory.log
 grep -E 'NDP_NOISE_ARMED|NDP_NOISE_ADMIT|NDP_NOISE_SEGMENT_PASS|NDP08_ONE_HOUR|NDP_NOISE_ONE_HOUR|NDP_NOISE_STOP' wait_cl1070_start_on_free_memory.log | head -40 || :
 tail -20 wait_cl1070_start_on_free_memory.log
 if grep -q NDP_NOISE_STOP wait_cl1070_start_on_free_memory.log; then
   for f in $(ls -t runtime/seed*.log 2>/dev/null | head -4); do echo "SEGMENT_TAIL=$f"; tail -12 "$f"; done
 fi
else echo NO_CONSOLE; fi
