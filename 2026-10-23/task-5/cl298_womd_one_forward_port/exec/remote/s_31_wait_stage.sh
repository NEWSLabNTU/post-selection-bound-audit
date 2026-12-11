S=/home/thsxw/cl131/cl298_womd_port/v2stub
for i in $(seq 1 340); do [ -f $S/stage.done ] && break; sleep 10; done
date -Ins; uptime
ls $S; cat $S/stage.stopped 2>/dev/null
for f in $S/*.rc; do echo "$(basename $f): $(cat $f)"; done
for f in $S/phase1_s*.stderr $S/real_*.stderr $S/unit.stderr $S/cover.stderr; do echo "== $(basename $f)"; tail -3 $f; done
grep -h -E "Elapsed|Maximum resident" $S/*.time
