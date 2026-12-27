nvidia-smi -L >/dev/null
if mkdir /tmp3/thsxw_wf/wf1206_walk_03/service/ex/start_chain_0fa9bf4f 2>/dev/null; then tmux new-session -d -s walk03_chain "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_03/service/phase142.py receive_history 2>&1 | tee /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.1225_214948.log"; fi
sleep 1
tmux ls
echo STARTED
