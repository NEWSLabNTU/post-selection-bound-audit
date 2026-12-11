#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
for path in / /mnt/renegade; do
    printf '\nDU_BEGIN %s TIME %s\n' "$path" "$(date -Is)"
    df -B1 --output=used,target -- "$path"
    if nice -n 19 ionice -c3 timeout 1800 du -x --max-depth=2 --block-size=1 -- "$path"; then
        status=0
    else
        status=$?
    fi
    printf 'DU_END %s TIME %s exit=%s\n' "$path" "$(date -Is)" "$status"
    if (( status > 1 && status != 124 )); then
        exit "$status"
    fi
done
