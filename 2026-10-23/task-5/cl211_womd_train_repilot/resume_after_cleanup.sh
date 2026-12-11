nvidia-smi
set -eu
python3 - <<'PY'
import pathlib,shutil
l=pathlib.Path('/mnt/evo/thsxw/womd_train/cl211_logs')
assert shutil.disk_usage('/mnt/evo').free>=100000000000
(l/'full_exit.json').rename(l/'full_exit_pause_01.json')
(l/'full_status.json').rename(l/'full_status_pause_01.json')
p=l/'full_code/controller.py';s=p.read_text();assert 'max_workers=8' in s;p.write_text(s.replace('max_workers=8','max_workers=1'))
PY
export PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nohup setsid nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /mnt/evo/thsxw/womd_train/cl211_logs/full_code/controller.py > /mnt/evo/thsxw/womd_train/cl211_logs/full_resume_01.log 2>&1 < /dev/null &
printf 'PID %s\n' "$!"
nohup setsid nice -n 19 bash /mnt/evo/thsxw/womd_train/cl211_logs/full_code/finalize_full.sh > /mnt/evo/thsxw/womd_train/cl211_logs/final_reader_resume_01.log 2>&1 < /dev/null &
printf 'FINALIZER_PID %s\n' "$!"
