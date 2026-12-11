#!/bin/bash
set -euo pipefail

root=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/v0b04/2021.07.22.17.54.22_veh-17

read -r load1 _ < /proc/loadavg
mem_available_kib=$(/usr/bin/awk '/^MemAvailable:/ {print $2; found=1} END {if (!found) exit 2}' /proc/meminfo)
some_line=$(/usr/bin/grep '^some ' /proc/pressure/io)
full_line=$(/usr/bin/grep '^full ' /proc/pressure/io)
io_some_avg60=$(printf '%s\n' "$some_line" | /usr/bin/awk '{for(i=1;i<=NF;i++) if($i ~ /^avg60=/){sub(/^avg60=/,"",$i); print $i; found=1}} END {if(!found) exit 2}')
io_full_avg60=$(printf '%s\n' "$full_line" | /usr/bin/awk '{for(i=1;i<=NF;i++) if($i ~ /^avg60=/){sub(/^avg60=/,"",$i); print $i; found=1}} END {if(!found) exit 2}')

[[ "$load1" =~ ^[0-9]+([.][0-9]+)?$ ]]
[[ "$mem_available_kib" =~ ^[0-9]+$ ]]
[[ "$io_some_avg60" =~ ^[0-9]+([.][0-9]+)?$ ]]
[[ "$io_full_avg60" =~ ^[0-9]+([.][0-9]+)?$ ]]
/usr/bin/awk -v l="$load1" -v m="$mem_available_kib" -v s="$io_some_avg60" -v f="$io_full_avg60" 'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
printf 'PREFLIGHT\t%s\t%s\t%s\t%s\n' "$load1" "$mem_available_kib" "$io_some_avg60" "$io_full_avg60"

emit_file() {
    name=$1
    cap=$2
    path="$root/$name"
    test -e "$path"
    test -f "$path"
    test ! -L "$path"
    size=$(/usr/bin/stat -c '%s' -- "$path")
    [[ "$size" =~ ^[0-9]+$ ]]
    test "$size" -le "$cap"
    sha=$(/usr/bin/sha256sum -- "$path")
    sha=${sha%% *}
    [[ "$sha" =~ ^[0-9a-f]{64}$ ]]
    printf 'FILE\t%s\t%s\t%s\n' "$name" "$size" "$sha"
    /usr/bin/base64 -w 0 -- "$path"
    printf '\nEND\t%s\n' "$name"
}

emit_file stderr.bin 1048576
emit_file stdout.bin 1048576
emit_file supervisor_receipt.json 8388608
emit_file gnu_time.txt 65536
emit_file supervisor_exit_code.txt 64
printf 'READBACK_COMPLETE\t5\n'
