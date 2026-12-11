S=/home/thsxw/cl131/cl298_womd_port/v2stub
date -Ins; uptime
ls $S; cat $S/stage.stopped 2>/dev/null
for f in $S/*.rc; do echo "$(basename $f): $(cat $f)"; done
for f in $S/phase1_s*.stderr $S/real_*.stderr $S/unit.stderr $S/cover.stderr; do [ -f $f ] && { echo "== $(basename $f)"; tail -2 $f; }; done
