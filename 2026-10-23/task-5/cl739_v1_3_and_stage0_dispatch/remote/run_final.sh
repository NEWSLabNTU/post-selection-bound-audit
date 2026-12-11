R=/home/thsxw/cl131/planted_signal_cl739
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
FEAS=$R/code_final/inputs/FEASIBILITY_RECORD_MACHINE.md
mkdir -p $R/tmp_final
export TMPDIR=$R/tmp_final OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
st() { echo "$1 $(date -Iseconds)" >> $R/logs/run_final.status; }
free_of() { nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | awk -F', ' -v g=$1 '$1==g{print $2}'; }
pick() { f0=$(free_of 0); f1=$(free_of 1); if [ "$f0" -ge "$f1" ]; then g=0; f=$f0; else g=1; f=$f1; fi; [ "$f" -ge 8192 ] && echo $g; }
ident() {  # $1 policy, $2 form, $3 out name
  G=$(pick); [ -n "$G" ] || { st "STOP no card for $3"; return; }; st "ident $3 card $G"
  cd $R/code_final && env CUDA_VISIBLE_DEVICES=$G /usr/bin/time -v -o $R/logs/$3.time nice -n 19 $PY -B -m cl162.run_planted \
    --features $F --labels $R/labels/syn_noise --object-ids $R/inputs/object_ids_cache.json \
    --matched $R/code_final/inputs/development_v2_matched_recordings.csv --stat-inference $R/code_final/inputs/stat_inference.py \
    --out $R/runs/$3 --timing $R/logs/$3.timing.json --delta 3.1852250056378315 --policy $1 --family 1 --draw 0 \
    --form $2 --level 0 --budgets 20,60,200 --threads 4 --device cuda --feasibility-record $FEAS \
    < /dev/null > $R/logs/$3.stdout 2> $R/logs/$3.stderr
  st "$3_rc=$?"
}
st begin
st "sigign_self $(grep SigIgn /proc/$$/status | cut -f2)"
( cd $R/code_final && env CUDA_VISIBLE_DEVICES= CL739_V12_CODE=$V12 CL739_V13R2_CODE=$R/code_r2 CL739_V13R4_CODE=$R/code_r4 \
    CL162_INPUTS=$R/code_final/inputs PYTHONPATH=$R/tools_final nice -n 19 $PY -B -m unittest -v \
    tests.test_cl739_supp09_r3_fix1.P28RInjections tests.test_cl739_supp09_r3_fix1.P33LaunchMode test_cl739_supp11_p34 \
    tests.test_cl739_supp08_r2.P27Order tests.test_cl739_supp08_r2.P29KillUnderDriver tests.test_cl739_supp08_r2.P30Denominators \
    tests.test_cl739_supp08_r2.P31Addendum07 tests.test_cl739_supp08_r2.P32ZeroScale tests.test_cl739_supp07 \
    tests.test_cl739_r2.P03FamilyOne < /dev/null > $R/logs/tests_supp11.log 2>&1
  st "tests_rc=$?" ) &
ident P_del del s11_final_P
ident G_direct main s11_final_G
for p in "s07_r2_P s11_final_P" "s07_r2_G s11_final_G"; do set -- $p
  $PY -I -B $R/tools_final/compare_r2_r3_outputs.py $R/runs/$1 $R/runs/$2 > $R/logs/cmp05_$2.out 2>&1; st "cmp05_$2_rc=$?"; done
for p in "s09_r5b_P s11_final_P" "s09_r5b_G s11_final_G"; do set -- $p
  $PY -I -B $R/tools_final/compare_readings_r3_r4.py $R/runs/$1/supp07_readings.json $R/runs/$2/supp07_readings.json > $R/logs/cmp07_$2.out 2>&1
  st "cmp07_$2_rc=$?"; done
wait
st "watchdog_processes_left $(ps -eo args | grep -c 's07_watchdo[g].py')"
st end
