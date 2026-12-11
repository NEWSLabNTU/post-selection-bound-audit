# CL447 supplement 14: the one build of the Wayformer development H5 and its acceptance, detached
set -u -C
nvidia-smi
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
[ "$(cat $T/selfcheck/run/state)" = PASS ] || { echo "STOP self-check has not passed"; exit 3; }
test -e $T/real/run && { echo "STOP already started"; exit 4; }
[ -z "$(ls -A $T/real/h5)" ] || { echo "STOP product parent is not empty"; exit 4; }
(cd $T/code && sha256sum -c --quiet FROZEN) || { echo STOP frozen; exit 3; }
setsid nohup systemd-run --user --scope --unit=cl447-s14-build-$$ -p MemoryMax=34359738368 -p MemorySwapMax=0 -p CPUQuota=100% -- nice -n 19 ionice -c2 -n7 bash $T/code/pipeline_v1.sh $T/code $T/real full < /dev/null > $T/records/build_launch.log 2>&1 &
echo "launched pid=$!"
sleep 10
cat $T/records/build_launch.log
ls $T/real/run
date -Iseconds
