# question 1 of CL1038, read-only on 142: which programs under womd_v1 mention a per-record error; protected names are neither listed nor opened
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
cd /tmp3/thsxw_wf/womd_v1 || exit 2
nice -n 19 find . \( -iname '*truth*' -o -iname '*seal*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name shards -o -name checkpoints \) -prune -o -type f \( -name '*.py' -o -name '*.sh' \) -print > /dev/stdout | sort | sed 's/^/FILE /'
nice -n 19 find . \( -iname '*truth*' -o -iname '*seal*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name shards -o -name checkpoints \) -prune -o -type f \( -name '*.py' -o -name '*.sh' \) -exec grep -liE 'native.?error|ego.?error|minade|v0.?dist|per.?record.?(error|array)' {} + | sed 's/^/MATCH /'
date '+%F %T %z'
