nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
W=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/checkpoints
D=/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17/s20261006/checkpoints_all
ls $W | wc -l
mkdir "$D" && nice -n 19 cp -p $W/* "$D"/ && echo CP_DONE
ls "$D" | wc -l; du -sb "$D"
