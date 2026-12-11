set -eu
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
free -g
date '+%FT%T%z'
root=/home/thsxw/cl968_h5rehearsal
for path in "$root/h5/0.h5" "$root/h5/provenance.jsonl" "$root/scenes/scenarios" /home/thsxw/cl133/code/base_dataset_provenance_cl133.py; do
    nice -n 19 stat -c '%F %s %n' "$path"
done
