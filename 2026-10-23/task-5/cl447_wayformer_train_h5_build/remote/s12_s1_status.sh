nvidia-smi -L
O=/tmp3/thsxw_wf/cl447_b142/runs/s12
for i in $(seq 1 27); do test -e $O/end && break; sleep 10; done
date; ls -l $O/out; cat $O/rc $O/end $O/stdout; tail -c 600 $O/stderr
