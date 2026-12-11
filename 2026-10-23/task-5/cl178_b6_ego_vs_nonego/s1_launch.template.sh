nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL178: deploy, then per seed: preflight (label-free) -> run 1 -> run 2 -> byte compare.  GPU per the 11-14 00:35 rule.
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133; C7=/home/thsxw/cl131/formal_s20261007; C8=/home/thsxw/cl131/formal_s20261008
W=/home/thsxw/cl131/cl178_b6; K167=$C8/cl167
REG=$C8/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir -p $W && cd $W && echo '__B64__' | base64 -d > cl178_b6.py
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk cl178_b6.py __CODESHA__
chk $REG 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
chk $C7/ckpt/epoch=100-b32f9d9371c094e85.ckpt e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645
chk $C8/ckpt/epoch=100-b64f61b32ff894cdf.ckpt 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381
chk $C7/ledger/HEADER.json 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
chk $C8/ledger/HEADER.json 9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42
chk $C7/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $D/h5_b1/provenance.jsonl 06a8e24cda9a623c5c0ded4a8622e1837abcf58184be564c848903185f8e3173
chk $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json 31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75
chk $K167/inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
chk $K167/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk $K167/cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk $K167/cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
chk $C8/code/bound_seed2.json f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6
chk /home/thsxw/cl131/cl152_desc/out/window_quantities.csv bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767
chk $K167/desc/out/window_quantities.csv 31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d
HG=$(nice -n 19 sha256sum $D/h5_b1/0.h5 | cut -c1-64); echo "$HG  $D/h5_b1/0.h5"; [ "$HG" = ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa ] || { echo "STOP: SHA mismatch H5"; exit 4; }
T=$(env PYTHONPATH=$C7/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
cat > $W/unlock_scoring.json <<J
{"purpose": "scoring", "registration_sha256": "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd", "phrase": "DEV-UNBLIND:scoring:9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd", "registration_path": "$REG"}
J
sha256sum $W/unlock_scoring.json
# ---- GPU choice
APPS=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader)
EMPTY=""; BEST=""; BESTFREE=-1
while IFS=, read gi gbus gfree; do
  gi=$(echo $gi|tr -d ' '); gbus=$(echo $gbus|tr -d ' '); gfree=$(echo $gfree|tr -d ' ')
  n=$(echo "$APPS" | grep -c "$gbus")
  echo "gpu$gi bus=$gbus free_mib=$gfree other_procs=$n"
  echo "$APPS" | grep "$gbus" | while IFS=, read b p m; do echo "  pid=$p mem=$m user=$(ps -o user= -p $p) cmd=$(ps -o args= -p $p | cut -c1-100)"; done
  [ "$n" -eq 0 ] && EMPTY="$EMPTY $gi"
  [ "$gfree" -gt "$BESTFREE" ] && { BESTFREE=$gfree; BEST=$gi; }
done <<< "$(nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits)"
set -- $EMPTY
if [ $# -ge 2 ]; then G2=$1; G3=$2; MODE=parallel
elif [ $# -eq 1 ]; then G2=$1; G3=$1; MODE=sequential
elif [ "$BESTFREE" -ge 8192 ]; then G2=$BEST; G3=$BEST; MODE=sequential
else echo "STOP: no card with >= 8 GiB free"; exit 5; fi
echo "GPU_CHOICE mode=$MODE seed2=gpu$G2 seed3=gpu$G3"
COMMON="--h5 $D/h5_b1/0.h5 --provenance $D/h5_b1/provenance.jsonl --scene-manifest $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json --city-csv $K167/inputs/development_v2_full_recordings.csv --cache $C7/cache_v2 --unitraj-root $UR --bound-json $C8/code/bound_seed2.json --scorer-dir $K167/cl100_f3_scorer --stat-inference $K167/stat_inference.py --batch-size 128"
S2ARGS="--ledger $C7/ledger --checkpoint $C7/ckpt/epoch=100-b32f9d9371c094e85.ckpt --checkpoint-sha256 e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 --window-table /home/thsxw/cl131/cl152_desc/out/window_quantities.csv"
S3ARGS="--ledger $C8/ledger --checkpoint $C8/ckpt/epoch=100-b64f61b32ff894cdf.ckpt --checkpoint-sha256 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 --window-table $K167/desc/out/window_quantities.csv"
for s in 2 3; do
  if [ $s = 2 ]; then G=$G2; ARGS=$S2ARGS; else G=$G3; ARGS=$S3ARGS; fi
  mkdir -p $W/s$s
  cat > $W/s$s/run.sh <<RUN
cd $W/s$s
export CUDA_VISIBLE_DEVICES=$G CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$C7/code MPLCONFIGDIR=$W/s$s/mpl
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader > $W/s$s/apps_at_start.txt
/usr/bin/time -v -o preflight.time $PY -B $W/cl178_b6.py preflight $COMMON $ARGS < /dev/null > PREFLIGHT.json 2> preflight.stderr
echo "preflight_rc=\$?" > stage.rc
grep -q "^preflight_rc=0\$" stage.rc || exit 0
for r in 1 2; do
  /usr/bin/time -v -o run\$r.time $PY -B $W/cl178_b6.py run $COMMON $ARGS --unlock-json $W/unlock_scoring.json --out $W/s$s/run\$r < /dev/null > run\$r.stdout 2> run\$r.stderr
  echo "run\${r}_rc=\$?" >> stage.rc
done
cmp run1/records.csv run2/records.csv && cmp run1/SUMMARY.json run2/SUMMARY.json; echo "cmp_rc=\$?" >> stage.rc
RUN
done
cat $W/s2/run.sh; sha256sum $W/s2/run.sh $W/s3/run.sh
if [ $MODE = parallel ]; then
  nohup setsid sh $W/s2/run.sh < /dev/null > $W/s2/wrapper.log 2>&1 & echo $! > $W/s2/run.pid
  nohup setsid sh $W/s3/run.sh < /dev/null > $W/s3/wrapper.log 2>&1 & echo $! > $W/s3/run.pid
else
  nohup setsid sh -c "sh $W/s2/run.sh; sh $W/s3/run.sh" < /dev/null > $W/seq_wrapper.log 2>&1 & echo $! > $W/s2/run.pid; cp $W/s2/run.pid $W/s3/run.pid
fi
sleep 20; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader; ps -eo pid,args | grep cl178_b6.py | grep -v grep | cut -c1-120
date -Iseconds
echo === end
