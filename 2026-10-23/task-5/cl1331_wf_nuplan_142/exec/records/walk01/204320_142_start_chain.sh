nvidia-smi -L >/dev/null
tmux new-session -d -s walk01_chain "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_01/service/phase142.py chain 2>&1 | tee /tmp3/thsxw_wf/wf1206_walk_01/service/ex/chain.1222_204320.log"
sleep 1
tmux ls
