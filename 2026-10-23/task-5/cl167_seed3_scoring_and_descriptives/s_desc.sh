nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL167 step 3: seed-3 oracle-layer descriptives via cl167_wrap.py + unchanged cl152_desc.py, CPU only, nice 19.
C7=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
L=/home/thsxw/cl131/formal_s20261008/ledger; W=/home/thsxw/cl131/formal_s20261008/cl167; N=$W/scoring; R=$W/desc
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $W || exit 3
test -e $R && { echo "STOP: $R exists"; exit 3; }
grep -q "^rc=0$" $N/scoring.rc || { echo "STOP: scoring rc"; exit 3; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $W/cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk $W/cl167_wrap.py cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4
chk $L/HEADER.json 9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42
chk $C7/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $N/out/windows.csv 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736
chk $N/out/SUMMARY.json ec5bb26fb5f44e93157b84e72d2d8fa89fe5fa491e94e1a6d5418ba461801ad0
chk $N/out/actions.csv 1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884
chk $W/unlock_scoring.json 861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510
mkdir -p $R/out
cat > $R/run.sh <<RUN
cd $R
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C7/code TMPDIR=$W/tmp
nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py preflight --ledger $L --cache $C7/cache_v2 --windows $N/out/windows.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py < /dev/null > $R/PREFLIGHT.json 2> $R/preflight.stderr
echo "preflight_rc=\$?" > $R/stage.rc
grep -q "^preflight_rc=0$" $R/stage.rc || exit 0
/usr/bin/time -v -o $R/run.time nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py run --ledger $L --cache $C7/cache_v2 --windows $N/out/windows.csv --actions $N/out/actions.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py --h5 $D/h5_b1/0.h5 --scorer-dir $W/cl100_f3_scorer --dev-unlock-json $W/unlock_scoring.json --out $R/out < /dev/null > $R/run.stdout 2> $R/run.stderr
echo "run_rc=\$?" >> $R/stage.rc
RUN
cat $R/run.sh; sha256sum $R/run.sh
nohup setsid sh $R/run.sh < /dev/null > $R/run_wrapper.log 2>&1 &
echo $! > $R/run.pid
sleep 5; ps -o pid,lstart,stat,args --ppid $(cat $R/run.pid) | cut -c1-150
date -Iseconds
echo === end
