# CL447 supplement 14: read-only state after the local session was interrupted (processes, stage files, nothing started)
nvidia-smi -L
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
date -Iseconds
O=$T/real/run
echo "state=$(cat $O/state 2>/dev/null)"
for f in start inputs_start inputs.rc build_start build_end build.rc accept_start accept.rc ties_start ties.rc ties_end finished; do test -f $O/$f && echo "$f $(cat $O/$f)"; done
test -f $O/inputs.stdout && cat $O/inputs.stdout
echo "=== launch log"; cat $T/records/build_launch.log
echo "=== processes"
ps -u "$(id -u)" -o pid,ppid,etime,pcpu,rss,args | grep -E "cl447_wayforme[r]|cl447-s1[4]|pipeline_v[1]|run_wf_de[v]|check_input[s]" | cut -c1-190
echo "=== product"; ls -l $T/real/h5/*/ 2>/dev/null
echo "=== stderr sizes"; wc -c $O/*.stderr
df -B1 /mnt/evo | tail -1
uptime
true
