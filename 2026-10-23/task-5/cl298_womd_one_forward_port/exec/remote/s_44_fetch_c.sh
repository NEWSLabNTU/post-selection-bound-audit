N=/home/thsxw/cl131/cl298_womd_port
cd $N
date -Ins 1>&2
echo "=== top" 1>&2
find . -maxdepth 1 -mindepth 1 -printf '%y\t%s\t%TY-%Tm-%Td %TH:%TM\t%P\n' | sort -k4 1>&2
echo "=== dirs" 1>&2
for d in $(find . -maxdepth 1 -mindepth 1 -type d -printf '%P\n' | sort); do echo "$d	files=$(find $d -type f | wc -l)	bytes=$(du -sb $d | cut -f1)" 1>&2; done
echo "=== c_run" 1>&2
find c_run -type f -printf '%s\t%p\n' | sort -k2 1>&2
A="$(find c_run -type f | sort) c_run.started c_run.done c_run.rc c_run.time c_run.stdout c_run.stderr"
sha256sum $A 1>&2
L="$(find c_run -type f ! -name 'STAND-IN_PER_WINDOW_*' | sort) c_run.started c_run.done c_run.rc c_run.time c_run.stdout c_run.stderr"
tar -czf - $L | base64 -w0
echo
