nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
export LC_ALL=C
date -Is
hostname
uname -m
echo "== python executables of my running processes"
for p in $(pgrep -u thsxw python); do readlink /proc/$p/exe; done 2>/dev/null | sort | uniq -c
echo "== running python command lines (first 200 chars)"
pgrep -u thsxw -a python | cut -c1-200 | head -12
echo "== MTR source trees present (names only)"
for d in /mnt/p5plus/thsxw/mtr_womd06_certificate_133_replay_20261210/src /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210/src /var/tmp/thsxw_mtr_womd07_139_20261210/shared/src /home/thsxw/cl870_mtr_5090_short/src /home/thsxw/mtr_formal_241/evo_nas_s08_a0002/src; do test -d "$d" && echo "SRC $d"; done
echo "== MTR model source digests per tree"
for d in /mnt/p5plus/thsxw/mtr_womd06_certificate_133_replay_20261210/src /var/tmp/thsxw_mtr_womd07_139_20261210/shared/src /home/thsxw/cl870_mtr_5090_short/src; do
  test -d "$d/unitraj/models/mtr" || continue
  echo "TREE $d"
  find "$d/unitraj/models/mtr" -maxdepth 1 -name '*.py' | sort | xargs -r sha256sum | sed "s#$d/##"
done
echo "== torch stack per python executable (CUDA hidden, import only)"
for py in $(for p in $(pgrep -u thsxw python); do readlink /proc/$p/exe; done 2>/dev/null | sort -u) /home/thsxw/cl464/venv310/bin/python; do
  test -x "$py" || continue
  echo "PY $py"
  CUDA_VISIBLE_DEVICES= timeout 120 "$py" -B - <<'PY' 2>&1 | head -12
import sys, importlib.util
print('python', sys.version.split()[0])
try:
    import torch
    print('torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
except Exception as e:
    print('torch import error', repr(e)[:160])
for m in ('h5py', 'pytorch_lightning', 'metadrive', 'scenarionet', 'nuplan'):
    s = importlib.util.find_spec(m)
    print('spec', m, s.origin if s else None)
PY
done
echo "== nuPlan dev scene store and raw nuPlan roots (names and sizes only, 120 s limit each)"
for d in /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1 /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1 /home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1; do
  test -d "$d" || continue
  echo "DEVSTORE $d"
  timeout 120 du -sb "$d" 2>&1
  ls "$d/scenarios" 2>/dev/null | wc -l
done
echo "== disk free"
df -B1 /home /var/tmp /mnt/p5plus /mnt/wd /mnt/evo 2>/dev/null
echo "== NAS checkpoint for seed 06 (metadata only)"
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040-bbb2dada56e554676.ckpt.replica 2>&1
echo PROBE_X86_DONE
