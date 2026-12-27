nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py source project 480ef1e31d2865e4f6d978630c3572708b8e4136218f4460bb9e4adb76c3a25d 1797950229064804500 2>&1 | tail -n 12
