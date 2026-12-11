nvidia-smi
# CL739 rehearsal deployment on 241.  Writes only under R (new; test -e first).  Starts one detached run.sh.
# The real-gain table of the first round is not named anywhere in this script.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
K=/home/thsxw/cl131/formal_s20261007/cache_v2
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $R && { echo "STOP: $R exists"; exit 3; }
[ "$(ps -eo comm | grep -c 'cuda-mp[s]')" = "0" ] || { echo "STOP: MPS daemon present"; exit 8; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' ')
NEED=50000000000   # margin: 50 GB; expected use < 5 GB (40 groups x <= 60 MB + one 119 MB synthetic table)
echo "avail_bytes=$AVAIL margin_bytes=$NEED"
[ "$AVAIL" -ge "$NEED" ] || { echo "STOP: free space below the margin"; exit 6; }
mkdir -p $R/code $R/inputs $R/labels $R/logs $R/runs $R/tmp
cd $R/code && echo '__B64__' | base64 -d > $R/deploy_v1_3_cl739.tar && tar -xf $R/deploy_v1_3_cl739.tar < /dev/null
sha256sum $R/deploy_v1_3_cl739.tar
echo "expected_tar=__TARSHA__"
[ "$(sha256sum $R/deploy_v1_3_cl739.tar | cut -c1-64)" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
( cd $R/code && find . -type f | sort | xargs sha256sum ) > $R/logs/code_sha256.txt
wc -l $R/logs/code_sha256.txt
cat > $R/inputs/feasibility_rehearsal.md <<'EOF'
CL739 rehearsal stand-in for the signed family-2 feasibility record (synthetic; not a signature).
CL739-FAMILY2 G_direct: 可行
CL739-FAMILY2 P_del: 可行
EOF
CMN='"code_dir": "'$R/code'", "python": "'$PY'", "features": "'$F'", "labels": "'$R/labels/syn_noise'", "object_ids": "'$R/inputs/object_ids_syn.json'", "matched": "'$R/code/inputs/development_v2_matched_recordings.csv'", "stat_inference": "'$R/code/inputs/stat_inference.py'", "delta": "3.1852250056378315", "threads": 4, "parallel": 2, "gpu_check": true, "gpu_min_free_mib": 8192, "budgets": "20,60,200", "feasibility_record": "'$R/inputs/feasibility_rehearsal.md'", "identity_reference": "'$R/runs/ref_v13_own'", "identity_reference_reports": {"P7": "'$R/runs/ref_v13_own/report_P7.json'", "P8": "'$R/runs/ref_v13_own/report_P8.json'"}, "cost_levels_file": "'$R/code/inputs/cost/cost_levels_cl709_run1.txt'", "cost_sets_file": "'$R/code/inputs/cost/cost_sets_cl730_run1.txt'", "stage0_draws": 19, "max_tries": 3, "poll_s": 30, "launch_gap_s": 20, "env": {"CUBLAS_WORKSPACE_CONFIG": ":4096:8", "OMP_NUM_THREADS": "4", "MKL_NUM_THREADS": "4", "OPENBLAS_NUM_THREADS": "4"}'
REH='"B_full": 3, "B_reduced": 3, "grids": {"main": [2, 4, 16], "sparse": [8], "del": [4, 8], "neg": [8]}, "inject": {"F1_d01_P_del_del_k04": "crash:1", "F1_d02_G_direct_main_k04": "fitstop:2"}'
echo '{"mode": "rehearsal", "root": "'$R/runs/chain'", '"$CMN"', "rehearsal": {'"$REH"', "stop_after_launches": 6}}' > $R/inputs/driver_rehearsal_A.json
echo '{"mode": "rehearsal", "root": "'$R/runs/chain'", '"$CMN"', "rehearsal": {'"$REH"'}}' > $R/inputs/driver_rehearsal_B.json
sha256sum $R/inputs/*
cat > $R/run.sh <<RUN
cd $R/code
export TMPDIR=$R/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
st() { echo "\$1 \$(date -Iseconds)" >> $R/logs/run.status; }
free_of() { nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | awk -F', ' -v g=\$1 '\$1==g{print \$2}'; }
pick() { f0=\$(free_of 0); f1=\$(free_of 1); if [ "\$f0" -ge "\$f1" ]; then g=0; f=\$f0; else g=1; f=\$f1; fi; [ "\$f" -ge 8192 ] && echo \$g; }
st begin
( env CUDA_VISIBLE_DEVICES= CL739_V12_CODE=$V12 CL162_INPUTS=$R/code/inputs nice -n 19 $PY -B -m unittest -v tests.test_cl739_r2 < /dev/null > $R/logs/tests.log 2>&1; echo "tests_rc=\$?" >> $R/logs/run.status ) &
nice -n 19 $PY -B -m cl162.object_ids build --cache $K --cache-header-sha256 b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 --features $F --out $R/inputs/object_ids_cache.json < /dev/null > $R/logs/ids_cache.out 2>&1; echo "ids_cache_rc=\$?" >> $R/logs/run.status
nice -n 19 $PY -B -m cl162.object_ids synthetic --features $F --out $R/inputs/object_ids_syn.json --seed 739 < /dev/null > $R/logs/ids_syn.out 2>&1; echo "ids_syn_rc=\$?" >> $R/logs/run.status
nice -n 19 $PY -B -m cl162.labels --features $F --out $R/labels/syn_noise --kind noise --seed 739001 < /dev/null > $R/logs/labels.out 2>&1; echo "labels_rc=\$?" >> $R/logs/run.status
G=\$(pick); [ -n "\$G" ] || { st "STOP no card with 8 GiB free"; exit 0; }; st "ref card \$G"
env CUDA_VISIBLE_DEVICES=\$G /usr/bin/time -v -o $R/logs/ref.time nice -n 19 $PY -B -m cl162.run_pipeline --features $F --labels $R/labels/syn_noise --matched $R/code/inputs/development_v2_matched_recordings.csv --stat-inference $R/code/inputs/stat_inference.py --out $R/runs/ref_v13_own --timing $R/logs/ref.timing.json --budgets 20,60,200 --threads 4 --device cuda --delta 3.1852250056378315 --policies G_direct,P_del --no-final < /dev/null > $R/logs/ref.stdout 2> $R/logs/ref.stderr; echo "ref_rc=\$?" >> $R/logs/run.status
for spec in "G_direct main 8 full_G_main_k08" "P_del del 4 full_P_del_k04"; do
  set -- \$spec
  G=\$(pick); [ -n "\$G" ] || { st "STOP no card for full \$4"; break; }; st "full \$4 card \$G"
  ( env CUDA_VISIBLE_DEVICES=\$G /usr/bin/time -v -o $R/logs/\$4.time nice -n 19 $PY -B -m cl162.run_planted --features $F --labels $R/labels/syn_noise --object-ids $R/inputs/object_ids_syn.json --matched $R/code/inputs/development_v2_matched_recordings.csv --stat-inference $R/code/inputs/stat_inference.py --out $R/runs/\$4 --timing $R/logs/\$4.timing.json --delta 3.1852250056378315 --policy \$1 --family 1 --draw 1 --form \$2 --level \$3 --threads 4 --device cuda --feasibility-record $R/inputs/feasibility_rehearsal.md < /dev/null > $R/logs/\$4.stdout 2> $R/logs/\$4.stderr; echo "\$4_rc=\$?" >> $R/logs/run.status ) &
  sleep 60
done
nice -n 19 $PY -B -m cl162.driver_planted --config $R/inputs/driver_rehearsal_A.json < /dev/null > $R/logs/driver_A.stdout 2> $R/logs/driver_A.stderr; echo "driver_A_rc=\$?" >> $R/logs/run.status
nice -n 19 $PY -B -m cl162.driver_planted --config $R/inputs/driver_rehearsal_B.json < /dev/null > $R/logs/driver_B.stdout 2> $R/logs/driver_B.stderr; echo "driver_B_rc=\$?" >> $R/logs/run.status
wait
st end
RUN
sha256sum $R/run.sh
nohup setsid sh $R/run.sh < /dev/null > $R/logs/run_wrapper.log 2>&1 &
echo $! > $R/run.pid
sleep 20; cat $R/logs/run.status; ps -o pid,stat,etime,args --ppid $(cat $R/run.pid) | cut -c1-160
date -Iseconds
echo === end
