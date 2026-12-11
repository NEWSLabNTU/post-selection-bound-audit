date -Iseconds; uptime | sed 's/.*load/load/'; free -g | sed -n 2p
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/home/thsxw/cl131/cl449_blindfit; V=$N/__VER__; R=$N/rehearsal___VER__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $R && { echo "STOP: $R exists"; exit 3; }
(cd $V && sha256sum -c --quiet SHA256SUMS.txt) || { echo "STOP: code SHA"; exit 4; }
mkdir -p $R/bindings
{ declare -p N V R PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
date -Iseconds > $R/queue.started
for s in 20261006 20261007 20261008; do
  env -i PATH=/usr/bin:/bin HOME=$R nice -n 19 ionice -c2 -n7 $PY -B $V/tests/make_binding.py $V $s $R/bindings/s$s.json standin A 1 60 60 14400 >> $R/queue.log 2>&1 || exit 3
  for k in 1 2; do
    echo "$(date -Iseconds) launch R$k-s$s" >> $R/queue.log
    bash $V/launch/blindfit_launch.sh $V $R/bindings/s$s.json $R/run_s${s}_R$k R$k-s$s $s >> $R/queue.log 2>&1
    while [ ! -e $R/run_s${s}_R$k/public/R$k-s$s/RECEIPT.json ]; do sleep 30; done
    echo "$(date -Iseconds) receipt R$k-s$s" >> $R/queue.log
    sleep 10
  done
done
date -Iseconds > $R/queue.done
RUN
} > $R/queue.sh
nohup setsid bash $R/queue.sh > /dev/null 2>&1 < /dev/null &
echo launched-rehearsal-queue
