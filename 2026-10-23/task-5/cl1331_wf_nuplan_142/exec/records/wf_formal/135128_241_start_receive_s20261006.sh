nvidia-smi -L >/dev/null
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/start_receive_s20261006_121e6576 2>/dev/null; then tmux new-session -d -s wf_formal_receive_s20261006 "umask 077; CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/svc.py s20261006 2>&1 | tee /home/thsxw/wf_nuplan_7b_241_a01/service/ex/receive_s20261006.1225_135128.log"; fi
sleep 1
tmux ls
echo STARTED
