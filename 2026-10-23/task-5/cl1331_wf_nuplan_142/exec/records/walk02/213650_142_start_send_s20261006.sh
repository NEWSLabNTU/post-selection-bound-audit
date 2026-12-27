nvidia-smi -L >/dev/null
if mkdir /tmp3/thsxw_wf/wf1206_walk_02/service/ex/start_send_s20261006_8846b1d4 2>/dev/null; then tmux new-session -d -s walk02_send_s20261006 "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/phase142.py send_s20261006 2>&1 | tee /tmp3/thsxw_wf/wf1206_walk_02/service/ex/send_s20261006.1222_213650.log"; fi
sleep 1
tmux ls
echo STARTED
