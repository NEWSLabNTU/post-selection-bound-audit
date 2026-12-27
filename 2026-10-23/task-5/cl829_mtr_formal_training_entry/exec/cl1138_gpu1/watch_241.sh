# CL1149: on the PC, reads 241 once at START, then every STEP seconds while there is nothing to report; ends with the first reading that has to be reported.
# usage: bash watch_241.sh "2026-12-14 06:50" 2700 "2026-12-14 16:00"
cd "D:/Codex/2026-10-23/task-5" || exit 3
T=$(date -d "$1" +%s); END=$(date -d "$3" +%s); X=cl829_mtr_formal_training_entry/exec/cl1138_gpu1; lost=0; started=0
nap() { while [ "$(date +%s)" -lt "$1" ]; do read -t 60 < <(sleep 60) || true; done; }
nap "$T"
while [ "$(date +%s)" -lt "$END" ]; do
  out=$(PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script $X/read_241_run.sh --timeout 60 2>&1)
  line=$(printf '%s\n' "$out" | grep '^STATUS' | head -1); echo "$(date -Iseconds) ${line:-NO_READING}" | cut -c1-420
  case "$line" in
    "STATUS WAITING"*) lost=0; next=$2 ;;
    "STATUS RUNNING"*) started=$((started+1)); next=900; [ $started -ge 2 ] && { printf '%s\n' "$out" | cut -c1-320; echo "WATCH_END running"; exit 0; } ;;
    "") lost=$((lost+1)); next=600; [ $lost -ge 4 ] && { printf '%s\n' "$out" | tail -5; echo "WATCH_END no connection"; exit 0; } ;;
    *) printf '%s\n' "$out" | cut -c1-320; echo "WATCH_END report"; exit 0 ;;
  esac
  nap $(( $(date +%s) + next ))
done
echo "WATCH_END time"
