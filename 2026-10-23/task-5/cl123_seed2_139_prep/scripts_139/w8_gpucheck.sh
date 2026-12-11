#!/usr/bin/env bash
# CL123 W8: is GPU0 of 139 idle? read only
set -u
export LC_ALL=C
date -Is
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>&1
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader 2>&1
cat /proc/loadavg
echo "=== end"
