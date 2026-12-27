set -u
date -Iseconds; uptime
W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v2; D=$W/debug2
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V $D && cd $V && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar && cp $W/v1/env.sh $V/env.sh
. $V/env.sh
nice -n 19 python -B -m unittest tests.test_wmo 2>&1 | tail -3
nice -n 19 python -B rehearse/debug_cfg.py $D 40 || { echo "STOP: config"; exit 4; }
SHA=$(sha256sum $D/config_debug.json | cut -c1-64)
cat > $D/run.sh <<RUN
. $V/env.sh
cd $V
date -Iseconds
ionice -c2 -n7 nice -n 19 python -B wmo_label.py --config $D/config_debug.json --config-sha $SHA --mode standin --root $D/root; echo "rc=\$?"
date -Iseconds
RUN
nohup setsid bash $D/run.sh > $D/run.log 2>&1 < /dev/null &
sleep 200; tail -40 $D/run.log; tail -3 $D/root/work/child.err 2>/dev/null
echo === end
