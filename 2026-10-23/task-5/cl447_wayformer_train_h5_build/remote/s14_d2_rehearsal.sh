# CL447 supplement 14: start the frozen rehearsal on substitute train scenes, detached
set -u -C
nvidia-smi
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
R=/mnt/evo/thsxw/cl447_s14_rehearsal
test -e $R && { echo "STOP exists: $R"; exit 4; }
(cd $T/code && sha256sum -c --quiet FROZEN) || { echo STOP frozen; exit 3; }
mkdir $R || exit 4
setsid nohup systemd-run --user --scope --unit=cl447-s14-rehearsal-$$ -p MemoryMax=34359738368 -p MemorySwapMax=0 -p CPUQuota=100% -- nice -n 19 ionice -c2 -n7 bash $T/code/rehearsal_v1.sh $T/code $R < /dev/null > $R/launch.log 2>&1 &
echo "launched pid=$!"
sleep 8
cat $R/launch.log
ls $R/log
date -Iseconds
