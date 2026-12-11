#!/usr/bin/env bash
# SkillFormer server registration probe v5 (SF-OBS-BOUNDARY-20261026-v1).
# Minimal, read-only and bounded; streamed over ssh stdin to
# `bash --noprofile --norc -p -s` and fully parsed before it runs.
# v5 drops every map search and every read of the other mainline's files: maps
# will come from the verified local copy (MAP_VERIFY_20261029.json). It reports
# only CPU/memory/load, open-file limits, /mnt/disk1 free space and I/O
# scheduler, resource tools, whether SkillFormer's proposed work dir exists, and
# one stat of the nuPlan extraction root directory itself (no listing, no DB).
# The script itself creates or modifies no file and runs no interpreter or package
# code. Outside its control and not claimed absent: ssh/PAM login effects
# (journal, systemd user manager, motd), the outer login shell sourcing ~/.bashrc
# before this script starts, and atime updates under relatime (mount options are
# printed). Complete only when the ssh exit code is 0 and PROBE_COMPLETE is the
# last line of stdout.
main() {
set -u
export LC_ALL=C
PATH=/usr/sbin:/usr/bin:/sbin:/bin
hash -r
DATA=/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1

section() { printf '\n== %s\n' "$1"; }

section identity
id -un; hostname; date -Iseconds
printf 'bash_version=%s\n' "$BASH_VERSION"

section load
printf 'nproc_all=%s nproc_available=%s omp_num_threads=%s\n' "$(nproc --all)" \
  "$(env -u OMP_NUM_THREADS -u OMP_THREAD_LIMIT nproc)" "${OMP_NUM_THREADS-unset}"
awk '/^(MemTotal|MemAvailable|SwapTotal|SwapFree):/{print $1, $2, $3}' /proc/meminfo
cat /proc/loadavg
printf 'nofile_soft=%s nofile_hard=%s\n' "$(ulimit -Sn)" "$(ulimit -Hn)"

section disk
df -B1 --output=source,fstype,size,avail,target /mnt/disk1
src=$(findmnt -n --nofsroot -o SOURCE -T /mnt/disk1)
printf 'source=%s\n' "$src"
printf 'mount_options_disk1=%s\n' "$(findmnt -n -o OPTIONS -T /mnt/disk1)"
if ! blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA,SCHED "$src" 2>/dev/null </dev/null); then
  echo 'lsblk_with_sched_failed=yes'
  blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA "$src" 2>/dev/null </dev/null) || { echo 'lsblk_failed=yes'; blk=''; }
fi
printf '%s\n' "$blk" | while read -r kname type rota sched; do
  [ -n "$kname" ] || continue
  printf 'blk %s type=%s rota=%s sched=%s' "$kname" "$type" "$rota" "${sched:-}"
  [ -r "/sys/block/$kname/queue/scheduler" ] && printf ' sysfs_scheduler=%s' "$(cat "/sys/block/$kname/queue/scheduler")"
  printf '\n'
done

section tools
for tool in nice ionice prlimit timeout rsync scp sha256sum tar; do
  printf '%s=%s\n' "$tool" "$(command -v "$tool" || echo missing)"
done
if [ -x /usr/bin/time ]; then
  printf 'gnu_time=%s\n' "$(/usr/bin/time --version 2>&1 </dev/null | head -n 1)"
else
  echo 'gnu_time=missing'
fi

section work_dir
if [ ! -x /mnt/disk1/thsxw ]; then echo 'proposed_work_dir_exists=unknown (parent missing or not traversable)'
elif [ -L "$WORK" ]; then printf 'proposed_work_dir_is_link=%s\n' "$(readlink -- "$WORK")"
elif [ -e "$WORK" ]; then echo 'proposed_work_dir_exists=yes'
else echo 'proposed_work_dir_exists=no'; fi
printf 'parent_writable_by_user=%s\n' "$([ -w /mnt/disk1/thsxw ] && echo yes || echo no)"

section data_root
stat -c 'type=%F name=%N owner=%U mode=%a mtime=%y' "$DATA" 2>&1 || echo 'data_root=stat_failed'

echo PROBE_COMPLETE
}
main
exit
