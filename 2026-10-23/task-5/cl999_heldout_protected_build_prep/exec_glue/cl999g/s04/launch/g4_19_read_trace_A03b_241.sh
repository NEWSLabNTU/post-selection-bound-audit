set -u
umask 077
# CL999G supplement 04/05, g4_19: read-only. Full failure.json of stand-in case A (third run; g4_18's extraction
# stopped at the first escaped quote).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
G=/home/thsxw/cl999_glue_rehearsal/join_build/g4_03/priv/A
tr ',' '\n' < "$G/failure.json" | sed 's/\n/\n/g'
echo
echo "== end $(date '+%F %T %z')"
