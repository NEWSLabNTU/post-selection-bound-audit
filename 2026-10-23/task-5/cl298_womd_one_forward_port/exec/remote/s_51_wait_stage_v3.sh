S=/home/thsxw/cl131/cl298_womd_port/v3stub
for i in $(seq 1 54); do [ -f $S/stage.done ] && break; sleep 10; done
date -Ins; uptime | sed 's/.*load/load/'
echo "DONE=$(test -f $S/stage.done && echo yes || echo no)"
for st in full timing guards cover; do echo "$st rc=$(cat $S/$st.rc 2>/dev/null)"; tail -2 $S/$st.stderr 2>/dev/null; done
