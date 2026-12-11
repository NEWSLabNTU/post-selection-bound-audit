# r2 of r19: an empty line before every "<<", so a file without a final newline cannot glue the terminator to its last line (found by the stand-in rehearsal X06_r4). CL436 supplement 12, CL604 section 2.3: one-shot, read-only fetch of what dev32's formal-scale run left, after t11/DONE.
# Writes no file on this host, sends no signal, leaves no process. Files: this task's directory only.
# R_OVERRIDE exists only for the local stand-in rehearsal (an ssh 'bash -s' shell on 241 does not set it).
# No time limit is set here (CL604 section 4): every command reads a file once and ends.
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers"
for p in t11/DONE t11/STOP; do
  if test -e $R/$p; then echo "present $p size $(stat -c %s $R/$p)"; head -c 400 $R/$p; echo; echo "<<"; else echo "absent $p"; fi
done
echo "== dev32 master log t11.log"
cat $R/t11.log
echo "<< end of t11.log"
echo "== step outputs"
for f in $R/t11/out/*.txt; do
  test -e "$f" || continue
  n=${f#$R/}
  case "$n" in
    t11/out/formal_run.txt|t11/out/formal_check.txt|t11/out/budget.txt|t11/out/packages_after.txt|t11/out/capacity_before_run.txt)
      echo "-- $n full $(sha256sum $f | cut -c1-64)"; cat "$f"; echo; echo "<<";;
    *) echo "-- $n summary $(sha256sum $f | cut -c1-64)"; grep -E "^## .*compared" "$f" | cut -c1-400; echo; echo "<<";;
  esac
done
echo "== error streams that are not empty"
for f in $R/t11/out/*.err; do
  test -s "$f" && { echo "-- ${f#$R/} size $(stat -c %s $f)"; tail -n 5 "$f" | cut -c1-300; echo; echo "<<"; }
done
echo "== run record"
for f in $R/t11/runs/formal/RUN.json $R/t11/BUDGET.json $R/t11/runs/formal/marks_*.jsonl $R/t11/runs/formal/stdout_*.txt; do
  if test -e "$f"; then echo "-- ${f#$R/} size $(stat -c %s $f) $(sha256sum $f | cut -c1-64)"; cat "$f"; echo; echo "<<"; else echo "-- ${f#$R/} absent"; fi
done
for f in $R/t11/runs/formal/stderr_*.txt; do
  test -e "$f" && { echo "-- ${f#$R/} size $(stat -c %s $f)"; tail -n 5 "$f" | cut -c1-300; echo; echo "<<"; }
done
echo "== run tree: counts and top levels"
echo "files $(find $R/t11/runs/formal -type f | wc -l) bytes $(du -sb $R/t11/runs/formal | cut -f1)"
find $R/t11/runs/formal -maxdepth 3 -printf '%y %s %P\n' | sort -k3
echo "== run-level state files"
for f in $(find $R/t11/runs/formal/run -maxdepth 3 -type f \( -name STATUS.json -o -name 'STOP*' -o -name DONE \) | sort); do
  echo "-- ${f#$R/} size $(stat -c %s $f)"; head -c 2000 "$f"; echo; echo "<<"
done
echo "== processes of this task"
ps -u "$(id -un)" -o pid,ppid,etimes,ni,rss,args --sort=pid | grep -E "tests_s11|tests_s12|cl436_womd_reader" | grep -v grep | cut -c1-240
echo "== script digests now"
(cd $R/tests_s11 && sha256sum -c --quiet TESTS.sha256 && echo "unchanged tests_s11")
echo "== end"
