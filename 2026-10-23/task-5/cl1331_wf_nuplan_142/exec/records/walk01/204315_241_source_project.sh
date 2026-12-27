nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py source project c3d23fb54beca1cf9b4e4cd6c037bbb1b01023858656cf06f2018be0f4b32cfa 1797945195619774600 2>&1 | tail -n 12
