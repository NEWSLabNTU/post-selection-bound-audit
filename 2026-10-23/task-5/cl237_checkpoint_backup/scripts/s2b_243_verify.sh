nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
D=/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17
cd $D && sha256sum -c SHA256SUMS.txt; echo "rc=$?"; find . -type f | sort | xargs stat -c '%s %n'
