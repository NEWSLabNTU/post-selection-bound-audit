nvidia-smi
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu --format=csv
date -Iseconds
df -B1 /home /mnt/evo
WD2=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007
ls -la $WD2 < /dev/null
find $WD2 -maxdepth 3 -name checkpoints -type d < /dev/null
for d in $(find $WD2 -maxdepth 3 -name checkpoints -type d < /dev/null); do ls -la $d < /dev/null; done
find $WD2 -maxdepth 3 -name RUN_LINEAGE.jsonl < /dev/null | while read f; do echo "== $f"; wc -l < "$f"; grep checkpoint_complete "$f" | tail -n 3; done
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -B -c "import torch,h5py,omegaconf,numpy;print(torch.__version__,torch.version.cuda,h5py.__version__,numpy.__version__,omegaconf.__version__)" < /dev/null
ls -d /home/thsxw/cl131 2>&1
echo === end
