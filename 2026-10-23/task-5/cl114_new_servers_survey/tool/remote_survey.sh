#!/usr/bin/env bash
# CL114 remote read-only survey. Reads system state only: no writes, no installs, no signals, no sudo.
set -u
export LC_ALL=C
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi 2>&1 | head -45
sec "gpu_query"; nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used,utilization.gpu --format=csv 2>&1
sec "gpu_compute_apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
sec "gpu_owner_of_compute_pids"; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader 2>/dev/null); do ps -o user=,pid=,etime=,comm= -p "$p" 2>/dev/null; done
sec "host"; hostname; date -Is; uptime
sec "os"; head -5 /etc/os-release 2>/dev/null; uname -r
sec "whoami"; id
sec "cpu"; nproc; lscpu 2>/dev/null | grep -E '^(Model name|CPU\(s\)|Thread\(s\) per core|Socket\(s\))'
sec "mem"; free -g
sec "loadavg"; cat /proc/loadavg
sec "io_pressure"; cat /proc/pressure/io 2>/dev/null || echo "n/a"
sec "disks"; lsblk -d -o NAME,SIZE,ROTA,TYPE,MODEL 2>&1
sec "filesystems"; df -hT -x tmpfs -x devtmpfs -x overlay -x squashfs 2>&1
sec "home"; echo "HOME=$HOME"; df -hT "$HOME" 2>&1; timeout 60 du -xsh "$HOME" 2>/dev/null || echo "du skipped/timeout"
sec "mnt_dirs"; for d in /mnt/* /data* /scratch*; do [ -d "$d" ] && printf '%s owner=%s perm=%s writable_by_me=%s\n' "$d" "$(stat -c %U "$d")" "$(stat -c %a "$d")" "$([ -w "$d" ] && echo yes || echo no)"; done 2>/dev/null
sec "net_links"; for i in /sys/class/net/*; do echo "$(basename "$i") speed=$(cat "$i/speed" 2>/dev/null) state=$(cat "$i/operstate" 2>/dev/null)"; done
sec "net_ipv4"; ip -4 -o addr show 2>/dev/null | awk '{print $2, $4}'
sec "python_conda"; ls -d "$HOME/miniconda3" "$HOME/anaconda3" "$HOME/miniforge3" /opt/conda 2>/dev/null; command -v conda python3 nvcc 2>/dev/null; python3 --version 2>&1
sec "tools"; for t in rsync sshfs fusermount tmux screen; do printf '%s=%s\n' "$t" "$(command -v "$t" || echo missing)"; done
sec "top_cpu_procs"; ps -eo user,pid,pcpu,pmem,etime,comm --sort=-pcpu | head -15
sec "end"
