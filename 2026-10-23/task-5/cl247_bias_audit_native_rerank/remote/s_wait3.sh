V=/home/thsxw/cl131/cl247_bias/v3
for i in $(seq 1 55); do [ -e $V/stage1.done ] && break; sleep 10; done
date -Iseconds; uptime; cat $V/dry.rc 2>/dev/null; tail -6 $V/dry.stderr
