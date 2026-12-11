# CL436 supplement 12, read-only, after the dev33 STOP at step dev32_done: keeps the raw outputs of that step and the state
# of both sequences. Writes no file on this host, sends no signal, starts and stops nothing, leaves no process.
# Files: this task's directory on 241 only. Processes: this account's table, filtered to this task's names.
R=/home/thsxw/cl436_womd_reader
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers, full contents"
for p in t11/DONE t11/STOP t33/DONE t33s/PART2_DONE t33s/DONE t33s/STOP; do
  if test -e $R/$p; then echo "present $p size $(stat -c %s $R/$p) mtime $(stat -c %y $R/$p)"; cat $R/$p; echo "<<"; else echo "absent $p"; fi
done
echo "== dev33 master script on this host"
sha256sum $R/tests_s12/master33.sh $R/tests_s12/TESTS.sha256
echo "== dev33 master log t33.log, full"
stat -c '%s %y' $R/t33.log
cat $R/t33.log
echo "<< end of t33.log"
echo "== raw outputs of step dev32_done, full"
for f in $R/t33s/out/dev32_done.txt $R/t33s/out/dev32_done.err; do
  if test -e $f; then echo "-- ${f#$R/} size $(stat -c %s $f) mtime $(stat -c %y $f) sha256 $(sha256sum $f | cut -c1-64)"; cat $f; echo "<<"; else echo "-- ${f#$R/} absent"; fi
done
echo "== part 3 outputs that must not exist"
for p in t33s/out/dev32_scripts.txt t33s/out/dev32_sizes.txt t33s/out/capacity.txt t33s/out/config_formal.txt t33s/out/formal_run.txt t33s/SIZES_dev32_formal.json t33s/runs/formal t33s/DONE; do
  if test -e $R/$p; then echo "present $p"; else echo "absent $p"; fi
done
echo "== t33s tree, top two levels"
find $R/t33s -maxdepth 2 -printf '%y %s %TY-%Tm-%Td_%TH:%TM:%TS %P\n' | sort -k4
echo "== dev32 master log t11.log, last lines"
tail -n 6 $R/t11.log
echo "== formal-scale marks of dev32"
for f in $R/t11/runs/formal/marks_*.jsonl; do
  test -e $f && { echo "-- ${f#$R/}"; grep -E '"(process|arms.run|projection_sign.run)"' $f; }
done
echo "== processes of this task"
ps -u "$(id -un)" -o pid,ppid,etimes,ni,rss,args --sort=pid | grep -E "tests_s11|tests_s12|cl436_womd_reader" | grep -v grep | cut -c1-240
echo "== script digests now"
for d in tests_s11 tests_s12; do (cd $R/$d && sha256sum -c --quiet TESTS.sha256 && echo "unchanged $d"); done
echo "== end"
