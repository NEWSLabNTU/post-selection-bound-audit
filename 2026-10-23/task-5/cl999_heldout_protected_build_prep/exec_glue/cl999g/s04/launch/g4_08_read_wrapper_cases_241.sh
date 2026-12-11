set -u
umask 077
# CL999G supplement 04/05, g4_08: read-only. Stand-in private roots of the wrapper cases B3b, B4, Cp (synthetic run
# outputs; no label values are in these files at exit 2).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
G=/home/thsxw/cl999_glue_rehearsal/join_build/g4
ls -la "$G/priv"
for c in B3b B4 Cp A; do
  echo "== $c"; ls -la "$G/priv/$c"
  for f in stdout.txt stderr.txt failure.json PUBLIC.json; do echo "-- $c/$f"; head -c 3000 "$G/priv/$c/$f" 2>&1; echo; done
done
echo "== end $(date '+%F %T %z')"
