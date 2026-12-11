date -Iseconds; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/home/thsxw/cl131/cl240_placebo; V=$N/v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
cd $V
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl240_v1.tar 8553bea24c2aa03eaa73f8415c5c3911e27a23746910cd1c7544d2e671504a1b
chk cl240_core.py 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
chk cl240_run.py 59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad
chk config_real.json bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5
chk /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
chk $C2/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
for r in /home/thsxw/cl131/formal_s20261006/gate /home/thsxw/cl131/cl149_gate /home/thsxw/cl131/formal_s20261008/gate; do chk $r/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd; done
mkdir -p $N/real
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 env PYTHONPATH=$C2/code $PY -B $V/cl240_run.py run --config $V/config_real.json --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run2.sh
cat $N/real/run2.sh
nohup setsid bash $N/real/run2.sh > $N/real/run2.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $N/real
