set -u
nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
date -Is; uptime; nproc; free -g | head -2
df -B1 /home/thsxw /mnt/evo 2>/dev/null
grep -i sshfs /proc/self/mountinfo | cut -c1-300
M=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json
S=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
ls -la $M; sha256sum $M; head -c 1500 $M; echo
ls $S | head; ls $S | wc -l
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$P -c 'import numpy,torch,scipy,sys;print(sys.version.split()[0],numpy.__version__,torch.__version__,scipy.__version__)'
/home/thsxw/cl870_mtr_5090_short/venv/bin/python -c 'import numpy,torch,scipy,sys;print(sys.version.split()[0],numpy.__version__,torch.__version__,scipy.__version__)'
echo PROBE_DONE
