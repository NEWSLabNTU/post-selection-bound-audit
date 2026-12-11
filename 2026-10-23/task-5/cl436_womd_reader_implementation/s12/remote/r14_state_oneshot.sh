# CL436, note 02 r2 clause A1: one-shot, read-only. Writes no file on this host, sends no signal, leaves no process.
# Files: this task's directory only. Processes: this account's table (named by the note as an example of A1).
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
R=/home/thsxw/cl436_womd_reader
date -Ins
echo "== markers"
for p in t11/DONE t11/STOP t33/DONE t33s/PART2_DONE t33s/DONE t33s/STOP; do if test -e $R/$p; then echo "present $p $(cat $R/$p | head -c 300)"; else echo "absent $p"; fi; done
echo "== dev33 steps"
grep -E " (start|end) |^STOP" $R/t33.log
echo "== dev32 master, last line"
tail -n 1 $R/t11.log
echo "== results of finished dev33 steps"
for f in $R/t33/out/*.txt $R/t33s/out/*.txt; do
  test -e $f || continue
  echo "-- ${f#$R/}"
  grep -E "^## .*compared|^FAIL|^note counts|NOT EVALUATED" $f | cut -c1-400
done
echo "== error streams that are not empty"
for f in $R/t33/out/*.err $R/t33s/out/*.err; do
  test -s $f && { echo "-- ${f#$R/}"; tail -n 4 $f | cut -c1-300; }
done
echo "== formal-scale marks"
for f in $R/t11/runs/formal/marks_*.jsonl $R/t33s/runs/formal/marks_*.jsonl; do
  test -e $f && { echo "-- ${f#$R/}"; grep -E '"(process|arms.run|projection_sign.run)"' $f; }
done
echo "== process table of this account"
ps -u "$(id -un)" -o pid,ppid,etimes,ni,rss,args --sort=pid | cut -c1-230
echo "== end"
