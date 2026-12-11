# CL447 supplement 14: read-only status of the pipeline stages (exit codes, states and summary lines only)
nvidia-smi -L
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
S=selfcheck
test -d $T/real/run && S=real
O=$T/$S/run
for i in $(seq 1 27); do test -e $O/state && break; sleep 10; done
date -Iseconds
echo "stage=$S state=$(cat $O/state 2>/dev/null)"
cd $O
for f in start inputs_start build_start build_end accept_start ties_start ties_end finished inputs.rc build.rc accept.rc ties.rc; do test -f $f && echo "$f $(cat $f)"; done
for f in inputs.stdout accept.stdout ties.stdout; do test -f $f && { echo "--- $f"; tail -2 $f; }; done
du -sb $T/real/h5 2>/dev/null
uptime
true
