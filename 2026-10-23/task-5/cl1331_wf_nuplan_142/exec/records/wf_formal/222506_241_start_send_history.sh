nvidia-smi -L >/dev/null
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/start_send_history_d99e8160 2>/dev/null; then tmux new-session -d -s wf_formal_send_history "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/svc.py project 2>&1 | tee /home/thsxw/wf_nuplan_7b_241_a01/service/ex/send_history.1222_222506.log"; fi
sleep 1
tmux ls
echo STARTED
