#!/usr/bin/env bash
# SkillFormer server registration probe v2 (SF-OBS-BOUNDARY-20261026-v1).
# Read-only and bounded; streamed over ssh stdin. The script itself creates or
# modifies no file and runs no interpreter or package code. It opens no DB, does
# not list the extracted DB tree, archives, confirmation, sealed20 or other
# users' files, and does not query the GPU. Effects outside its control (ssh
# login records, the login shell's own startup, atime under relatime) are not
# claimed absent; mount options are printed so atime behaviour is on record.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
DATA=$P/data/extracted/nuplan_v1.1_split_v2
WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
CONFIG_DIR=$P/code/task_D_batch6_recovery_v0_5/inputs/by_sha
# Only the NUPLAN_ assignment itself is printed, never the rest of a line.
NUPLAN_ASSIGN='^[[:space:]]*export[[:space:]]+NUPLAN_[A-Za-z0-9_]+=("[^"]*"|'"'"'[^'"'"']*'"'"'|[^[:space:];&|]*)'

section() { printf '\n== %s\n' "$1"; }
allowed() { case $1 in "$HOME"/*|/mnt/disk1/thsxw/*) return 0 ;; *) return 1 ;; esac; }

section identity
id -un; hostname; date -Iseconds

section load
nproc
awk '/^(MemTotal|MemAvailable):/{print $1, $2}' /proc/meminfo
cat /proc/loadavg

section disk
df -B1 --output=source,fstype,size,avail,target /mnt/disk1
src=$(findmnt -n --nofsroot -o SOURCE -T /mnt/disk1)
printf 'source=%s\n' "$src"
printf 'mount_options_disk1=%s\n' "$(findmnt -n -o OPTIONS -T /mnt/disk1)"
printf 'mount_options_home=%s\n' "$(findmnt -n -o OPTIONS -T "$HOME")"
if ! blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA,SCHED "$src" 2>&1 </dev/null); then
  printf 'lsblk_sched_unavailable=%s\n' "$blk"
  blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA "$src" 2>&1 </dev/null)
fi
while read -r kname type rota sched; do
  printf 'blk %s type=%s rota=%s sched=%s' "$kname" "$type" "$rota" "${sched:-}"
  [ -r "/sys/block/$kname/queue/scheduler" ] && printf ' sysfs_scheduler=%s' "$(cat "/sys/block/$kname/queue/scheduler")"
  printf '\n'
done <<< "$blk"

section tools
for tool in nice ionice prlimit timeout; do
  printf '%s=%s\n' "$tool" "$(command -v "$tool" || echo missing)"
done
if [ -x /usr/bin/time ]; then
  printf 'gnu_time=%s\n' "$(/usr/bin/time --version 2>&1 </dev/null | head -n 1)"
else
  echo 'gnu_time=missing'
fi

section work_dir
[ -e "$WORK" ] && echo 'proposed_work_dir_exists=yes' || echo 'proposed_work_dir_exists=no'

section data_root
stat -c 'type=%F name=%N owner=%U mode=%a mtime=%y' "$DATA" 2>&1 || echo 'data_root=stat_failed'

section map_env
printenv | grep -oE '^NUPLAN_(DATA_ROOT|MAPS_ROOT|MAP_VERSION|EXP_ROOT|DATA_STORE|DB_FILES)=.*' \
  || echo 'process_env_noninteractive=none'
found=0
for f in "$HOME/.bashrc" "$HOME/.profile" "$HOME/.bash_profile"; do
  [ -f "$f" ] || continue
  out=$(grep -oE "$NUPLAN_ASSIGN" "$f" </dev/null)
  [ -n "$out" ] && { printf '%s:\n%s\n' "$f" "$out"; found=1; }
done
[ "$found" = 1 ] || echo 'shell_files=none'

section map_config
for f in "$CONFIG_DIR"/c99862092c*/autobot_read_config.json; do
  [ -f "$f" ] || { echo 'config=missing'; continue; }
  printf 'file=%s size=%s\n' "$f" "$(stat -c %s "$f")"
  grep -oiE '"[^"]*(map|root|db|data)[^"]*"[[:space:]]*:[[:space:]]*"[^"]*"' "$f" </dev/null \
    | grep -viE '(pass|secret|token|cred|auth|apikey|api_key)[^"]*"[[:space:]]*:' \
    | sed -E 's#://[^/@"]*@#://REDACTED@#' | head -n 40
done

section map_candidates
for d in "$P/data/raw/nuplan/maps" "$P/data/extracted/maps" "$P/data/maps" "$P/data/nuplan/maps" \
         /mnt/disk1/thsxw/nuplan/maps "$HOME/nuplan/dataset/maps"; do
  if [ -e "$d/nuplan-maps-v1.0.json" ]; then printf 'found=%s\n' "$d"; else printf 'absent=%s\n' "$d"; fi
done
echo 'note=the extraction root is deliberately not searched for maps'

section python_envs
envs=()
for d in "$HOME"/miniconda3 "$HOME"/anaconda3 "$HOME"/miniforge3 "$HOME"/mambaforge \
         /mnt/disk1/thsxw/miniconda3 /mnt/disk1/thsxw/anaconda3 \
         "$HOME"/miniconda3/envs/* "$HOME"/anaconda3/envs/* "$HOME"/miniforge3/envs/* "$HOME"/mambaforge/envs/* \
         "$HOME"/.conda/envs/* /mnt/disk1/thsxw/miniconda3/envs/* /mnt/disk1/thsxw/anaconda3/envs/* \
         /mnt/disk1/thsxw/envs/*; do
  [ -d "$d" ] && envs+=("$d")
done
if [ -f "$HOME/.conda/environments.txt" ]; then
  while IFS= read -r line; do
    [ -n "$line" ] && [ -d "$line" ] && envs+=("$line")
  done < "$HOME/.conda/environments.txt"
fi
declare -A seen
count=0
for d in ${envs[@]+"${envs[@]}"}; do
  real=$(readlink -f -- "$d")
  [ -n "${seen[$real]:-}" ] && continue
  seen[$real]=1
  if ! allowed "$real"; then printf 'SKIP %s -> %s\n' "$d" "$real"; continue; fi
  count=$((count + 1))
  printf 'ENV %s\n' "$real"
  for m in "$real"/conda-meta/python-3*.json; do
    [ -f "$m" ] && printf '  python_meta=%s\n' "${m##*/}"
  done
  for sp in "$real"/lib/python3*/site-packages; do
    [ -d "$sp" ] || continue
    printf '  site=%s\n' "${sp#"$real"/}"
    for g in "$sp"/numpy-* "$sp"/torch-* "$sp"/nuplan_devkit* "$sp"/nuplan-devkit* "$sp"/__editable__*nuplan* \
             "$sp"/pyogrio-* "$sp"/shapely-* "$sp"/Shapely-* "$sp"/geopandas-* "$sp"/einops-*; do
      case $g in *.dist-info|*.egg-info|*.egg-link|*.pth) [ -e "$g" ] && printf '  pkg=%s\n' "${g##*/}" ;; esac
    done
  done
  for a in "$real"/etc/conda/activate.d/*.sh; do
    [ -f "$a" ] || continue
    out=$(grep -oE "$NUPLAN_ASSIGN" "$a" </dev/null)
    [ -n "$out" ] && printf '  activate_d %s:\n%s\n' "${a##*/}" "$out"
  done
  if [ -f "$real/conda-meta/state" ]; then
    grep -oE '"NUPLAN_[A-Za-z0-9_]+"[[:space:]]*:[[:space:]]*"[^"]*"' "$real/conda-meta/state" </dev/null | sed 's/^/  state /'
  fi
done
printf 'envs_found=%s\n' "$count"

echo PROBE_COMPLETE
