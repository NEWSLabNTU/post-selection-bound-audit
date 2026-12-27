nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# the owner's choice of the baseline, reader133; only after it was made. Written once; refuses if a choice stands there already
set -eu; J=/home/thsxw/dense_subset118_20261214; if test -e "$J/BASELINE"; then echo "REFUSED: $(cat "$J/BASELINE") stands there"; exit 1; fi
echo reader133 > "$J/BASELINE"; bash "$J/code/subset_job.sh" check; tail -2 "$J/job.log" | cut -c1-200
