# CL436 supplement 12, CL604: one-shot, read-only state of dev33 part 3 (master33_part3.sh), for the poll w03.
# Writes no file on this host, sends no signal, leaves no process. Files: this task's directory only. Processes: this
# account's table. R_OVERRIDE exists only for the local stand-in rehearsal (an ssh 'bash -s' shell on 241 does not set it).
# Time values (CL604 section 4): none.
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers"
for p in t11/DONE t11/STOP t33s/STOP_PART3 t33s/DONE_PART3; do
  if test -e $R/$p; then echo "present $p $(head -c 300 $R/$p)"; else echo "absent $p"; fi
done
echo "== part 3 steps"
test -e $R/t33_part3.log && grep -E " (start|end) |^STOP|^NOT STARTED|all steps" $R/t33_part3.log
echo "== results of finished part-3 steps"
for f in $R/t33s/out_part3/*.txt; do
  test -e "$f" || continue
  echo "-- ${f#$R/}"
  grep -E "^## .*compared|^FAIL|^note counts|NOT EVALUATED" "$f" | cut -c1-400
done
echo "== error streams that are not empty"
for f in $R/t33s/out_part3/*.err; do
  test -s "$f" && { echo "-- ${f#$R/}"; tail -n 4 "$f" | cut -c1-300; }
done
echo "== formal-scale marks"
for f in $R/t33s/runs/formal/marks_*.jsonl; do
  test -e "$f" && { echo "-- ${f#$R/}"; grep -E '"(process|arms.run|projection_sign.run)"' "$f"; }
done
echo "== process table of this account"
ps -u "$(id -un)" -o pid,ppid,etimes,ni,rss,args --sort=pid | cut -c1-230
echo "== end"
