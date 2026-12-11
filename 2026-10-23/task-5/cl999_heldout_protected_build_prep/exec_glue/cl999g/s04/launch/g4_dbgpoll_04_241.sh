set -u
umask 077
# CL999G supplement 04/05, debug 04 poll (read-only): run state, NA / skip records and failure of A_04.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$J/g4_03/dbg
ps -o pid,etime,rss,cmd -u thsxw | grep -v grep | grep "code_g4_04/join_entry" | cut -c1-160 || true
cat "$D/A_04.out"
"$PY" -I -B "$J/code_g4_04/dbg_g4.py" "$D/A_04" </dev/null
echo "== 64-hex names in /home/thsxw: $(ls /home/thsxw | grep -cE '^[0-9a-f]{64}$')"
echo "== end $(date '+%F %T %z')"
