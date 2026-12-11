#!/bin/bash
# CL999D: is the read-only find left over from the timed-out walk #6374 (pid 219600) still running? Also re-reads
# whether the write target exists (it must not: nothing has been written). Read-only.
set -u
echo "== clock $(date '+%F %T %z')"
if [ -d /proc/219600 ]; then echo "pid 219600 alive: $(ps -o etime=,args= -p 219600 | cut -c1-120)"; else echo "pid 219600 alive: no"; fi
echo "write target exists: $([ -e /home/thsxw/cl999_ho7b_decision ] && echo yes || echo no)"
