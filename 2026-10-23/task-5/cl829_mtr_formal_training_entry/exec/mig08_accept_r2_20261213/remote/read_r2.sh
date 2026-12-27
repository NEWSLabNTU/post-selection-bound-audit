nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv
R=/tmp3/thsxw_mtr_formal
C=$R/mtr08_chain_r2
A=$R/mig08_acceptance_20261213
date -Is
ls -la $C $C/state_08 2>&1
echo "== out"; cut -c1-600 $C/chain_08.out; echo "== err"; cat $C/chain_08.err
echo "== accept.log"; cut -c1-700 $A/state/accept.log 2>&1
echo "== accept stdio"; tail -c 800 $C/state_08/accept.stderr 2>&1
echo "== result"; cat $A/state/ACCEPTANCE_RESULT.json 2>/dev/null | head -c 3000
echo "== done"; cat $C/state_08/CHAIN_DONE.json 2>/dev/null; echo
ls -la $R/control/cl829-mtr-nuplan-s20261008 $R/runs
pgrep -af "chain_mtr.py --seed|accept_mig08.py|auto_resume"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux -V; tmux -L mtr08r2 ls 2>&1; tmux ls 2>&1 | head; ls -la /tmp/tmux-$(id -u) 2>&1
