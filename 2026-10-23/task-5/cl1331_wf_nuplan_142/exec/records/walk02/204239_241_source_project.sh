nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/cards.py source project 8c0169aace2e5b14563740626700c25a0a9172e004e18f974b3cca9c41589367 1797964959699064400 2>&1 | tail -n 12
