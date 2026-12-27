nvidia-smi -L >/dev/null
if mkdir /home/thsxw/wf_nuplan_7b_walk_02/service/ex/start_receive_s20261006_87e4a0a0 2>/dev/null; then tmux new-session -d -s walk02_receive_s20261006 "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/svc.py s20261006 2>&1 | tee /home/thsxw/wf_nuplan_7b_walk_02/service/ex/receive_s20261006.1222_213650.log"; fi
sleep 1
tmux ls
echo STARTED
