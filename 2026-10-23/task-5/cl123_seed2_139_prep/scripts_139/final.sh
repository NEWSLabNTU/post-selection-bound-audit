#!/usr/bin/env bash
# CL123 final read on 139 (read only): everything under the sandbox, its size, and the processes of this account.
set -u
export LC_ALL=C
S=/mnt/wd/thsxw/cl123_sbx
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1
echo "=== host"; hostname; date -Is
echo "=== processes of this account (all)"; ps -o pid,ppid,etime,stat,cmd -u "$(id -un)" < /dev/null
echo "=== CL123 processes of this account (entry, launcher, diag, order, bench, speed)"; ps -o pid,etime,cmd -u "$(id -un)" < /dev/null | grep -E 'train_entry|entry_launcher|diag_init|order_diag|param_sha_of_file|bench_139|speed_139|seg_tool' | grep -v grep || echo "none"
echo "=== /mnt/wd/thsxw"; ls -la /mnt/wd/thsxw
echo "=== sandbox directories"; find "$S" -type d | sort
echo "=== sandbox files (size path)"; find "$S" -type f -printf '%s %p\n' | sort -k2
echo "=== counts"; echo "files=$(find "$S" -type f | wc -l) dirs=$(find "$S" -type d | wc -l)"
echo "=== du"; du -sb "$S"
echo "=== df"; df -B1 /mnt/wd
echo "=== end"
