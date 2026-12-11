#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
printf 'OBSERVED_AT=%s\n' "$(date -Is)"
report_config() {
    local file=$1
    if [[ -f "$file" ]]; then
        printf 'BEGIN %s\n' "$file"
        sed -E 's/((password|passwd|pass)=)[^,[:space:]]+/\1[redacted]/Ig' "$file"
        printf 'END %s\n' "$file"
    else
        printf 'ABSENT %s\n' "$file"
    fi
}
report_config /proc/mounts
report_config /etc/fstab
report_config /etc/auto.master
if [[ -f /etc/auto.master ]]; then
    mapfile -t maps < <(awk '$0 !~ /^\s*#/ && $2 ~ /^\/etc\/auto\.[A-Za-z0-9_.-]+$/ { print $2 }' /etc/auto.master | sort -u)
    for file in "${maps[@]}"; do
        report_config "$file"
    done
fi
exit 0
