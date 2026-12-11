#!/bin/bash
set -euo pipefail

root=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106
reader_stderr="$root/reader.stderr"
report="$root/report.json"

server_started_at=$(/usr/bin/date -u +%Y-%m-%dT%H:%M:%S.%N%:z)
printf 'SERVER_STARTED_AT\t%s\n' "$server_started_at"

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

test -e "$reader_stderr"
test -f "$reader_stderr"
test ! -L "$reader_stderr"
stderr_size=$(/usr/bin/stat -c '%s' -- "$reader_stderr")
[[ "$stderr_size" =~ ^[0-9]+$ ]]
test "$stderr_size" -le 1048576
stderr_sha=$(/usr/bin/sha256sum -- "$reader_stderr")
stderr_sha=${stderr_sha%% *}
[[ "$stderr_sha" =~ ^[0-9a-f]{64}$ ]]
printf 'FILE\treader.stderr\t%s\t%s\n' "$stderr_size" "$stderr_sha"
/usr/bin/base64 -w 0 -- "$reader_stderr"
printf '\nEND\treader.stderr\n'

test -e "$report"
test -f "$report"
test ! -L "$report"
report_size=$(/usr/bin/stat -c '%s' -- "$report")
[[ "$report_size" =~ ^[0-9]+$ ]]
test "$report_size" -le 134217728
printf 'REPORT_META\treport.json\t%s\tCONTENT_NOT_READ\n' "$report_size"

server_finished_at=$(/usr/bin/date -u +%Y-%m-%dT%H:%M:%S.%N%:z)
printf 'SERVER_FINISHED_AT\t%s\n' "$server_finished_at"
printf 'READBACK_COMPLETE\t1\n'
