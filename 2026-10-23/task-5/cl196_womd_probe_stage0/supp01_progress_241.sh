nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 bash --noprofile --norc -s <<'CL196'
for f in /home/thsxw/cl131/cl196_womd_stage0/supp01_plan2_conda.log /home/thsxw/cl131/cl196_womd_stage0/supp01_plan2_tensorflow.log /home/thsxw/cl131/cl196_womd_stage0/supp01_plan2_scenarionet.log /home/thsxw/cl131/cl196_womd_stage0/supp01_plan2_acceptance.log; do
  if test -f "$f"; then printf '%s\n' "$f"; tail -n 12 "$f"; fi
done
python3 -B - <<'PY'
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_probe/tmp')
items=sorted([(x.stat().st_size,str(x)) for x in p.rglob('*') if x.is_file()],reverse=True)
print('TASK_DOWNLOAD_LARGEST_BYTES',items[:3])
PY
CL196
