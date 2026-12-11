# CL447 supplement 14: acceptance scripts on the AutoBot development H5 against itself (after the access entry), detached
set -u -C
nvidia-smi
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
R=/mnt/evo/thsxw/cl447_s14_rehearsal
[ "$(cat $R/log/state)" = PASS ] || { echo "STOP rehearsal has not passed"; exit 3; }
test -e $T/selfcheck/run && { echo "STOP already started"; exit 4; }
(cd $T/code && sha256sum -c --quiet FROZEN) || { echo STOP frozen; exit 3; }
setsid nohup systemd-run --user --scope --unit=cl447-s14-selfcheck-$$ -p MemoryMax=34359738368 -p MemorySwapMax=0 -p CPUQuota=100% -- nice -n 19 ionice -c2 -n7 bash $T/code/pipeline_v1.sh $T/code $T/selfcheck check < /dev/null > $T/records/selfcheck_launch.log 2>&1 &
echo "launched pid=$!"
sleep 8
cat $T/records/selfcheck_launch.log
ls $T/selfcheck/run
date -Iseconds
