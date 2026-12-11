# CL447 supplement 13: read-only, which of our own long-running processes exist on 142 (no environment is read)
nvidia-smi
date -Iseconds
ps -u "$(id -u)" -o pid,etime,args --sort=start_time | grep -v "ps -u\|sshd\|systemd\|sd-pam" | cut -c1-170
echo "=== cwd"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; c=$(readlink $p/cwd 2>/dev/null); case "$c" in *cl471*|*cl464*|/tmp3/*) echo "${p#/proc/} $c $(tr '\0' ' ' < $p/cmdline | cut -c1-120)";; esac; done
