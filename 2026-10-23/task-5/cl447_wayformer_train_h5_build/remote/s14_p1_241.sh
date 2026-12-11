# CL447 supplement 14: read-only survey of the bindings on 241 before anything is written
nvidia-smi
date -Iseconds
echo "=== host"; uptime; free -b; df -B1 /mnt/evo /home | cat; cat /proc/pressure/io
echo "=== sources"
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
for f in datasets/autobot_dataset.py datasets/base_dataset.py datasets/common_utils.py datasets/types.py datasets/wayformer_dataset.py configs/method/wayformer.yaml utils/visualization.py; do sha256sum $U/unitraj/$f 2>&1; done
echo "=== same files in the probe mirror"
V=/mnt/evo/thsxw/cl447_s13/mnt_disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
for f in datasets/autobot_dataset.py datasets/base_dataset.py datasets/common_utils.py datasets/types.py datasets/wayformer_dataset.py configs/method/wayformer.yaml utils/visualization.py; do sha256sum $V/unitraj/$f 2>&1; done
echo "=== CL133"
sha256sum /home/thsxw/cl133/code/* /home/thsxw/cl133/E/*.py /home/thsxw/cl133/inputs/* /home/thsxw/cl133/plan_cl133_b1.json 2>&1
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
stat -c '%s %U %n' $D/h5_b1/0.h5 $D/h5_b1/provenance.jsonl $D/h5_b1/file_list.pkl $D/h5_b1/build_receipt.json $D/data/h5/dev-v1-autobot-full/provenance.jsonl $D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz
echo "=== planned paths"
ls -ld /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer /mnt/evo/thsxw/cl447_s14_rehearsal 2>&1
echo "=== our running jobs"
ps -u "$(id -u)" -o pid,etime,pcpu,rss,args --sort=-pcpu | head -14 | cut -c1-170
