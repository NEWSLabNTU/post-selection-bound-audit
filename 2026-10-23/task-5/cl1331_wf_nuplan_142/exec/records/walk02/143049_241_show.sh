nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/cards.py show t:s20261007 2>&1 | tail -n 12
