#!/usr/bin/env bash
# SkillFormer server registration probe v1 (SF-OBS-BOUNDARY-20261026-v1).
# Read-only and bounded. Streamed over ssh stdin; it creates no file on the server.
# It does not open any DB, list the extracted DB tree, touch archives,
# confirmation or sealed20, query the GPU, or import any data package.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
DATA=$P/data/extracted/nuplan_v1.1_split_v2
WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
CONFIG_DIR=$P/code/task_D_batch6_recovery_v0_5/inputs/by_sha

section() { printf '\n== %s\n' "$1"; }

section identity
id -un; hostname; date -Iseconds

section load
nproc
awk '/^(MemTotal|MemAvailable):/{print $1, $2}' /proc/meminfo
cat /proc/loadavg

section disk
df -B1 --output=source,fstype,size,avail,target /mnt/disk1
src=$(findmnt -n -o SOURCE -T /mnt/disk1)
dev=$(lsblk -no PKNAME "$src" 2>/dev/null | head -n 1)
[ -n "$dev" ] || dev=$(basename "$src")
printf 'device=%s\n' "$dev"
printf 'scheduler='; cat "/sys/block/$dev/queue/scheduler" 2>/dev/null || echo unknown
printf 'rotational='; cat "/sys/block/$dev/queue/rotational" 2>/dev/null || echo unknown

section tools
for tool in nice ionice prlimit timeout; do
  printf '%s=%s\n' "$tool" "$(command -v "$tool" || echo missing)"
done
/usr/bin/time --version 2>&1 | head -n 1 || echo 'gnu_time=missing'

section work_dir
[ -e "$WORK" ] && echo 'proposed_work_dir_exists=yes' || echo 'proposed_work_dir_exists=no'

section data_root
stat -c 'type=%F mtime=%y' "$DATA"

section map_env
printenv | grep '^NUPLAN_' || echo 'process_env=none'
grep -h '^[[:space:]]*export[[:space:]]\+NUPLAN_' ~/.bashrc ~/.profile ~/.bash_profile 2>/dev/null || echo 'shell_files=none'

section map_config
for f in "$CONFIG_DIR"/c99862092c*/autobot_read_config.json; do
  [ -f "$f" ] || { echo 'config=missing'; continue; }
  printf 'file=%s size=%s\n' "$f" "$(stat -c %s "$f")"
  grep -oiE '"[^"]*(map|root|db|data)[^"]*"[[:space:]]*:[[:space:]]*"[^"]*"' "$f" | head -n 40
done

section map_candidates
for d in "$P/data/raw/nuplan/maps" "$P/data/extracted/maps" "$P/data/maps" "$P/data/nuplan/maps" \
         /mnt/disk1/thsxw/nuplan/maps "$HOME/nuplan/dataset/maps"; do
  [ -e "$d/nuplan-maps-v1.0.json" ] && printf 'found=%s\n' "$d"
done
echo 'candidates_checked=6'

section python_envs
for py in "$HOME"/miniconda3/envs/*/bin/python "$HOME"/anaconda3/envs/*/bin/python \
          /mnt/disk1/thsxw/miniconda3/envs/*/bin/python /mnt/disk1/thsxw/anaconda3/envs/*/bin/python \
          /mnt/disk1/thsxw/envs/*/bin/python; do
  [ -x "$py" ] || continue
  printf 'PY %s\n' "$py"
  "$py" -I -B -c 'import sys, importlib.metadata as m
print("python", sys.version.split()[0])
for name in ("numpy", "torch", "nuplan-devkit", "pyogrio", "shapely", "geopandas", "einops"):
    try:
        print(name, m.version(name))
    except Exception:
        print(name, "missing")' 2>&1 | head -n 10
done

echo PROBE_COMPLETE
