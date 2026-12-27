nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
df -h --output=target,avail,pcent /home/thsxw /mnt/evo 2>&1
nproc; uptime
free -g | head -2
ls -d /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/* 2>&1 | head -20
ls -ld /home/thsxw/cl812* /home/thsxw/cl1001* /home/thsxw/cl788 2>&1 | head
ls /home/thsxw/cl131/cl149_gate /home/thsxw/cl131/formal_s20261007/code 2>&1 | head -40
sha256sum /home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json
echo SURVEY_DONE
