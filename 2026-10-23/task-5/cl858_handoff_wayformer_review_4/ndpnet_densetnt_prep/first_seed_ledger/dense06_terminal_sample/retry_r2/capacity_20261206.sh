set -eu
date -Is
nvidia-smi --query-gpu=uuid,name,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
if test -e "$W/sample_densetnt_20261006_terminal_r2"; then ls -ld "$W/sample_densetnt_20261006_terminal_r2"; else echo RETRY_OUTPUT_ABSENT; fi
