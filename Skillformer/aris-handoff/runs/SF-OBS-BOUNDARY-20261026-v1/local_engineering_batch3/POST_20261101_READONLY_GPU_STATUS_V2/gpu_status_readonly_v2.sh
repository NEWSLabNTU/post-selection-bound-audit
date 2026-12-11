#!/bin/bash
# Generic read-only aggregate GPU status. No process-detail query and no server write.
set -eu

load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$mem_kib" =~ ^[0-9]+$ ]]
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
  "$load1" "$mem_kib" "$io_some" "$io_full"
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -x /usr/bin/nvidia-smi
printf 'GPU_STATUS_FIELDS index,name,memory.total_MiB,memory.used_MiB,memory.free_MiB,utilization.gpu_pct,utilization.memory_pct,temperature.gpu_C,power.draw_W\n'
/usr/bin/nvidia-smi \
  --query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu,utilization.memory,temperature.gpu,power.draw \
  --format=csv,noheader,nounits
