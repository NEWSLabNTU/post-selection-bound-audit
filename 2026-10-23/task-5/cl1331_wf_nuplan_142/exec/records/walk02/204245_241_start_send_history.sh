nvidia-smi -L >/dev/null
tmux new-session -d -s walk02_send_history "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/svc.py project 2>&1 | tee /home/thsxw/wf_nuplan_7b_walk_02/service/ex/send_history.1222_204245.log"
sleep 1
tmux ls
