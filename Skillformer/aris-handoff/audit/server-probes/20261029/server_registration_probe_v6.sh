#!/usr/bin/env bash
# SkillFormer server registration probe v6 (SF-OBS-BOUNDARY-20261026-v1).
# Minimal, read-only and bounded; streamed over ssh stdin to
# `bash --noprofile --norc -p -s` and fully parsed before it runs.
# No map search and no read of the other mainline's files: maps come from the
# verified local copy (MAP_VERIFY_20261029.json). Reports CPU/memory/load, cgroup
# membership, open-file limits, free space, mount and scheduler for /mnt/disk1 and
# for the work dir's parent /mnt/disk1/thsxw, resource and transfer tools, whether
# SkillFormer's proposed work dir exists, and one stat of the nuPlan extraction
# root directory itself (no listing, no DB). The script itself creates or modifies
# no file and runs no interpreter or package code.
# Outside its control and not claimed absent: ssh/PAM login effects (journal,
# systemd user manager, motd, /etc/ssh/sshrc or ~/.ssh/rc if present), the outer
# login shell sourcing ~/.bashrc before nice/timeout start (not covered by the 90 s
# bound), and atime updates under relatime (mount options are printed).
# Complete only when the ssh exit code is 0 and PROBE_COMPLETE is the last line
# of stdout; stderr is reviewed and any field missing from stdout is recorded as
# not measured.
main() {
set -u
export LC_ALL=C
export PATH=/usr/sbin:/usr/bin:/sbin:/bin
hash -r
PARENT=/mnt/disk1/thsxw
DATA=/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1

section() { printf '\n== %s\n' "$1"; }

section identity
printf 'user=%s host=%s date=%s\n' "$(id -un)" "$(hostname)" "$(date -Iseconds)"
printf 'bash_version=%s conda_shlvl=%s virtual_env=%s\n' "$BASH_VERSION" \
  "$([ -n "${CONDA_SHLVL+x}" ] && echo set || echo unset)" "$([ -n "${VIRTUAL_ENV+x}" ] && echo set || echo unset)"

section load
printf 'nproc_all=%s nproc_available=%s omp_num_threads=%s\n' "$(nproc --all || echo failed)" \
  "$(env -u OMP_NUM_THREADS -u OMP_THREAD_LIMIT nproc || echo failed)" "${OMP_NUM_THREADS-unset}"
grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo || echo 'meminfo=failed'
cat /proc/loadavg || echo 'loadavg=failed'
printf 'cgroup=%s\n' "$(tr '\n' ' ' < /proc/self/cgroup)"
printf 'nofile_soft=%s nofile_hard=%s\n' "$(ulimit -Sn || echo failed)" "$(ulimit -Hn || echo failed)"

section disk
df -B1 --output=source,fstype,size,avail,target /mnt/disk1 "$PARENT" || echo 'df_failed=yes'
for target in /mnt/disk1 "$PARENT"; do
  printf 'mount_for=%s %s\n' "$target" "$(findmnt -n -o TARGET,SOURCE,FSTYPE,OPTIONS -T "$target" || echo findmnt_failed)"
done
[ -L "$PARENT" ] && printf 'parent_is_link=%s\n' "$(readlink -- "$PARENT")"
src=$(findmnt -n --nofsroot -o SOURCE -T "$PARENT") || src=''
printf 'parent_source=%s\n' "$src"
if ! blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA,SCHED "$src" 2>/dev/null </dev/null); then
  blk=$(lsblk -s -r -n -o KNAME,TYPE,ROTA "$src" 2>/dev/null </dev/null) \
    || { echo 'lsblk_failed=yes (source not a block device or SCHED unsupported; see fstype)'; blk=''; }
fi
printf '%s\n' "$blk" | while read -r kname type rota sched; do
  [ -n "$kname" ] || continue
  printf 'blk %s type=%s rota=%s sched=%s' "$kname" "$type" "$rota" "${sched:-}"
  [ -r "/sys/block/$kname/queue/scheduler" ] && printf ' sysfs_scheduler=%s' "$(cat "/sys/block/$kname/queue/scheduler")"
  printf '\n'
done

section tools
printf 'tool_search_path=%s\n' "$PATH"
for tool in nice ionice prlimit timeout rsync scp sha256sum tar; do
  printf '%s=%s\n' "$tool" "$(command -v "$tool" || echo missing_in_system_path)"
done
if [ -x /usr/bin/time ]; then
  printf 'gnu_time=%s\n' "$(/usr/bin/time --version 2>&1 </dev/null | head -n 1)"
else
  echo 'gnu_time=missing'
fi

section work_dir
if [ ! -x "$PARENT" ]; then echo 'proposed_work_dir_exists=unknown (parent missing or not traversable)'
elif [ -L "$WORK" ]; then printf 'proposed_work_dir_is_link=%s\n' "$(readlink -- "$WORK")"
elif [ -d "$WORK" ]; then echo 'proposed_work_dir_exists=dir'
elif [ -e "$WORK" ]; then echo 'proposed_work_dir_exists=non-dir'
else echo 'proposed_work_dir_exists=no'; fi
printf 'parent_writable_by_user=%s\n' "$([ -w "$PARENT" ] && echo yes || echo no)"

section data_root
stat -c 'type=%F name=%N owner=%U mode=%a mtime=%y' "$DATA" 2>&1 || echo 'data_root=stat_failed'

echo PROBE_COMPLETE
}
main
exit
