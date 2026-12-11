date -Iseconds; uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
df -B1 /home | tail -1
N=/home/thsxw/cl131/cl1005_multiobj; V=$N/v3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
[ "$(cat $V/dry.rc)" = 0 ] || { echo "STOP: dry rc"; exit 3; }
[ "$(cat $N/v1/check1.rc)" = 0 ] || { echo "STOP: check1 rc"; exit 3; }
cd $V
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl1005_v3.tar d1392e2073f563ac69285951287b59a98b7a18137c10932b4719d1921ac4ae88
chk cl1005_run.py c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
chk cl1005_core.py 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
chk config_real.json 54eca2883270d60e3b919d96b026219fd2dbcd5b6d62a81eb5b2b0fc8ed12cd3
chk /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
chk $C2/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
mkdir -p $N/real
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp MPLCONFIGDIR=$N/work/mpl
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 env PYTHONPATH=$C2/code $PY -B $V/cl1005_run.py run --config $V/config_real.json --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run2.sh
cat $N/real/run2.sh
nohup setsid bash $N/real/run2.sh > $N/real/run2.log 2>&1 < /dev/null &
sleep 5; echo launched; ls $N/real; ps -o pid,etime,args -u thsxw | grep "cl1005_run.py run" | grep -v grep | cut -c1-120
