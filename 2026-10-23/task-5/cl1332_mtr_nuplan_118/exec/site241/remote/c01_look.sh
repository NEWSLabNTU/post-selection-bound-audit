nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
tail -n 2 /home/thsxw/cl829_mtr_scoring/site_20261225/copy.log
df -h --output=avail /home/thsxw | tail -1
S=$(ls -d /home/thsxw/cl829_mtr_dev_input_20261212/all_01); ls $S | head; ls $S/windows | wc -l
ls /home/thsxw/cl829_mtr_policy /home/thsxw/cl829_mtr_apply /home/thsxw/cl829_mtr_label_join 2>&1 | tr '\n' ' '
echo; ls /home/thsxw | grep -i "mtr" | tr '\n' ' '
echo; find /mnt/evo/thsxw/unitraj_av2_v1 -maxdepth 6 -type d -path "*models/mtr" 2>/dev/null | head
D=$(ls $S/windows | head -1); ls -l $S/windows/$D | awk '{print $5,$9}'
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -B - "$S/windows/$D" <<'PY'
import sys, json, numpy as np, glob, os
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if f.endswith('.npz'):
        z = np.load(os.path.join(d, f))
        print(f, {k: (z[k].shape, str(z[k].dtype)) for k in z.files})
PY
echo LOOK_END
