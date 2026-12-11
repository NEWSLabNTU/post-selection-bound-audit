R=/home/thsxw/cl131/planted_signal_cl739
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
FEAS=$R/code_r3/inputs/FEASIBILITY_RECORD_MACHINE.md
export TMPDIR=$R/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
st() { echo "$1 $(date -Iseconds)" >> $R/logs/run_r3.status; }
free_of() { nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | awk -F', ' -v g=$1 '$1==g{print $2}'; }
pick() { f0=$(free_of 0); f1=$(free_of 1); if [ "$f0" -ge "$f1" ]; then g=0; f=$f0; else g=1; f=$f1; fi; [ "$f" -ge 8192 ] && echo $g; }
ident() {  # $1 code dir, $2 labels, $3 policy, $4 form, $5 out name
  G=$(pick); [ -n "$G" ] || { st "STOP no card for $5"; return; }; st "ident $5 card $G"
  cd $1 && env CUDA_VISIBLE_DEVICES=$G /usr/bin/time -v -o $R/logs/$5.time nice -n 19 $PY -B -m cl162.run_planted \
    --features $F --labels $2 --object-ids $R/inputs/object_ids_cache.json \
    --matched $R/code_r3/inputs/development_v2_matched_recordings.csv --stat-inference $R/code_r3/inputs/stat_inference.py \
    --out $R/runs/$5 --timing $R/logs/$5.timing.json --delta 3.1852250056378315 --policy $3 --family 1 --draw 0 \
    --form $4 --level 0 --budgets 20,60,200 --threads 4 --device cuda --feasibility-record $FEAS \
    < /dev/null > $R/logs/$5.stdout 2> $R/logs/$5.stderr
  st "$5_rc=$?"
}
st begin
( cd $R/code_r3 && env CUDA_VISIBLE_DEVICES= CL739_V12_CODE=$V12 CL739_V13R2_CODE=$R/code_r2 CL162_INPUTS=$R/code_r3/inputs \
    nice -n 19 $PY -B -m unittest -v tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne < /dev/null > $R/logs/tests_supp07.log 2>&1
  st "tests_rc=$?" ) &
cd $R/code_r3
for k in persist cF; do
  nice -n 19 $PY -I -B $R/tools_r3/make_supp07_tables.py $R/code_r3 $F $R/inputs/object_ids_cache.json $R/labels/syn_$k $k 739 > $R/logs/table_$k.out 2>&1
  st "table_${k}_rc=$?"
done
( ident $R/code_r2 $R/labels/syn_noise G_direct main s07_r2_G
  ident $R/code_r2 $R/labels/syn_noise P_del del s07_r2_P
  ident $R/code_r3 $R/labels/syn_persist G_direct main s07_r3_persist_G
  ident $R/code_r3 $R/labels/syn_persist P_del del s07_r3_persist_P
  ident $R/code_r3 $R/labels/syn_cF G_direct main s07_r3_cF_G
  ident $R/code_r3 $R/labels/syn_cF P_del del s07_r3_cF_P ) &
cd $R/code_r3 && nice -n 19 $PY -B -m cl162.driver_planted --config $R/inputs/driver_rehearsal_r3.json < /dev/null > $R/logs/driver_r3.stdout 2> $R/logs/driver_r3.stderr
st "driver_r3_rc=$?"
wait
st end
