set -eu
export LC_ALL=C PATH=/usr/bin:/bin
date -Is
test "$(id -un)" = thsxw && test "$(id -u)" != 0 || exit 22
printf 'identity=original_nonroot\n'
awk '/^(MemTotal|MemAvailable|SwapFree):/{printf "%s %.0f bytes\n",$1,$2*1024}' /proc/meminfo
awk '/^Max (address space|data size|resident set|open files|processes)/' /proc/self/limits
awk '/^(Cpus_allowed_list|NoNewPrivs|Seccomp):/' /proc/self/status
for f in /proc/sys/user/max_user_namespaces /proc/sys/kernel/unprivileged_userns_clone /proc/sys/kernel/apparmor_restrict_unprivileged_userns; do
    if test -r "$f"; then printf '%s ' "$f"; cat "$f"; fi
done
df -B1 --output=target,avail /home /mnt/evo
if test -x /usr/bin/quota; then
    /usr/bin/quota -l -w 2>/dev/null | awk '/^Disk quotas/{print "own_local_quota_header_seen"} /^ +\/dev\//{print "local_device_blocks_limits",$3,$4,$5}' || :
else echo own_local_quota_tool_unavailable; fi
while IFS=: read -r number terms group; do
    case "$group" in /*) ;; *) continue ;; esac
    case "$group" in *..*) continue ;; esac
    case ",$terms," in
        *',memory,'*) root=/sys/fs/cgroup/memory; fields='memory.limit_in_bytes memory.usage_in_bytes memory.stat';;
        *',,'*) root=/sys/fs/cgroup; fields='memory.max memory.current memory.high memory.swap.max cpu.max pids.max';;
        *) continue ;;
    esac
    n=0
    while :; do
        for leaf in $fields; do
            f="$root$group/$leaf"
            if test -r "$f"; then
                printf 'self_limit_level=%d %s ' "$n" "$leaf"
                if test "$leaf" = memory.stat; then awk '/^hierarchical_memory_limit /{print $2}' "$f"; else cat "$f"; fi
            fi
        done
        test "$group" != / || break
        group="${group%/*}"; group="${group:-/}"; n=$((n+1))
    done
done < /proc/self/cgroup
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
readlink -e "$py"
for bin in "$py" /usr/bin/bwrap /usr/bin/nvidia-smi; do
    if test -x "$bin"; then
        stat -Lc 'mode=%a bytes=%s' "$bin"
        sha256sum "$bin"
    else echo "missing $bin"; fi
done
if test -x /usr/bin/bwrap; then /usr/bin/bwrap --version; fi
date -Is
