#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-gpu=uuid,memory.total,memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
printf 'CL788_BASE_ENTRY_BEGIN\n'
sha256sum /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle/run_full_ledger02.py
cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle/run_full_ledger02.py
printf 'CL788_BASE_ENTRY_END\n'
printf 'CL788_R7_MANIFEST_BEGIN\n'
cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle_r7/SHA256SUMS_CL788_CODE_r7.txt
printf 'CL788_R7_MANIFEST_END\n'
