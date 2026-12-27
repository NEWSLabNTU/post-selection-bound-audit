nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py source project da2ddbc9a949a0d1f15eb7a75ddb458da99d4e92a4baeae5c0efad2703fa6907 1797945232783145300 2>&1 | tail -n 12
