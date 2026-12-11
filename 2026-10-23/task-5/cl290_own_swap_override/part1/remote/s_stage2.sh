nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds; uptime; nproc
N=/home/thsxw/cl131/cl290_ownswap; V=$N/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
FREE=$(df -BG --output=avail /mnt/evo | tail -1 | tr -dc 0-9); echo "mnt_evo_free_GB $FREE"; [ "$FREE" -ge 70 ] || { echo "STOP: /mnt/evo below 70 GB"; exit 3; }
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
[ "$(cat $V/tests.rc)" = 0 ] || { echo "STOP: tests rc"; exit 3; }
cd $V
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl290_p1_v2.tar cf15f2d5a94331da9943d7fee2994dd9134e478e60e9ad3455d22b9a45dd0ab4
chk cl290_run.py d976dac9db9a00f79f2c8bffd0ea83462b865135665481b849b3893bd67cb9ad
chk cl290_core.py 55afd31a10da03f0b05d732896decab796124ba821d8e7015f420de25ab190d9
chk config_real.json 29d625be053d9ab55cf28db4bdd2ea2e22cdcb2abfbe77800eb5edf212ba2b7b
chk tests/test_cl290.py 707ccef6fb6a0b454845dace0b03c43629537b6269b7a990b59bfe4ee256debe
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
chk /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
chk $C2/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
for r in /home/thsxw/cl131/formal_s20261006/gate /home/thsxw/cl131/cl149_gate /home/thsxw/cl131/formal_s20261008/gate; do chk $r/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd; done
mkdir -p $N/real
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 env PYTHONPATH=$C2/code $PY -B $V/cl290_run.py run --config $V/config_real.json --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run2.sh
cat $N/real/run2.sh
nohup setsid bash $N/real/run2.sh > $N/real/run2.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $N/real
