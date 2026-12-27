nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: my B10 workers, how far each has written
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';'; echo
for s in 06 07; do echo "== b10 $s: $(ls $G/b10_s$s | head -40 | tr '\n' ' ')"; du -sh $G/b10_s$s | cut -f1; done
for p in $(pgrep -u "$(id -u)" -f "gate_evidence_mtr.py b10-worker"); do echo "$p $(ps -o etimes=,pcpu=,state= -p $p) rchar $(awk '/^rchar/{print int($2/1048576)}' /proc/$p/io) MiB wchan $(cat /proc/$p/wchan 2>/dev/null) $(ls -l /proc/$p/fd 2>/dev/null | grep -o 'labdrive_home/.*' | tail -1 | cut -c1-110)"; done
uptime
echo WORKERS_DONE
