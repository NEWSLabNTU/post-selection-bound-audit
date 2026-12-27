nvidia-smi -L >/dev/null
if mkdir /home/thsxw/wf_nuplan_7b_walk_02/service/ex/start_receive_s20261007_b376a487 2>/dev/null; then tmux new-session -d -s walk02_receive_s20261007 "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/svc.py s20261007 2>&1 | tee /home/thsxw/wf_nuplan_7b_walk_02/service/ex/receive_s20261007.1225_142905.log"; fi
sleep 1
tmux ls
echo STARTED
