nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only: tmux version and servers of this account, the names (not values) of the variables seed 08's training inherited, seed 08's progress, my rehearsal folder.
date -Is
tmux -V; tmux ls 2>&1 | head; which nvidia-smi tmux
J=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001
T=$(grep -o '"pid": *[0-9]*' $J/training.json | grep -o '[0-9]*')
echo "training pid $T"; tr '\0' '\n' < /proc/$T/environ | cut -d= -f1 | sort | tr '\n' ' '; echo
echo "this shell:"; env | cut -d= -f1 | sort | tr '\n' ' '; echo
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-160
ls /tmp3/thsxw_cl1103_rehearsal_20261213 /tmp3/thsxw_cl1103_rehearsal_20261213/*/ | head -40
echo "== watchers"; pgrep -af "auto_resume_142.py|chain_mtr.py|resume_after_stop" ; tail -n 1 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_07/chain.log | cut -c1-400; tail -n 1 /tmp3/thsxw_mtr_formal/mtr0708_resume/state_08/watch.log | cut -c1-300
date -Is
echo READ_DONE
