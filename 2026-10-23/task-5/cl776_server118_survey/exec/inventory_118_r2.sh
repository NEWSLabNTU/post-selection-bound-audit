#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C

section() {
    printf '\nSECTION %s TIME %s\n' "$1" "$(date -Is)"
}

section account
id
printf 'HOME %s\n' "$HOME"
for path in / /mnt/renegade "$HOME" /mnt/*; do
    [[ -d "$path" ]] || continue
    readable=no
    writable=no
    [[ ! -r "$path" ]] || readable=yes
    [[ ! -w "$path" ]] || writable=yes
    printf 'PERMISSION %s read=%s write=%s\n' "$path" "$readable" "$writable"
done
if command -v quota >/dev/null 2>&1; then
    if quota -v; then
        printf 'QUOTA exit=0\n'
    else
        printf 'QUOTA exit=%s\n' "$?"
    fi
else
    printf 'QUOTA absent\n'
fi

section disks
lsblk -o NAME,TYPE,SIZE,FSTYPE,ROTA,MODEL,MOUNTPOINTS
df -hT
df -B1 -T / /mnt/renegade "$HOME"

section mount_configuration
for source in /proc/mounts /etc/fstab /etc/auto.master; do
    if [[ -f "$source" ]]; then
        printf 'BEGIN %s\n' "$source"
        cat -- "$source"
        printf 'END %s\n' "$source"
    else
        printf 'ABSENT %s\n' "$source"
    fi
done
if [[ -f /etc/auto.master ]]; then
    mapfile -t maps < <(awk '$0 !~ /^\s*#/ && $2 ~ /^\/etc\/auto\.[A-Za-z0-9_.-]+$/ { print $2 }' /etc/auto.master | sort -u)
    for source in "${maps[@]}"; do
        if [[ -f "$source" ]]; then
            printf 'BEGIN %s\n' "$source"
            cat -- "$source"
            printf 'END %s\n' "$source"
        else
            printf 'ABSENT %s\n' "$source"
        fi
    done
fi

section system
lscpu
free -h
uptime
cat /proc/pressure/io
ip -o -4 addr show
for iface in /sys/class/net/*; do
    status=$(cat "$iface/operstate")
    if speed=$(cat "$iface/speed" 2>&1); then
        printf 'NIC %s status=%s speed_Mbps=%s\n' "${iface##*/}" "$status" "$speed"
    else
        printf 'NIC %s status=%s speed_unavailable=%s\n' "${iface##*/}" "$status" "$speed"
    fi
done

section utilization
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,driver_version --format=csv
compute=$(nvidia-smi --query-compute-apps=pid,used_memory,gpu_uuid --format=csv,noheader,nounits)
while IFS=, read -r pid memory gpu; do
    [[ -n "$pid" ]] || continue
    owner=$(ps -o user:32= -p "$pid") || owner='PID exited before lookup'
    printf 'GPU_PROCESS pid=%s memory_MiB=%s gpu=%s account=%s\n' "$pid" "$memory" "$gpu" "$owner"
done <<< "$compute"
ps -eo user,pid,etime,pcpu,pmem,comm --sort=-pcpu | sed -n '1,30p'
printf 'LOGIN_COLUMNS account hour count\n'
last -F -w | awk '
    $1 == "reboot" || $1 == "shutdown" || $1 == "runlevel" || NF < 5 { next }
    {
        for (i=3; i<=NF; i++) {
            if ($i ~ /^(Mon|Tue|Wed|Thu|Fri|Sat|Sun)$/ && $(i+3) ~ /^[0-9][0-9]:[0-9][0-9]:[0-9][0-9]$/) {
                count[$1 " " substr($(i+3), 1, 2)]++
                break
            }
        }
    }
    END { for (key in count) print key, count[key] }
' | sort

section software
for program in nvcc gcc python3 conda; do
    if binary=$(command -v "$program"); then
        printf 'VERSION_COMMAND %s %s\n' "$program" "$binary"
        "$binary" --version
    else
        printf 'VERSION_COMMAND %s ABSENT\n' "$program"
    fi
done
for domain in pypi.org download.pytorch.org conda.anaconda.org; do
    if curl -sS -I --connect-timeout 5 --max-time 15 "https://$domain/"; then
        printf 'HEAD %s exit=0\n' "$domain"
    else
        printf 'HEAD %s exit=%s\n' "$domain" "$?"
    fi
done
