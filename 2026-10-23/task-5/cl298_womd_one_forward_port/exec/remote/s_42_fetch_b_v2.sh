N=/home/thsxw/cl131/cl298_womd_port
cd $N
date -Ins 1>&2
L="$(cd $N && find real_b_v2 -type f -printf '%p\n' | sort) real_b_v2.started real_b_v2.done real_b_v2.rc real_b_v2.time real_b_v2.stdout real_b_v2.stderr"
sha256sum $L 1>&2
ls -la $N/c_run.started $N/c_run.rc 1>&2 2>/dev/null
cat $N/c_run.started 1>&2 2>/dev/null
tail -3 $N/c_run.stderr 1>&2 2>/dev/null
tar -czf - $L | base64 -w0
echo
