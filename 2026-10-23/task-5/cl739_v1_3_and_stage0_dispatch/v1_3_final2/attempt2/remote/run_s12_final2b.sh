R=/home/thsxw/cl131/planted_signal_cl739
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
FEAS=$R/s12_final2b/code/inputs/FEASIBILITY_RECORD_MACHINE.md
mkdir -p $R/s12_final2b/tmp
export TMPDIR=$R/s12_final2b/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
st() { echo "$1 $(date -Iseconds)" >> $R/s12_final2b/logs/run_final.status; }
free_of() { nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | awk -F', ' -v g=$1 '$1==g{print $2}'; }
pick() { f0=$(free_of 0); f1=$(free_of 1); if [ "$f0" -ge "$f1" ]; then g=0; f=$f0; else g=1; f=$f1; fi; [ "$f" -ge 8192 ] && echo $g; }
ident() {  # $1 policy, $2 form, $3 out name
  G=$(pick); [ -n "$G" ] || { st "STOP no card for $3"; return; }; st "ident $3 card $G"
  cd $R/s12_final2b/code && env CUDA_VISIBLE_DEVICES=$G /usr/bin/time -v -o $R/s12_final2b/logs/$3.time nice -n 19 $PY -B -m cl162.run_planted \
    --features $F --labels $R/labels/syn_noise --object-ids $R/inputs/object_ids_cache.json \
    --matched $R/s12_final2b/code/inputs/development_v2_matched_recordings.csv --stat-inference $R/s12_final2b/code/inputs/stat_inference.py \
    --out $R/runs/$3 --timing $R/s12_final2b/logs/$3.timing.json --delta 3.1852250056378315 --policy $1 --family 1 --draw 0 \
    --form $2 --level 0 --budgets 20,60,200 --threads 4 --device cuda --feasibility-record $FEAS \
    < /dev/null > $R/s12_final2b/logs/$3.stdout 2> $R/s12_final2b/logs/$3.stderr
  rc=$?; st "$3_rc=$rc"; return "$rc"
}
st begin
st "sigign_self $(grep SigIgn /proc/$$/status | cut -f2)"
( cd $R/s12_final2b/code && env CUDA_VISIBLE_DEVICES= CL739_V12_CODE=$V12 CL739_V13R2_CODE=$R/code_r2 CL739_V13R4_CODE=$R/code_r4 \
    CL162_INPUTS=$R/s12_final2b/code/inputs PYTHONPATH=$R/tools_final:$R/s12_final2b/tools nice -n 19 $PY -B -m unittest -v \
    tests.test_cl739_supp09_r3_fix1.P28RInjections tests.test_cl739_supp09_r3_fix1.P33LaunchMode test_cl739_supp11_p34 \
    tests.test_cl739_supp08_r2.P27Order tests.test_cl739_supp08_r2.P29KillUnderDriver tests.test_cl739_supp08_r2.P30Denominators \
    tests.test_cl739_supp08_r2.P31Addendum07 tests.test_cl739_supp08_r2.P32ZeroScale tests.test_cl739_supp07 \
    tests.test_cl739_r2.P03FamilyOne < /dev/null > $R/s12_final2b/logs/tests_supp11.log 2>&1
  rc=$?
  st "tests_rc=$rc"
  [ "$rc" = 0 ] || exit 2
  env CUDA_VISIBLE_DEVICES= CL162_INPUTS=$R/s12_final2b/code/inputs S12_BASE=$R/code_final PYTHONPATH=$R/s12_final2b/tools nice -n 19 $PY -B -m unittest -v test_s12_faults > $R/s12_final2b/logs/faults.log 2>&1
  rc=$?
  st "faults_rc=$rc"
  exit "$rc" ) &
test_pid=$!
ident P_del del s12_final2b_P || exit 6
ident G_direct main s12_final2b_G || exit 6
wait "$test_pid" || exit 4
for p in G P; do
  $PY -I -B $R/s12_final2b/tools/check_s12_identity.py $R/runs/s07_r2_$p $R/runs/s11_final_$p $R/runs/s12_final2b_$p || exit 5
done
st end
