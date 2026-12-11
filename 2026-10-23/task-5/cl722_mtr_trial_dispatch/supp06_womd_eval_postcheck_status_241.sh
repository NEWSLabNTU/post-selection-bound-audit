set -euo pipefail
date -Ins
command='^timeout -k 15s 900s nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B -$'
p=$(pgrep -u "$UID" -f "$command" || true)
if [[ -z "$p" ]]; then
    printf '%s\n' SUPP06_POSTCHECK_PROCESS_ABSENT
    exit 0
fi
[[ "$p" =~ ^[0-9]+$ ]]
ps -p "$p" --ppid "$p" -o pid,ppid,etime,cputimes,ni,stat,wchan:32,comm
while IFS= read -r child; do
    [[ "$child" =~ ^[0-9]+$ ]]
    if [[ -r "/proc/$child/io" ]]; then
        printf 'SUPP06_POSTCHECK_IO %s\n' "$child"
        cat "/proc/$child/io"
    fi
done < <(pgrep -P "$p" -u "$UID" || true)
