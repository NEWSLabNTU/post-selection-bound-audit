nvidia-smi -L >/dev/null
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/start_send_s20261006_7c97ad0c 2>/dev/null; then tmux new-session -d -s wf_formal_send_s20261006 "umask 077; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/phase142.py send_s20261006 2>&1 | tee /tmp3/thsxw_wf/wf1206/service/ex/send_s20261006.1225_135128.log"; fi
sleep 1
tmux ls
echo STARTED
