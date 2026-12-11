nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
date -Is
df -B1 /mnt/evo
if [ ! -d /mnt/evo ] || [ ! -w /mnt/evo ]; then
  printf 'STOP: /mnt/evo is missing or not writable by current user\n'
  exit 20
fi
available=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
if [ "$available" -lt 50000000000 ]; then
  printf 'STOP: /mnt/evo available bytes %s < 50000000000\n' "$available"
  exit 21
fi
printf 'PASS: /mnt/evo writable and available bytes %s >= 50000000000\n' "$available"
for p in /mnt/evo/thsxw /mnt/evo/thsxw/womd_probe /home/thsxw/cl131/cl196_womd_stage0; do
  if [ -e "$p" ]; then stat -c '%A %U %G %n' "$p"; else printf 'ABSENT %s\n' "$p"; fi
done
CL196
