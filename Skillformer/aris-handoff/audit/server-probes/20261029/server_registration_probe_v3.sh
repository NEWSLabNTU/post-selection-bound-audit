#!/usr/bin/env bash
# SkillFormer server registration probe v3 (SF-OBS-BOUNDARY-20261026-v1).
# Read-only and bounded; streamed over ssh stdin and fully parsed before it runs.
# The script itself creates or modifies no file and runs no interpreter or package
# code. It opens no DB, does not list the extracted DB tree, archives, confirmation,
# sealed20, other users' files or any existing Python environment, and does not
# query the GPU. Effects outside its control (ssh login records, the login shell's
# own startup, atime under relatime) are not claimed absent; mount options are printed.
# v3: the environment scan is removed (the server's environments belong to another
# mainline and will not be used); config values are allow-listed to absolute paths
# or map-version strings; review 063 nits applied.
main() {
set -u
export LC_ALL=C
PATH=/usr/sbin:/usr/bin:/sbin:/bin
hash -r
P=/mnt/disk1/thsxw/unitraj_av2_v1
DATA=$P/data/extracted/nuplan_v1.1_split_v2
WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
CONFIG_DIR=$P/code/task_D_batch6_recovery_v0_5/inputs/by_sha
NAMES='(DATA_ROOT|MAPS_ROOT|MAP_VERSION|EXP_ROOT|DATA_STORE|DB_FILES)'
ASSIGN='^[[:space:]]*(export[[:space:]]+)?NUPLAN_'"$NAMES"'=("[^"]*"|'"'"'[^'"'"']*'"'"'|[^[:space:];&|]*)'

section() { printf '\n== %s\n' "$1"; }

section identity
id -un; hostname; date -Iseconds
printf 'bash_version=%s\n' "$BASH_VERSION"

section load
printf 'nproc_all=%s nproc_available=%s\n' "$(nproc --all)" "$(nproc)"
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
  blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA "$src" 2>&1 </dev/null) || { printf 'lsblk_failed=%s\n' "$blk"; blk=''; }
fi
printf '%s\n' "$blk" | while read -r kname type rota sched; do
  [ -n "$kname" ] || continue
  printf 'blk %s type=%s rota=%s sched=%s' "$kname" "$type" "$rota" "${sched:-}"
  [ -r "/sys/block/$kname/queue/scheduler" ] && printf ' sysfs_scheduler=%s' "$(cat "/sys/block/$kname/queue/scheduler")"
  printf '\n'
done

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
if [ -e "$WORK" ] || [ -L "$WORK" ]; then echo 'proposed_work_dir_exists=yes'; else echo 'proposed_work_dir_exists=no'; fi

section data_root
stat -c 'type=%F name=%N owner=%U mode=%a mtime=%y' "$DATA" 2>&1 || echo 'data_root=stat_failed'

section map_env
printenv | grep -oE '^NUPLAN_'"$NAMES"'=.*' || echo 'process_env_noninteractive=none'
found=0
for f in "$HOME/.bashrc" "$HOME/.profile" "$HOME/.bash_profile"; do
  [ -f "$f" ] || continue
  [ -r "$f" ] || { printf 'unreadable=%s\n' "$f"; continue; }
  out=$(grep -oE "$ASSIGN" "$f" </dev/null)
  [ -n "$out" ] && { printf '%s:\n%s\n' "$f" "$out"; found=1; }
done
[ "$found" = 1 ] || echo 'shell_files_nuplan_assign=none (3 files checked; sourced files not followed)'

section map_config
for f in "$CONFIG_DIR"/c99862092c*/autobot_read_config.json; do
  [ -f "$f" ] || { echo 'config=missing'; continue; }
  printf 'file=%s size=%s\n' "$f" "$(stat -c %s "$f")"
  matches=$(grep -oiE '"[^"]*(map|root|db|data)[^"]*"[[:space:]]*:[[:space:]]*"(/[^"]*|nuplan-maps-v[0-9.]+)"' "$f" </dev/null)
  printf 'config_matches=%s\n' "$(printf '%s' "$matches" | grep -c . || true)"
  printf '%s\n' "$matches" | head -n 40
done

section map_candidates
for d in "$P/data/raw/nuplan/maps" "$P/data/extracted/maps" "$P/data/maps" "$P/data/nuplan/maps" \
         /mnt/disk1/thsxw/nuplan/maps "$HOME/nuplan/dataset/maps"; do
  if [ -e "$d/nuplan-maps-v1.0.json" ]; then printf 'found=%s\n' "$d"; else printf 'absent=%s\n' "$d"; fi
done
echo 'note=the extraction root is deliberately not searched for maps; no Python environment is inspected'

echo PROBE_COMPLETE
}
main
exit
