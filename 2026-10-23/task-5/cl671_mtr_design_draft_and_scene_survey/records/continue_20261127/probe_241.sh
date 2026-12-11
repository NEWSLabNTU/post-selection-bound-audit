nvidia-smi
set -eu
date -Iseconds
python3 -I -B - dev /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1 <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
echo 'PART /mnt/evo'
df -B1 --output=source,size,used,avail,pcent,target /mnt/evo
echo 'PART /home'
df -B1 --output=source,size,used,avail,pcent,target /home
echo SURVEY_END
