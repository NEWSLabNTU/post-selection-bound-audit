nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
printf 'Conda executable\n'
command -v conda || true
command -v python3 || true
for d in /mnt/evo/thsxw/unitraj_av2_v1/env /home/thsxw/miniforge3 /home/thsxw/miniconda3 /home/thsxw/anaconda3; do
  if [ -d "$d" ]; then ls -ld "$d"; if [ -d "$d/bin" ]; then ls "$d/bin/python"* "$d/bin/conda" 2>/dev/null || true; else ls -1 "$d"; fi; fi
done
printf 'Existing conversion Python version (read only)\n'
for p in /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python; do
  if [ -x "$p" ]; then "$p" -B --version; fi
done
printf 'Bound UniTraj source identity\n'
u=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
sha256sum "$u/unitraj/datasets/base_dataset.py" "$u/unitraj/datasets/autobot_dataset.py"
sed -n '1,40p' "$u/unitraj/datasets/base_dataset.py"
printf 'Disk\n'
df -B1 /mnt/evo
CL196
