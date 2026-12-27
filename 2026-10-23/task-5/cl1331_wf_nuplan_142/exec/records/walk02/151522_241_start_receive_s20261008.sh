nvidia-smi -L >/dev/null
if mkdir /home/thsxw/wf_nuplan_7b_walk_02/service/ex/start_receive_s20261008_8e373703 2>/dev/null; then tmux new-session -d -s walk02_receive_s20261008 "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/svc.py s20261008 2>&1 | tee /home/thsxw/wf_nuplan_7b_walk_02/service/ex/receive_s20261008.1225_151522.log"; fi
sleep 1
tmux ls
echo STARTED
