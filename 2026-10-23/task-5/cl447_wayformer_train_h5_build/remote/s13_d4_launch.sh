# CL447 supplement 13 step 2: start the frozen sequence once, detached
nvidia-smi -L
T=/mnt/evo/thsxw/cl447_s13
O=$T/runs/eq0001
test -e $O/precheck_start && { echo "already started"; exit 4; }
loginctl show-user thsxw -p Linger
(cd $T/tools && sha256sum -c FROZEN) || exit 3
cd $T
setsid nohup nice -n 19 ionice -c2 -n7 bash $T/tools/sequence_241.sh < /dev/null > $O/sequence.log 2>&1 &
echo "sequence pid=$!"
for i in $(seq 1 25); do sleep 6; test -s $O/write/supervisor.stdout && break; test -e $O/state && break; done
date -Iseconds
cat $O/state 2>/dev/null
tail -3 $O/write/supervisor.stdout | cut -c1-260
tail -3 $O/write/supervisor.stderr | cut -c1-260
pgrep -u "$(id -u)" -af "run_full_wayforme[r]" | cut -c1-160
