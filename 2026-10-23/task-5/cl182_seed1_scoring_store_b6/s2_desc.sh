nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL182 §1 (as CL167 step 3): seed-1 oracle-layer descriptives via cl167_wrap.py + unchanged cl152_desc.py, CPU only, nice 19.
C7=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
L=/home/thsxw/cl131/formal_s20261006/ledger; W=/home/thsxw/cl131/formal_s20261006/cl182; N=$W/scoring; R=$W/desc
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $W || exit 3
test -e $R && { echo "STOP: $R exists"; exit 3; }
grep -q "^rc=0$" $N/scoring.rc || { echo "STOP: scoring rc"; exit 3; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $W/cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk $W/cl167_wrap.py cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4
chk $L/HEADER.json 7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491
chk $C7/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $N/out/windows.csv e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a
chk $N/out/SUMMARY.json 62b055496e8766140839d9207e2c2c1b4c50f8d159bdcdcc07a268931fc8057b
chk $N/out/actions.csv 016a2ac9f047c4ee7d262be0efc5e580a1966e190dd26b316568920e1cc5214a
chk $W/unlock_scoring.json a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0
mkdir -p $R/out
cat > $R/run.sh <<RUN
cd $R
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C7/code TMPDIR=$W/tmp
nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py preflight --ledger $L --cache $C7/cache_v2 --windows $N/out/windows.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py < /dev/null > $R/PREFLIGHT.json 2> $R/preflight.stderr
echo "preflight_rc=\$?" > $R/stage.rc
grep -q "^preflight_rc=0$" $R/stage.rc || exit 0
echo "run_start=\$(date -Iseconds)" >> $R/stage.rc
/usr/bin/time -v -o $R/run.time nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py run --ledger $L --cache $C7/cache_v2 --windows $N/out/windows.csv --actions $N/out/actions.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py --h5 $D/h5_b1/0.h5 --scorer-dir $W/cl100_f3_scorer --dev-unlock-json $W/unlock_scoring.json --out $R/out < /dev/null > $R/run.stdout 2> $R/run.stderr
echo "run_rc=\$?" >> $R/stage.rc
echo "run_end=\$(date -Iseconds)" >> $R/stage.rc
RUN
cat $R/run.sh; sha256sum $R/run.sh
nohup setsid sh $R/run.sh < /dev/null > $R/run_wrapper.log 2>&1 &
echo $! > $R/run.pid
sleep 5; ps -o pid,lstart,stat,args --ppid $(cat $R/run.pid) | cut -c1-150
date -Iseconds
echo === end
