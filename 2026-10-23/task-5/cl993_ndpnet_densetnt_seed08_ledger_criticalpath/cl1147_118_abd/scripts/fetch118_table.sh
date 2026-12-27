nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118, read only: the window table (no labels: window, roster, outside candidates, pose) as base64 of gzip.
T=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl
sha256sum "$T"; echo "B64_BEGIN"; gzip -9nc "$T" | base64 -w 120; echo "B64_END"
