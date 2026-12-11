G=/home/thsxw/cl131/cl298_womd_port/v2stub_guard
for i in $(seq 1 60); do [ -f $G/guards.done ] && break; sleep 10; done
date -Ins; ls $G; cat $G/guards.rc $G/cover.rc 2>/dev/null; cat $G/guards.stderr; tail -5 $G/cover.stderr
