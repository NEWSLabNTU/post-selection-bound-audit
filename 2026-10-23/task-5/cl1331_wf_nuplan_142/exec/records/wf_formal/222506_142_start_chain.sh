nvidia-smi -L >/dev/null
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/start_chain_c39ad32b 2>/dev/null; then tmux new-session -d -s wf_formal_chain "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/phase142.py chain 2>&1 | tee /tmp3/thsxw_wf/wf1206/service/ex/chain.1222_222506.log"; fi
sleep 1
tmux ls
echo STARTED
