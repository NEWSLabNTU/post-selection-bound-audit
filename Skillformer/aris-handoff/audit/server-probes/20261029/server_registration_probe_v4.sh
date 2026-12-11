#!/usr/bin/env bash
# SkillFormer server registration probe v4 (SF-OBS-BOUNDARY-20261026-v1).
# Read-only and bounded; streamed over ssh stdin to `bash --noprofile --norc -p -s`
# and fully parsed before it runs. The script itself creates or modifies no file
# and runs no interpreter or package code. It opens no DB, does not list the
# extracted DB tree, archives, confirmation, sealed20, other users' files or any
# Python environment, and does not query the GPU. Outside its control and not
# claimed absent: ssh/PAM login effects (journal, systemd user manager, motd), the
# outer login shell sourcing ~/.bashrc before this script starts, and atime
# updates under relatime (mount options are printed). Complete only when the ssh
# exit code is 0 and PROBE_COMPLETE is the last line of stdout.
# v4: review 064 fixes (strict config value allow-list with sensitive keys and
# forbidden paths dropped, OMP-independent CPU count, three-state map candidates,
# labelled NUPLAN_ values with URL credentials redacted, link reporting).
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
REDACT='s#://[^/@"'"'"']*@#://REDACTED@#g'
FORBIDDEN='sealed|confirm|nuplan_v1\.1_split_v2/|\.db("|$)'

section() { printf '\n== %s\n' "$1"; }

section identity
id -un; hostname; date -Iseconds
printf 'bash_version=%s\n' "$BASH_VERSION"

section load
printf 'nproc_all=%s nproc_available=%s omp_num_threads=%s\n' "$(nproc --all)" \
  "$(env -u OMP_NUM_THREADS -u OMP_THREAD_LIMIT nproc)" "${OMP_NUM_THREADS-unset}"
awk '/^(MemTotal|MemAvailable):/{print $1, $2, $3}' /proc/meminfo
cat /proc/loadavg

section disk
df -B1 --output=source,fstype,size,avail,target /mnt/disk1
src=$(findmnt -n --nofsroot -o SOURCE -T /mnt/disk1)
printf 'source=%s\n' "$src"
printf 'mount_options_disk1=%s\n' "$(findmnt -n -o OPTIONS -T /mnt/disk1)"
printf 'mount_options_home=%s\n' "$(findmnt -n -o OPTIONS -T "$HOME")"
if ! blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA,SCHED "$src" 2>&1 </dev/null); then
  printf 'lsblk_with_sched_failed=%s\n' "$blk"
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
if [ ! -x /mnt/disk1/thsxw ]; then echo 'proposed_work_dir_exists=unknown (parent not traversable)'
elif [ -e "$WORK" ] || [ -L "$WORK" ]; then echo 'proposed_work_dir_exists=yes'
else echo 'proposed_work_dir_exists=no'; fi

section data_root
stat -c 'type=%F name=%N owner=%U mode=%a mtime=%y' "$DATA" 2>&1 || echo 'data_root=stat_failed'

section map_env
found=0
for n in DATA_ROOT MAPS_ROOT MAP_VERSION EXP_ROOT DATA_STORE DB_FILES; do
  if value=$(printenv "NUPLAN_$n"); then
    printf 'env NUPLAN_%s=%s\n' "$n" "$value" | sed -E "$REDACT"
    found=1
  fi
done
[ "$found" = 1 ] || echo 'process_env_noninteractive=none'
found=0
for f in "$HOME/.bashrc" "$HOME/.profile" "$HOME/.bash_profile"; do
  [ -e "$f" ] || [ -L "$f" ] || continue
  [ -L "$f" ] && { printf 'link %s -> %s (not followed)\n' "$f" "$(readlink -- "$f")"; continue; }
  [ -r "$f" ] || { printf 'unreadable=%s\n' "$f"; continue; }
  out=$(grep -oE "$ASSIGN" "$f" </dev/null | sed -E "$REDACT")
  [ -n "$out" ] && { printf '%s:\n%s\n' "$f" "$out"; found=1; }
done
[ "$found" = 1 ] || echo 'shell_files_nuplan_assign=none (3 files checked; sourced files not followed)'

section map_config
count=0
for f in "$CONFIG_DIR"/c99862092c*/autobot_read_config.json; do
  [ -e "$f" ] || [ -L "$f" ] || continue
  count=$((count + 1))
  [ -L "$f" ] && { printf 'link %s -> %s (not followed)\n' "$f" "$(readlink -- "$f")"; continue; }
  [ -f "$f" ] || continue
  printf 'file=%s size=%s\n' "$f" "$(stat -c %s "$f")"
  raw=$(grep -oiE '"[^"]*(map|root|db|data)[^"]*"[[:space:]]*:[[:space:]]*"(/[A-Za-z0-9._/-]*|nuplan-maps-v[0-9.]+)"' "$f" </dev/null)
  kept=$(printf '%s\n' "$raw" | grep -viE '^"[^"]*(pass|pwd|secret|token|cred|auth|key)' | grep -viE "$FORBIDDEN")
  printf 'config_raw_matches=%s config_kept=%s\n' "$(printf '%s' "$raw" | grep -c . || true)" \
    "$(printf '%s' "$kept" | grep -c . || true)"
  printf '%s\n' "$kept" | head -n 40
done
printf 'config_files_matched=%s\n' "$count"

section map_candidates
for d in "$P/data/raw/nuplan/maps" "$P/data/extracted/maps" "$P/data/maps" "$P/data/nuplan/maps" \
         /mnt/disk1/thsxw/nuplan/maps "$HOME/nuplan/dataset/maps"; do
  if [ -L "$d" ]; then
    target=$(readlink -- "$d")
    case $target in *nuplan_v1.1_split_v2*) printf 'link_into_extraction_root_not_followed=%s\n' "$d"; continue ;; esac
    printf 'link %s -> %s\n' "$d" "$target"
  fi
  if [ -e "$d/nuplan-maps-v1.0.json" ]; then printf 'found=%s\n' "$d"
  elif [ -d "$d" ]; then printf 'dir_without_manifest=%s\n' "$d"
  else printf 'absent=%s\n' "$d"; fi
done
echo 'note=the extraction root is deliberately not searched for maps; no Python environment is inspected'

echo PROBE_COMPLETE
}
main
exit
