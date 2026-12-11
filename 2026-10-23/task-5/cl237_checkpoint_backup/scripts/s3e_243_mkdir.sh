nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
D=/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17
mkdir $D/s20261007/checkpoints_all $D/s20261008/checkpoints_all && echo MKDIR_OK
