date -Iseconds; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/home/thsxw/cl131/cl247_bias; V=$N/v3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
cd $V
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy.tar 2a0031d5f15626156c43850a8364848f75c9b473c65904550ca6ff67a4878516
chk cl240_core.py 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
chk cl243_core.py 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
chk cl244_core.py 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
chk cl247_core.py 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
chk cl247_run.py 5ecfe8d7bc5bff108c376e3e120f24ec259ccc8d3d4a90e4472d5075893b36d7
chk config_real.json 391d9aff413b3f0ca0a57207b66178d7f983587511c842c4b9e40840f6659194
chk /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
chk $C2/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
for r in /home/thsxw/cl131/formal_s20261006/gate /home/thsxw/cl131/cl149_gate /home/thsxw/cl131/formal_s20261008/gate; do chk $r/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd; done
mkdir -p $N/real
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 env PYTHONPATH=$C2/code $PY -B $V/cl247_run.py run --config $V/config_real.json --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run2.sh
cat $N/real/run2.sh
nohup setsid bash $N/real/run2.sh > $N/real/run2.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $N/real
