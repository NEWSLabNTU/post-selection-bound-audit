date -Iseconds; uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
df -B1 /home | tail -1
N=/home/thsxw/cl131/cl1005_multiobj; V=$N/v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V $N/tmp && cd $V && echo '__B64__' | base64 -d > deploy_cl1005_v1.tar && tar -xf deploy_cl1005_v1.tar < /dev/null
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl1005_v1.tar __TARSHA__
chk cl248_run.py c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9
chk cl248_core.py 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
chk cl245_run.py 8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096
chk cl245_core.py d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
chk cl244_run.py 667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702
chk cl244_core.py 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
chk cl243_core.py 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
chk cl240_core.py 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
chk cl240_run.py 59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad
chk cl247_core.py 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
chk cl253_run.py d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f
chk cl253_core.py e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
chk cl259_core.py 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
sha256sum cl1005_*.py config_real.json config_dry.json tests/test_cl1005.py
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 TMPDIR=$N/tmp MPLCONFIGDIR=$N/work/mpl
date -Iseconds > stage1.started
nice -n 19 env CL131_TOOLS=$C2/code $PY -B -m unittest -v tests.test_cl1005 < /dev/null > tests.log 2>&1; echo $? > tests.rc
[ "$(cat tests.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
( /usr/bin/time -v -o check1.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl1005_run.py check1 --config config_real.json --out $V/check1_out < /dev/null > check1.stdout 2> check1.stderr; echo $? > check1.rc ) &
/usr/bin/time -v -o dry.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl1005_run.py run --config config_dry.json --out $V/dry_out < /dev/null > dry.stdout 2> dry.stderr; echo $? > dry.rc
wait
date -Iseconds > stage1.done
RUN
} > $V/run1.sh
nohup setsid bash $V/run1.sh > $V/run1.log 2>&1 < /dev/null &
sleep 40; echo launched; ls $V; tail -12 $V/tests.log 2>/dev/null; cat $V/tests.rc 2>/dev/null; tail -3 $V/dry.stderr 2>/dev/null; tail -3 $V/check1.stderr 2>/dev/null
