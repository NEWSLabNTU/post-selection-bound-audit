nvidia-smi --query-gpu=index,uuid,name,memory.used,memory.total --format=csv,noheader
# read only, all paths inside the task roots of CL829 on 118: is there any copy of the nuPlan training inputs, which entry and operators exist, how much room is left
L=/home/thsxw/labdrive_home/mtr_formal
M=/home/thsxw/mtr_formal_118
date -Is
uname -m
df -B1G --output=avail,target / /home/thsxw/labdrive_home
echo "== lab drive, mtr_formal"
ls -l $L
echo "== lab drive, mtr_formal/nuplan"
ls -l $L/nuplan
echo "== 118 local, mtr_formal_118"
ls -l $M $M/* | head -n 60
echo "== operators built on 118"
ls -l /home/thsxw/cl820/cl823/src/unitraj/models/mtr/ops/attention/*.so /home/thsxw/cl820/cl823/src/unitraj/models/mtr/ops/knn/*.so 2>&1 | cut -c1-260
echo "== memory of the host"
free -g | head -n 2
nproc
date -Is
echo READ_118_DONE
