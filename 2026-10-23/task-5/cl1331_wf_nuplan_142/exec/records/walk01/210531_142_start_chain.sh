nvidia-smi -L >/dev/null
if mkdir /tmp3/thsxw_wf/wf1206_walk_01/service/ex/start_chain_ad80eb42 2>/dev/null; then tmux new-session -d -s walk01_chain "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_01/service/phase142.py chain 2>&1 | tee /tmp3/thsxw_wf/wf1206_walk_01/service/ex/chain.1222_210531.log"; fi
sleep 1
tmux ls
echo STARTED
